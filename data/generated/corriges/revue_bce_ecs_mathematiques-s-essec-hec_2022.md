# Revue — BCE ECS — Mathématiques S (ESSEC-HEC) 2022

**Périmètre.** Session de production du lot pour le slug `bce_ecs_mathematiques-s-essec-hec_2022` :
corrigé brut, corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers
uniquement (pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à réviser
n'ont été fournis.

**Source examinée.**

- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2022/sujet.txt` : 112 octets, 3 lignes —
  « Code sujet : 282 », sauts de page (0x0C), mention « IMPRIMERIE NATIONALE – 22 1124 – D'après
  documents fournis ». Aucun énoncé, aucune question, aucune donnée numérique.
- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2022/sujet.pdf` : 5 pages (Count 5 dans la
  structure PDF), chaque page étant une image JPEG pleine page (3510 × 2482, DCTDecode) ; aucune couche
  de texte. La lecture de fichier en renvoie le binaire brut (les autres scans de la banque renvoient
  « Binary files are not supported ») : le contenu des pages est illisible sans lecture d'image.
- Aucun `sujet.md` OCR de ce slug n'existe dans le dépôt : les journaux de conversion
  (`data/generated/conversions/`) ne couvrent que d'autres banques et aucune clé `annales/bce/…`
  n'y figure.
- Épreuve sœur du même jour : `bce_ecs_mathematiques-2-s-escp-hec_2022` (code 283, 6 pages), même
  limitation de scan.

**Conséquence sur le corrigé.** Énoncé, numérotation des questions, figures et données numériques
illisibles : aucune question transcrite, aucune solution rédigée, aucune valeur numérique inventée
(règle « n'invente rien »). Les sections `### Q<n>` et `#### Solution` sont donc absentes du brut et du
guidé ; la présentation et le bilan des deux versions le disent, et la présente revue détaille la
limite. Règle appliquée pour les figures illisibles : aucune figure décrite, reconstruite ou inventée.

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts (`· Corrigé` pour le brut, `· Corrigé guidé` pour le guidé), avertissement non
  officiel en italique, puis la ligne de rédaction
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/bce_ecs_mathematiques-s-essec-hec_2022/`, sans `meta.json`.
- Mise en forme : balisage mathématique en ligne, un seul bloc `$$…$$` par paires avec une relation par
  ligne, aucune commande LaTeX interdite (environnement align, macro personnelle, TikZ), aucune
  matrice, aucun caractère de contrôle, aucun emoji.
- Corrigé guidé plus long que le brut (rapport d'environ 1,8, supérieur au minimum de 1,2), avec un
  encadré d'indication et des rappels de cours.

**Compteurs** — anomalies relevées dans la source fournie, avant rectification :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: toutes (énoncé illisible en lecture de fichiers seule)

**Incertitudes.**

- Durée, calculatrice autorisée ou non, nombre de questions, thèmes 2022 : à lire sur le scan, page par
  page, en production (outil Read sur le PDF, par tranches de 20 pages au plus, cf.
  `docs/prompts/corriges-lot.md`).
- Organisation de la famille (4 h sans calculatrice, préliminaire et parties, numérotation continue,
  questions Scilab) : constatée sur les sessions 2017 et 2018 publiées et lisibles dans ce dépôt ;
  à confirmer sur le sujet 2022 avant toute publication d'un corrigé question par question.
