# Couverture nationale des concours — chantier 2015–2026

Objectif confirmé le 17 novembre 2026 : couvrir les concours français accessibles à partir du
bac, y compris après prépa, études supérieures et dans la fonction publique ; produire des
corrigés IA brut et guidé, relus avant publication. Priorité aux sessions **2015 à 2026**, puis
aux archives plus anciennes. Le chantier est engagé ; l'exhaustivité nationale n'est pas acquise.

## Mesurer la couverture

Le registre connu contient **1 068 sujets sources**, dont **1 066 post-bac** après séparation
des deux sujets du Concours général des lycées. **291** disposent d'une paire publique rattachée
après le premier lot IEP (281 au lancement). Le dépôt public contient **295 publications** :
les variantes de filières
ne sont pas autant de sujets différents. Ces nombres sont un état du registre, pas le taux
de couverture de tous les concours français.

Reproduction hors ligne, depuis un checkout à jour :

```bash
PYTHONPATH=src python scripts/inventorier_couverture.py \
  --depot-public ../corriges-public \
  --sources-dir data/sources/annales \
  --debut 2015 --fin 2026 --sortie work/couverture
```

Les sorties JSON, TSV et Markdown distinguent URL déclarée, fichier local, publication
partielle et paire brut/guidé présente. Elles n'effectuent ni téléchargement ni génération.
L'existence d'un lien n'atteste pas sa disponibilité ; la présence des Markdown n'atteste pas
la relecture ou le déploiement. Les archives X antérieures à 2026 du manifeste sont signalées
séparément, sans leur inventer une identité d'épreuve à partir du seul nom de fichier.

## Univers à recenser

L'unité de travail est : **organisateur → banque/concours → voie et spécialité → session →
épreuve → options → documents**. Les écoles qui utilisent le même écrit ne créent pas de
nouveaux sujets. Les conditions d'accès et réformes restent celles du millésime.

Les [inventaires détaillés](couverture-nationale/README.md) constituent une première carte :

| Secteur | Entrées de repérage | Suite nécessaire |
|---|---:|---|
| Ingénieurs, agro-véto, admissions post-bac | 36 | Voies, sujets partagés, archives antérieures à 2026 |
| Commerce, IEP, lettres et ENS | 33 | Langues, années et voies littéraires ou universitaires |
| Fonction publique et enseignement | 62 | Corps, grades, options, académies et organisateurs territoriaux |
| Santé, social, arts, journalisme et autres | 96 | Établissements, formats et frontières concours/examens |

Ces **227 repérages sont non exclusifs**. Ils ne sont pas une liste de 227 concours
élémentaires : ENAC, ESA/EPPA, formations militaires, ENS Design et vétérinaire postbac
présentent notamment des croisements à résoudre.

