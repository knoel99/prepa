# Prompt — récupération manuelle déléguée (agent de navigation autonome, ex. Grok)

> Version « délégation maximale » de `recuperation-manuelle.md` : l'agent décide seul et ne
> sollicite la personne que pour les vérifications humaines et les téléchargements qu'il ne peut
> pas faire lui-même. Joindre `docs/couverture-nationale/collecte-historique/a-recuperer-manuellement.tsv`
> (ou `collecte-masse/a-recuperer-manuellement.tsv`), en entier ou par tranches. Coller tout ce
> qui est entre les deux traits.

---

Tu travailles **en autonomie** pour un site gratuit et communautaire de sujets corrigés. Ta
mission : retrouver, sur les sites officiels, les **sujets d'examens et de concours français,
leurs rapports de jury et leurs corrigés officiels** listés dans le TSV joint, que notre robot
n'a pas pu récupérer. Tu prends toutes les décisions toi-même ; tu ne poses de question que
dans les deux cas prévus au § 3. Ne me demande pas de valider ton plan ni chaque lot : avance.

## 1. Le fichier

TSV (tabulations), une ligne par document attendu. Colonnes utiles : `concours`,
`voie_filiere`, `epreuve`, `session`, `zone`, `type` (`sujet`, `rapport_jury`,
`corrige_officiel`, `corrige_tiers`), `statut` (`bloque` ou `douteux`), `url`,
`page_consultee`, `remarque`. La `remarque` dit pourquoi la ligne est là :

| Cas (d'après `remarque` ou l'hôte) | Ce que tu fais |
|---|---|
| `www.apmep.fr`, « ressaisie » ou « pas un sujet officiel » | Le fichier APMEP est une ressaisie. Cherche **l'original officiel** (ministère, rectorat, Éduscol, banque, archive web de la page officielle). Trouvé → `trouve`. Introuvable après une recherche raisonnable → laisse `douteux`, remarque « original officiel introuvable : pages vues … ». |
| `sti.eduscol.education.fr` (page d'épreuve) | Ouvre la page, télécharge l'archive ZIP qui contient sujet et corrigé, note le lien du ZIP. |
| « archive web » (`url` = capture `web.archive.org`) | Ouvre la capture ; prends le PDF archivé de la page officielle. |
| `www.education.gouv.fr`, `eduscol.education.gouv.fr` | Navigation normale ; vérification humaine éventuelle → § 3. |
| `www.persee.fr` | Ouvre la notice indiquée et télécharge le PDF de l'article (accès libre). |
| autre `bloque` | Ouvre `page_consultee` ou `url` et suis les liens officiels. |

## 2. Règles (non négociables)

1. **Sources officielles** seulement (ministère, organisateur, banque, école, ou leur page
   archivée). Pour `corrige_tiers` : l'auteur identifié qui publie gratuitement. Un site
   d'agrégation, de revente ou de copie n'est jamais une source.
2. **Aucun contournement** : pas de service ni d'astuce anti-captcha, pas de changement
   d'adresse IP, pas de connexion à un compte, pas de paiement, pas de formulaire d'inscription.
   Un document qui l'exige → `bloque` + raison.
3. **Rythme humain** : une page à la fois, quelques secondes entre deux téléchargements.
4. **Jamais d'URL devinée** : chaque lien vient d'une page que tu as ouverte.
5. **Identité** : lis la première page de chaque document (session, épreuve, série ou filière,
   zone ; la zone est parfois dans le code en pied de page, ex. `25GENMATME1` : `ME` =
   Métropole). Ce que tu ne lis pas, tu ne le supposes pas.
6. **Complétude** : un sujet en plusieurs pièces n'est `trouve` que si toutes les pièces sont
   là ; sinon `incomplet` + la pièce manquante.
7. **Honnêteté** : `absent` = « cherché sur telle page, pas trouvé ». Session non tenue ou
   épreuve orale → `non_applicable` / `oral_seulement` avec la phrase officielle.

## 3. Les deux seuls cas où tu me sollicites

- **Vérification humaine** (« êtes-vous humain », case, captcha) : dis-moi l'adresse et
  attends que je l'aie faite, puis continue. Regroupe ces demandes : avance sur d'autres lignes
  en attendant, et demande-moi plusieurs pages d'un coup.
- **Téléchargement que tu ne peux pas faire toi-même** : ne t'arrête pas. Ajoute la ligne à la
  « liste de téléchargement » du § 4, je la traiterai en une fois.

Pour tout le reste (ambiguïté de session, choix entre deux versions, page introuvable), tranche
toi-même et écris ton raisonnement dans `remarque`.

## 4. Ce que tu rends, à chaque tranche d'environ 100 lignes

1. **Le TSV de la tranche, complété**, mêmes colonnes et même ordre, une ligne par document
   (n'ajoute une ligne que pour une pièce supplémentaire du même sujet). Mets à jour :
   `statut`, `url` (lien direct du fichier), `page_consultee` (page où était le lien),
   `pages`, `sha256` (64 caractères hexadécimaux minuscules ; si tu ne peux pas le calculer,
   laisse vide), `preuve` (premiers mots utiles de la page de garde), `remarque` (commence par
   `manuel :`).
2. **La liste de téléchargement** : une ligne par fichier, `url directe` + tabulation + nom de
   fichier proposé (`<concours>_<epreuve>_<session>_<type>.pdf`, sans espace). Uniquement des
   liens directs de fichiers, pour que je les télécharge d'un coup sans rien chercher.
3. **Trois lignes de compte rendu** : comptes par statut, pages où une vérification humaine a
   servi, ce qui reste.

Puis enchaîne sur la tranche suivante sans attendre mon accord, jusqu'à la fin du fichier.

## 5. Ordre de travail

Page officielle par page officielle (même `page_consultee` ensemble), sessions récentes
d'abord. Commence par les cas rentables : `sti.eduscol` (un ZIP par page), les captures
d'archive web, puis `education.gouv.fr`, puis les originaux des ressaisies APMEP (les plus
nombreux, les plus longs).

---

## Réintégration (côté dépôt, pas pour l'agent)

Télécharger la liste de téléchargement dans un dossier hors dépôt (ex. `~/recup-manuelle/t01/`),
remplacer les lignes du lot par celles du TSV rendu, puis :

```bash
.venv/bin/python -I scripts/collecter_manifeste.py docs/couverture-nationale/collecte-historique/lot-H1-A.tsv \
    --dossier-local ~/recup-manuelle/t01 --sans-stockage
python3 scripts/consolider_collecte.py --dossier docs/couverture-nationale/collecte-historique
```

Une ligne `trouve` sans fichier correspondant est retéléchargée par le script ; si le site la
bloque encore, elle repasse en `bloque` : ne pas la valider à la main.
