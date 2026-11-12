---
name: verify-formel-jetons
description: Vérifie, sur tous les entrelacements, les deux promesses des liens à usage unique (mot de passe oublié, confirmation d'adresse) de apps/api/comptes. À lancer avant de modifier emettre_jeton, appliquer, consommer_jeton, _ouvrir, les modèles JetonReinitialisation / JetonVerificationEmail, ou les transactions et verrous qui les entourent.
---

# Vérification formelle des liens à usage unique

## Les promesses

- **AuPlusUnOuvert** : un nouveau lien invalide les précédents encore ouverts, donc au plus un lien ouvert par compte. *Dommage si elle casse* : un lien envoyé plus tôt, peut-être à une adresse depuis abandonnée ou dans une boîte compromise, reste capable de changer le mot de passe.
- **UsageUnique** : un lien ne pose le mot de passe, ou ne confirme l'adresse, qu'une seule fois. *Dommage si elle casse* : un lien intercepté resservirait après usage.

## Ce qui est vérifié, et comment

| Vérification | Commande | Portée |
|---|---|---|
| Modèle exploré exhaustivement (Python pur, sans dépendance) | `pytest -q tests/formel/test_jetons_modele.py` | Tous les entrelacements de 2 demandes et 2 clics concurrents pour un compte, sous READ COMMITTED. Environ 165 états, moins d'une seconde. |
| Rejeu sur le vrai code, vraie base | `cd apps/api && DATABASE_URL=postgres://… python manage.py test comptes.tests_jetons_concurrence` | Le contre-exemple d'AuPlusUnOuvert, joué par deux threads sur Postgres. Ignoré sous SQLite ; tourne en CI (service Postgres de `.github/workflows/ci.yml`). |

Chaque pas du modèle correspond à une instruction SQL indivisible du code :

| Pas du modèle | Code |
|---|---|
| Prendre (début de transaction + verrou du compte) | `transaction.atomic()` puis `type(user).objects.select_for_update()…` dans `emettre_jeton` |
| Invalider | `…filter(user=user, utilise_le__isnull=True).update(utilise_le=…)` |
| Creer | `…objects.create(…)` |
| Valider | sortie du `with transaction.atomic()` (COMMIT) |
| Lire | `_ouvrir()` : `utilise_le is not None` → `JetonInvalide` |
| Ecrire | `…filter(pk=ligne.pk, utilise_le__isnull=True).update(…)`, puis `pris != 1` → `JetonInvalide` |

Le modèle sait échouer, et les tests le prouvent :
- `test_sans_verrou_deux_liens_restent_ouverts` : sans le `select_for_update`, AuPlusUnOuvert tombe. Le chemin le plus court : d1 fait son UPDATE et son INSERT, d2 fait son UPDATE avant le COMMIT de d1, puis les deux valident.
- `test_sans_condition_un_lien_sert_deux_fois` : sans `utilise_le IS NULL` dans l'UPDATE du clic, UsageUnique tombe.

## Hors du périmètre

- Plus de deux demandes ou de deux clics : le modèle s'arrête à cette borne, qui suffit à exhiber les entrelacements à deux transactions.
- L'expiration (`expire_le`, `max_age`) et la signature : elles sont couvertes par les tests unitaires de `comptes/tests_mot_de_passe.py` et `comptes/tests_verification_email.py`.
- Les niveaux d'isolation autres que READ COMMITTED (celui de Postgres par défaut).
- La révocation des refresh tokens après un changement de mot de passe.

## Couverture et synchronisation

Code couvert : `apps/api/comptes/jeton_mdp.py` (`emettre_jeton`, `invalider_ouverts`, `appliquer`, `_ouvrir`), `apps/api/comptes/jeton_email.py` (`emettre_jeton`, `consommer_jeton`, `_ouvrir`), `apps/api/comptes/models.py` (`JetonReinitialisation`, `JetonVerificationEmail`).

**Commit de synchronisation : voir `git log -1 --format=%h -- .claude/skills/verify-formel-jetons/SKILL.md`.** C'est le dernier commit où le modèle a été confirmé conforme au code ci-dessus.

## Quand le code change

1. Lister les changements depuis la synchronisation : `git log --oneline <sync>..HEAD -- apps/api/comptes/jeton_mdp.py apps/api/comptes/jeton_email.py apps/api/comptes/models.py`.
2. Pour chaque changement, se demander si un pas indivisible est devenu deux pas, si une condition de l'UPDATE a changé, ou si un nouveau chemin écrit `utilise_le`. Si oui, mettre à jour `_suivants()` et la table ci-dessus **à partir du code**, avant de relancer.
3. Relancer les deux commandes. Un échec du modèle se rejoue pas à pas contre le code : si un pas est impossible dans le code, c'est le modèle qui a tort ; s'il est possible, c'est un bug à signaler avec le chemin, sans affaiblir la propriété.
4. Casser exprès le nouveau code (retirer le verrou ou la condition) et vérifier que le test correspondant échoue. Remettre le code ensuite.
5. Mettre à jour ce fichier dans le même commit : la synchronisation avance avec lui.
