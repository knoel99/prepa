# Revue — BCE ECS — Mathématiques S (ESSEC-HEC) 2021

**Périmètre.** Session de production pour le slug `bce_ecs_mathematiques-s-essec-hec_2021` : corrigé
brut, corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers uniquement
(pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à réviser n'ont été
fournis.

**Source examinée.**

- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2021/sujet.txt` : 189 octets —
  « Code sujet : 282 », « Tournez la page S.V.P. » (répété), sauts de page (0x0C), mention
  « IMPRIMERIE NATIONALE – 21 1224 – D'après documents fournis ». Aucun énoncé, aucune question,
  aucune donnée numérique.
- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2021/sujet.pdf` : 3 979 862 octets, PDF 1.4
  linéarisé, **8 pages** (`/N 8` dans le dictionnaire de linéarisation), format A4
  (MediaBox 595,276 × 841,89 pt). Chaque page ne comporte qu'une image XObject pleine page
  (`/XObject <</Im0 …>>`) : c'est un **scan**, la couche de texte (polices NAAPER+Arial-BoldMT et
  NAAPER+TimesNewRomanPS-BoldMT) étant cantonnée aux lignes de couverture, d'où le `sujet.txt` de
  189 octets. La lecture de fichier en renvoie le binaire brut (« Binary files are not supported ») :
  le contenu des pages est illisible sans lecture d'image.
- Aucun `sujet.md` OCR de ce slug n'existe dans le dépôt : les journaux de conversion
  (`data/generated/conversions/`) ne couvrent pas cette banque pour cette session.
- Épreuve sœur du même jour : `bce_ecs_mathematiques-2-s-escp-hec_2021` (code **283**, 7 pages,
  « 21 1225 »), même limitation de scan.

**Conséquence sur le corrigé.** Énoncé, numérotation des questions, figures et données numériques
illisibles : aucune question transcrite, aucune solution rédigée, aucune valeur numérique inventée
(règle « n'invente rien »). Les sections `### Q<n>` et `#### Solution` sont donc absentes du brut et du
guidé ; la présentation et le bilan des deux versions le disent, et la présente revue détaille la
limite. Règle appliquée pour les figures illisibles : aucune figure décrite, reconstruite ou inventée.

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts (`# BCE ECS — Mathématiques S (ESSEC-HEC) 2021 · Corrigé` pour le brut,
  `· Corrigé guidé` pour le guidé), avertissement non officiel en italique, puis la ligne de rédaction
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/bce_ecs_mathematiques-s-essec-hec_2021/`, sans `meta.json`.
- Mise en forme : balisage mathématique en ligne, blocs `$$…$$` par paires avec une seule relation par
  bloc, aucune commande LaTeX interdite (environnement align nu, macro personnelle, TikZ), pas de
  matrice, aucun caractère de contrôle, aucun emoji.
- Corrigé guidé plus long que le brut (6 462 octets contre 3 534, rapport ≈ 1,83, supérieur au minimum
  de 1,2), avec des encadrés `> [!INDICATION]` et des rappels de cours.

**Compteurs** — anomalies relevées dans la source fournie, avant rectification :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: toutes (énoncé illisible en lecture de fichiers seule)

**Incertitudes.**

- Durée, calculatrice autorisée ou non, nombre de questions, thèmes 2021 : à lire sur le scan, page par
  page, en production (outil Read sur le PDF, par tranches de 20 pages au plus, cf.
  `docs/prompts/corriges-lot.md`).
- Organisation de la famille (4 h sans calculatrice, préliminaire et parties, numérotation continue,
  questions Scilab) : constatée sur les sessions 2017 et 2018 publiées et lisibles dans ce dépôt ;
  à confirmer sur le sujet 2021 avant toute publication d'un corrigé question par question.