Les univers officiels servent de listes de contrôle :
[DGAFP](https://www.fonction-publique.gouv.fr/devenir-agent-public/telecharger-les-annales-de-concours),
[Choisir le service public](https://choisirleservicepublic.gouv.fr/passer-un-concours/),
[Parcoursup](https://www.parcoursup.gouv.fr/trouver-une-formation/quelles-formations-sont-accessibles-sur-parcoursup-1318),
[écoles du paramédical, Onisep](https://www.onisep.fr/formation/les-principaux-domaines-de-formation/les-ecoles-du-paramedical),
[écoles nationales d'art, Culture](https://www.culture.gouv.fr/thematiques/arts-plastiques/enseignement-superieur-ecoles-d-art/ecoles-nationales),
[cursus de journalisme reconnus, CPNEJ](https://cpnej.fr/les-cursus-de-journalisme-reconnus-par-le-cpnej/).
Une liste d'établissements ne prouve pas l'existence d'une banque d'écrits publics.

## Chaîne de preuve et de production

Chaque épreuve suit les états : **repérée → sources collectées → identité et consignes
vérifiées → copie IA → brut/guidé → relecture indépendante → CI et PDF → publication R2 →
vérification en production**. Un dossier documentaire fait partie intégrante du sujet.

- Un énoncé officiel en HTML ou texte est recevable avec extraction fidèle, original,
  URL, date et empreinte. Aucun PDF reconstitué n'est présenté comme le document officiel.
- L'absence de rapport de jury ne suffit plus à écarter une épreuve du programme national.
  La provenance reste honnête : copie IA au niveau disponible, limites signalées, relecture
  sur le vrai sujet et les consignes ; aucun avis du jury inventé.
- Le thème ou programme est celui de la session. Les pages déjà passées à 2027 ne sont pas
  injectées dans des sujets 2025 ou 2026. Les références juridiques et faits restent datés.
- Les choix d'un même sujet sont conservés et corrigés séparément, sans imposer au candidat
  de traiter toutes les options. Voir [CORRIGES.md](CORRIGES.md).
- Une session sans concours écrit est **non applicable**, pas un PDF manquant. Un recrutement
  sur dossier ou oral peut disposer de documents publics utiles ; ses épreuves ne sont pas
  transformées en dissertation annuelle fictive.
- Tests propriétaires, accès conditionnés et droits de diffusion restent explicites. Les
  restrictions Geipi, Concours général et ECRICOME en lien seulement restent applicables.
  Aucun formulaire, authentification ou protection d'accès n'est contourné.

## Lots lancés et suivants

La [file de lots structurée](couverture-nationale/lots.json) conserve les dépendances et les
preuves attendues ; le statut n'est jamais déduit de la seule existence d'un fichier.

1. **N0 — HTML et sujets au choix :** support des questions contemporaines IEP en texte,
   provenance et contrôle individuel de chaque dissertation. Le support et ses tests sont
   publiés et vérifiés, y compris pour les repères A/B et les solutions imbriquées du guide.
2. **N1 — IEP questions contemporaines 2015–2026 :** dix sessions écrites réelles ;
   **2020 et 2021 non applicables** selon la banque. Les dix sujets sont collectés et leurs
   identités vérifiées. Les vingt dissertations, dix paires brut/guidé et vingt PDF ont
   été publiés après relecture indépendante ; les dix fiches sont vérifiées en production.
   Chaque session garde ses vrais repères
   (numéros ou lettres), horaires et thèmes. Les rapports purement administratifs ne sont
   pas présentés comme des commentaires de correction.
3. **N2 — Ingénieurs 2025 :** PT, ATS, G2E, écrits propres e3a ; plafond initial de 34
   entrées avant contrôle des formats et mutualisations, puis remontée des archives réelles.
4. **N3 — SCAV :** Licence 2024–2026, puis BUT/BTSA-BTS/Apprentissage ; rapprochement des
   sujets partagés et des anciennes dénominations B/C/C2/DUT.
5. **N4 — Fonction publique :** INSP antérieur à 2025, IRA, banques de finances, justice,
   sécurité et enseignement ; lots bornés par corps, voie, spécialité et session.
6. **N5 — Commerce et lettres :** BCE historique, langues, BEL/BLSES, ENS Lyon, D1 Rennes,
   D2 Paris-Saclay et admissions latérales IEP ; les séries 2015–2018 restent à confirmer
   lorsqu'elles ne figurent pas dans les portails actuels.
7. **N6/N7 — Santé, comptabilité, arts et journalisme :** premiers gisements officiels
   identifiés ; examens de diplôme dans une catégorie distincte, formats pratiques adaptés.
8. **N8 — Dossiers, oraux et ressources conditionnées :** catalogue et modalités, avec
   ressources publiques réellement disponibles et limites explicites.

La priorité détermine l'ordre d'exécution ; elle ne vaut ni autorisation de reproduction,
ni certification qu'une banque est entièrement couverte. Les inventaires sectoriels donnent
les URL consultées, les années confirmées et les points qui exigent encore une vérification.

## Premier lot livré : questions contemporaines IEP

La [PR publique nº 10](https://github.com/knoel99/corriges-concours/pull/10) ajoute les
sessions 2015–2019 et 2022–2026 : vingt dissertations et leurs guides, tous relus par un
agent distinct du rédacteur. Les vingt PDF sont compilés propres. Sept sujets PDF et
six rapports pédagogiques (treize documents, 84 pages) sont publiés et leurs empreintes
ont été vérifiées depuis les routes du site. Les trois sujets HTML restent reliés à leur
page officielle, avec originaux et extractions conservés sans PDF fictif.

Le suivi, les sources, les revues indépendantes et les preuves sont conservés dans le
[tag de données](https://github.com/knoel99/prepa/tree/archive/donnees/iep-questions-contemporaines-2026-11-17).
Cette branche n'a pas été fusionnée dans master. Le code est livré par la PR prepa nº 358,
la documentation API et la synchronisation par la nº 359. Le correctif mobile nº 360
rend Source/Lecture accessibles au-dessus du sommaire ; le parcours réel après
déploiement réussit 84 contrôles sur trois sessions. La publication des corrigés
est le run 44158087186 ; les annales, le run 44155625455 (tentative 2 stricte réussie).

Ce premier lot couvre seulement cette épreuve du concours commun Réseau ScPo. Les autres
épreuves IEP historiques et les lots N2–N8 restent à réaliser. Les inventaires sectoriels
et leurs limites sont le point de départ du lot suivant, en priorité les ingénieurs 2025,
puis la remontée des archives vérifiées. Aucun travail futur n'est présenté comme déjà publié.

## Collecte de masse 2015–2026 (22 novembre 2026)

Huit lots (A scolaire, B professionnel, C Concours général et olympiades, D ingénieurs et
post-bac, E commerce, IEP et lettres, F fonction publique et enseignement, G culture et arts,
H autres secteurs) ont recensé **27 044 documents attendus** dans
`docs/couverture-nationale/collecte-masse/` (prompt : `docs/prompts/collecte-masse.md`).
Chaque URL a ensuite été revérifiée par `scripts/collecter_manifeste.py` (robots.txt, délai
par hôte, PDF lu, sha256, page de garde) ; `scripts/consolider_collecte.py` produit les tables.

| Statut | Lignes |
|---|---:|
| `trouve` (PDF téléchargé, sha256 et page de garde relevés) | 19 947 |
| `bloque` (défi anti-robot, 401/403, robots.txt) | 3 095 |
| `absent` (cherché sur la page notée, non trouvé) | 2 026 |
| `lien_seulement` (diffusion restreinte) | 1 608 |
| `douteux` (page HTML, PDF illisible, empreinte différente) | 182 |
| `non_applicable`, `non_publie`, `oral_seulement` | 177 |
| `trouve_non_verifie`, `incomplet` | 9 |

- `manquants-2015-2026.tsv` : **23 190** sujets ou rapports de jury absents du site.
- `corriges-existants.tsv` : **909** corrigés officiels ou tiers repérés.
- `a-recuperer-manuellement.tsv` : **3 260** documents bloqués, incomplets ou douteux, triés
  par page officielle (surtout `www.education.gouv.fr` 1 671, `concours.univ-lyon1.fr` 729,
  `www.devenirenseignant.gouv.fr` 380). Leur récupération se fait dans un navigateur
  supervisé, sans contournement (`docs/prompts/recuperation-manuelle.md`).

Ces comptes portent sur le registre connu ; ils ne valent pas couverture exhaustive. Les
corrigés du pilote DNB (`archive/donnees/pilote-dnb-corriges`) attendent une relecture
enseignante et ne sont pas publiés.
