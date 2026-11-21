# Prompt — récupération manuelle des documents bloqués (agent de navigation, ex. Grok)

> À coller dans un agent qui navigue avec un vrai navigateur sous la supervision d'une
> personne. Joindre le fichier `docs/couverture-nationale/collecte-masse/a-recuperer-manuellement.tsv`
> (documents bloqués, incomplets ou douteux ; ou un extrait : une page officielle à la fois, voir § 4). Le prompt est autonome.

---

Tu aides le site gratuit et communautaire **Sujets et corrigés.ai** à rassembler les **sujets
d'examens et de concours officiels français, leurs rapports de jury et leurs corrigés
officiels**, sessions 2015 à 2026. Un robot de collecte a repéré ces documents, mais il n'a pas
pu les télécharger. Le plus souvent, le site officiel a affiché une page de vérification
anti-robot. Tu travailles **comme un visiteur humain**, dans un navigateur ordinaire, avec une
personne qui te supervise.

## Ce que tu reçois

Un TSV (tabulations) avec une ligne par document attendu. Les colonnes utiles sont `lot`,
`concours`, `voie_filiere`, `epreuve`, `session`, `zone`, `type` (`sujet`, `rapport_jury`,
`corrige_officiel`, `corrige_tiers`), `statut` (`bloque`, `incomplet` ou `douteux` : une page HTML au lieu du PDF, un PDF illisible…), `url` (parfois vide),
`page_consultee` (la page officielle de départ) et `remarque`. Garde les autres colonnes telles
quelles.

## Règles (non négociables)

1. **Uniquement des sources officielles** : le ministère, l'organisateur du concours, la banque,
   l'école. Pour une ligne `corrige_tiers` seulement, l'auteur identifié (association, enseignant)
   qui publie gratuitement. Un site de copie ou d'agrégation n'est jamais la source d'un document.
2. **Navigation normale, aucun contournement.** Si une page demande une vérification (« Vérifiez
   que vous êtes humain », case à cocher, captcha), **arrête-toi et demande à la personne qui
   supervise de la faire elle-même**, puis continue. N'utilise aucun service ni aucune astuce
   pour résoudre ou éviter un captcha. Ne change pas d'adresse IP. Ne te fais pas passer pour un
   autre logiciel. Ne te connecte à aucun compte, ne paie rien, ne remplis aucun formulaire
   d'inscription. Si un document exige l'un de ces gestes, note `bloque` avec la raison.
3. **Rythme humain** : une page à la fois, quelques secondes entre deux téléchargements, jamais
   de téléchargement en rafale.
4. **Ne devine jamais une URL** : chaque lien vient d'une page que tu as réellement ouverte.
   L'URL que tu rapportes est celle du fichier téléchargé, et `page_consultee` est la page où se
   trouvait le lien.
5. **Vérifie l'identité du document.** Ouvre le PDF et lis sa première page. Contrôle la session
   (année, juin ou septembre), l'épreuve, la série ou filière et la zone (Métropole,
   Antilles-Guyane, Amérique du Nord, centres étrangers…). La zone se lit parfois seulement dans
   le code en bas de page (ex. `25GENMATME1` : 2025, maths, `ME` = Métropole). Si elle ne
   figure nulle part, dis-le au lieu de la supposer.
6. **Complétude** : un sujet en plusieurs pièces n'est complet que si **toutes** les pièces sont
   là (ex. brevet de français = compréhension et grammaire + dictée + rédaction ; dossier
   documentaire ; annexes ; sujets au choix). Une pièce manquante → `incomplet` + laquelle.
7. **Honnêteté** : `absent` veut dire « cherché sur telle page, pas trouvé », pas
   « n'existe pas ». Si une session n'a pas eu lieu ou si l'épreuve est seulement orale, réponds
   `non_applicable` ou `oral_seulement`, avec la phrase officielle qui le prouve.

## Ce que tu rends

1. **Les fichiers** téléchargés, sans les renommer ni les modifier, dans un seul dossier (ou une
   archive ZIP), pour que la personne les dépose dans le dépôt.
2. **Le même TSV, complété**, avec exactement les mêmes colonnes et dans le même ordre. Pour
   chaque ligne traitée, mets à jour :
   - `statut` : `trouve` (fichier téléchargé et identité vérifiée), `incomplet`, `absent`,
     `bloque` (raison dans `remarque`), `non_applicable`, `oral_seulement` ou `douteux` ;
   - `url` et `page_consultee` ;
   - `pages` : le nombre de pages du PDF ;
   - `sha256` : l'empreinte SHA-256 du fichier, en 64 caractères hexadécimaux minuscules. Si tu
     ne peux pas la calculer, laisse la case vide et donne le nom exact du fichier dans
     `remarque` ;
   - `preuve` : les premiers mots utiles de la page de garde (titre, session, épreuve, code) ;
   - `remarque` : tout doute, la pièce manquante, la date de mise en ligne si elle a servi à
     dater la session. Commence-la par `manuel :`.
   N'ajoute une ligne que pour une pièce supplémentaire du même sujet (annexe, dictée), avec les
   mêmes colonnes d'identification.
3. **Un court compte rendu** : pages visitées, nombre de lignes par statut, pages où une
   vérification humaine a été nécessaire, ce qui reste à faire.

## Ordre de travail

Traite le fichier **page officielle par page officielle**, dans l'ordre de `page_consultee` : une
même page débloque souvent des dizaines de lignes. Commence par les sessions les plus récentes.
Arrête-toi au bout d'environ 100 documents et rends un lot partiel, plutôt que de tout
traiter d'un coup. Les grands gisements sont `www.education.gouv.fr` (brevet, bac) et
`www.devenirenseignant.gouv.fr` (concours enseignants).

---

## Réintégration (côté dépôt, après le travail de l'agent)

```bash
# 1. Déposer les fichiers hors dépôt, par exemple ~/recup-manuelle/lot-01/
# 2. Remplacer les lignes concernées du lot (même identification) par celles du TSV rendu,
#    puis vérifier en local par empreinte, sans réseau pour ces lignes :
.venv/bin/python -I scripts/collecter_manifeste.py docs/couverture-nationale/collecte-masse/lot-A.tsv \
    --dossier-local ~/recup-manuelle/lot-01 --sans-stockage
python3 scripts/consolider_collecte.py
```

Une ligne `trouve` dont le sha256 ne correspond à aucun fichier déposé est retéléchargée par le
script. Si le site la bloque encore, elle repasse en `bloque` : il ne faut pas la valider à la
main.
