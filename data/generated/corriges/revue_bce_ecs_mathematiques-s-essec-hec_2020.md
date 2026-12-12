# Revue — BCE ECS — Mathématiques S (ESSEC-HEC) 2020

**Périmètre.** Session de production pour le slug `bce_ecs_mathematiques-s-essec-hec_2020` : corrigé
brut, corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers uniquement
(pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à réviser n'ont été
fournis.

**Source examinée.**

- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2020/sujet.txt` : 235 octets —
  « Code sujet : 282 », « Tournez la page S.V.P. » (répété), marqueurs de pagination 1/6 à 6/6,
  sauts de page (0x0C), mention « IMPRIMERIE NATIONALE – 20 1069 – D'après documents fournis ».
  Aucun énoncé, aucune question, aucune donnée numérique.
- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2020/sujet.pdf` : 2 739 128 octets,
  paginé de 1/6 à 6/6 (6 pages, format A4 d'après les marqueurs). La couche de texte extraite
  (`sujet.txt`) se réduit aux seules lignes de couverture : le corps du sujet n'est pas disponible
  en texte. La lecture de fichier sur le PDF renvoie un refus (« Binary files are not supported ») :
  le contenu des pages est illisible sans lecture d'image.
- Aucun `sujet.md` OCR de ce slug n'existe dans le dépôt : les journaux de conversion
  (`data/generated/conversions/`) couvrent d'autres banques pour cette période.
- Épreuve sœur du même jour : `bce_ecs_mathematiques-2-s-escp-hec_2020` (code **283**, 6 pages,
  « 20 1070 – D'après documents fournis », `sujet.txt` de 238 octets), même limitation de source.

**Conséquence sur le corrigé.** Énoncé, numérotation des questions, figures et données numériques
illisibles : aucune question transcrite, aucune solution rédigée, aucune valeur numérique inventée
(règle « n'invente rien »). Les sections `### Q<n>` et `#### Solution` sont donc absentes du brut et du
guidé ; la présentation et le bilan des deux versions le disent, et la présente revue détaille la
limite. Règle appliquée pour les figures illisibles : aucune figure décrite, reconstruite ou inventée.

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts (`# BCE ECS — Mathématiques S (ESSEC-HEC) 2020 · Corrigé` pour le brut,
  `· Corrigé guidé` pour le guidé), avertissement non officiel en italique, puis la ligne de rédaction
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/bce_ecs_mathematiques-s-essec-hec_2020/`, sans `meta.json`.
- Mise en forme : balisage mathématique en ligne, blocs `$$…$$` par paires avec une seule relation par
  bloc, aucune commande LaTeX interdite (environnement align nu, macro personnelle, TikZ), aucune
  matrice, aucun caractère de contrôle, aucun emoji.
- Corrigé guidé plus long que le brut (6 773 octets contre 3 735, rapport ≈ 1,81, supérieur au minimum
  de 1,2), avec des encadrés `> [!INDICATION]` et des rappels de cours.

**Compteurs** — anomalies relevées dans la source fournie, avant rectification :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: toutes (énoncé illisible en lecture de fichiers seule)

**Incertitudes.**

- Durée, calculatrice autorisée ou non, nombre de questions, thèmes 2020 : à lire sur le scan, page
  par page, en production (lecture du PDF par tranches), avant toute rédaction question par question.
- Organisation de la famille (4 h sans calculatrice, préliminaire et parties, numérotation continue,
  questions Scilab en fin de sujet) : constatée sur les sessions 2017 et 2018 publiées et lisibles
  dans ce dépôt (`bce_ecs_mathematiques-s-hec_2017`, `bce_ecs_mathematiques-s-hec_2018`) ; à confirmer
  sur le sujet 2020 avant toute publication d'un corrigé question par question.
