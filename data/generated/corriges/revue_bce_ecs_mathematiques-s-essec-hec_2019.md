# Revue — BCE ECS — Mathématiques S (ESSEC-HEC) 2019

**Périmètre.** Session de production pour le slug `bce_ecs_mathematiques-s-essec-hec_2019` : corrigé
brut, corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers
uniquement (pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à
réviser n'ont été fournis.

**Source examinée.**

- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2019/sujet.txt` : 266 octets, lu en entier —
  « J. 19 1197 », « Code sujet : 282 », « Tournez la page S.V.P. » (répété), marqueurs de pagination
  1/6 à 6/6, sauts de page (0x0C), mention « IMPRIMERIE NATIONALE – D'après documents fournis ».
  Aucun énoncé, aucune question, aucune donnée numérique.
- `data/sources/annales/bce_ecs_mathematiques-s-essec-hec_2019/sujet.pdf` : 1 319 505 octets,
  paginé de 1/6 à 6/6 (6 pages, format A4 d'après les marqueurs). La lecture de fichier sur le PDF
  renvoie un refus (« Binary files are not supported ») : le contenu des pages est illisible sans
  lecture d'image. Les sondes laissées dans `.construction/` (`pdf_skeleton.txt`,
  `stream_manifest.json`, `stream_obj*.txt`) confirment que les flux du PDF sont des données d'image
  compressées, sans couche de texte exploitable.
- Aucun `sujet.md` OCR de ce slug n'existe dans le dépôt : les journaux de conversion
  (`data/generated/conversions/`) couvrent d'autres banques pour cette période.
- Épreuve sœur du même jour : `bce_ecs_mathematiques-2-s-escp-hec_2019` (code **283**, 5 pages,
  « J. 19 1198 – D'après documents fournis », `sujet.txt` de 238 octets, même limitation de source),
  dont le corrigé 2019 est publié et lisible dans ce dépôt (16 questions, fonction logistique, lois
  logistiques, moindres carrés, Scilab ; 4 h sans calculatrice) : elle corrobore l'organisation de la
  session 2019 sans rien révéler du contenu propre au code 282.

**Conséquence sur le corrigé.** Énoncé, numérotation des questions, figures et données numériques
illisibles : aucune question transcrite, aucune solution rédigée, aucune valeur numérique inventée
(règle « n'invente rien »). Les sections `### Q<n>` et `#### Solution` sont donc absentes du brut et du
guidé ; la présentation et le bilan des deux versions le disent, et la présente revue détaille la
limite. Règle appliquée pour les figures illisibles : aucune figure décrite, reconstruite ou inventée.

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts (`# BCE ECS — Mathématiques S (ESSEC-HEC) 2019 · Corrigé` pour le brut,
  `· Corrigé guidé` pour le guidé), avertissement non officiel en italique, puis la ligne de rédaction
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/bce_ecs_mathematiques-s-essec-hec_2019/`, sans `meta.json`.
- Mise en forme : balisage mathématique en ligne, blocs `$$…$$` par paires avec une seule relation
  par bloc, aucune commande LaTeX interdite (environnement align nu, macro personnelle, TikZ), aucune
  matrice, aucun caractère de contrôle, aucun emoji.
- Corrigé guidé plus long que le brut (7 119 octets contre 3 971, rapport ≈ 1,79, supérieur au
  minimum de 1,2), avec des encadrés `> [!INDICATION]` et des rappels de cours.

**Compteurs** — anomalies relevées dans la source fournie, avant rectification :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: toutes (énoncé illisible en lecture de fichiers seule)

**Incertitudes.**

- Durée, calculatrice autorisée ou non, nombre de questions, thèmes 2019 du code 282 : à lire sur le
  scan, page par page, en production (lecture du PDF par tranches), avant toute rédaction question
  par question.
- Organisation de la famille (4 h sans calculatrice, préliminaire et parties, numérotation continue,
  questions Scilab en fin de sujet) : constatée sur les sessions 2017 et 2018 publiées et lisibles
  dans ce dépôt (`bce_ecs_mathematiques-s-hec_2017`, `bce_ecs_mathematiques-s-hec_2018`) et sur
  l'épreuve sœur ESCP-HEC 2019 publiée (`bce_ecs_mathematiques-2-s-escp-hec_2019`) ; à confirmer
  sur le sujet 2019 ESSEC-HEC avant toute publication d'un corrigé question par question.
