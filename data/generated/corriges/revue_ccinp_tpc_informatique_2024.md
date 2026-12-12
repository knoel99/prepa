# Revue — CCINP TPC — Informatique 2024

**Périmètre.** Session de production pour le slug `ccinp_tpc_informatique_2024` : corrigé brut,
corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers uniquement
(pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à réviser n'ont
été fournis pour cette épreuve.

**Source examinée.**

- `data/sources/annales/ccinp_tpc_informatique_2024/sujet.txt` : extraction texte du sujet
  (8 pages de sujet + annexes 1–2 + Document Réponse de 12 pages, TPC5IN, session 2024,
  épreuve de 3 h, calculatrices interdites). Le texte de l'énoncé est complet : 31 questions
  (Q1–Q31) en deux parties indépendantes (Partie I : coloration de graphes, Q1–Q27 ;
  Partie II : base de données géographiques en SQL, Q28–Q31), annexes lisibles (schéma des
  quatre tables, rappels de syntaxe Python incluant `itertools.combinations`).
- `data/sources/annales/ccinp_tpc_informatique_2024/sujet.pdf` : présent mais non lisible en
  lecture de fichiers seule (binaire) ; la couche de texte (`sujet.txt`) est utilisée.
- **Figures illisibles** : la figure 1 (carte des 8 pays) et la figure 2 (graphe Gex) sont des
  images sans texte extrait. Le Document Réponse, en revanche, contient dans le texte la matrice
  d'adjacence **pré-remplie** de Gex (blocs haut-droite et bas-gauche, plus le bloc interne à
  {4,5,6,7}), ce qui ancre la reconstruction du graphe.

**Reconstruction du graphe Gex et limites (règle « n'invente rien »).**

- Arêtes certaines (matrice pré-remplie du DR, cohérente avec sa symétrie) : 0-4, 0-6, 0-7,
  3-4, et la clique complète sur {4,5,6,7} (arêtes 4-5, 4-6, 4-7, 5-6, 5-7, 6-7). C'est
  cohérent avec l'énoncé de Q25 : (4,5,6,7) est une clique de 4 et 0 n'est pas relié à 5.
- Arêtes contraintes par les exemples de l'énoncé : Q9 affirme que 2 est adjacent à 1 et pas à
  0 ; Q10 annonce `colorer1(Gex) = [0,1,0,2,1,0,2,3]`, ce qui impose 0-1, 1-2, 1-3 et au moins
  une arête entre 3 et {0, 2} (pour que C[3] = 2).
- **Choix retenu** : arêtes 0-1, 1-2, 1-3, 2-3 dans le bloc {0,1,2,3} (et pas 0-2 ni 0-3),
  soit la liste d'adjacence `[[1,4,6,7],[0,2,3],[1,3],[1,4],[0,3,5,6,7],[4,6,7],[0,4,5,7],[0,4,5,6]]`,
  degrés `[4,3,2,3,5,3,4,4]`. Ce choix est cohérent avec **tous** les résultats annoncés dans
  le texte (Q9, Q10, Q25). La figure étant une image, on ne peut pas exclure depuis le seul
  texte la variante 0-3 à la place de 2-3 ; cette variante changerait les réponses de Q12 et
  Q20 (et la table des degrés de Q4), qui ont été calculées avec le choix retenu. Les questions
  Q1, Q2, Q4 donnent la méthode et la matrice/liste complètes ; la limite est signalée ici et
  dans la présentation des deux corrigés. Aucune autre valeur n'a été inventée : toutes les
  autres questions (Q5–Q11, Q13–Q19, Q21–Q31) sont indépendantes de la figure.

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts : `# CCINP TPC — Informatique 2024 · Corrigé` (brut) et
  `· Corrigé guidé` (guide), suivis de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`
  puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ;
  titres de partie `## Partie I — …` / `## Partie II — …` repris du sujet.
- Épreuve à questions : chaque question est un `### Q<n>` (Q1 à Q31, aucune sautée) suivi d'un
  `#### Solution` dans le brut ; dans le guidé, chaque `#### Solution` est précédée d'au moins un
  encadré `> [!INDICATION]` (indications graduées, sans le résultat), avec des blocs
  `> [!METHODE]` / `> [!PIEGE]` et des rappels de cours (introductions de partie et
  « Compléments de cours »).
- Corrigé guidé plus long que le brut : 30 416 octets contre 14 818, rapport ≈ 2,05
  (minimum requis : 1,2).
- LaTeX : blocs `$$…$$` par paires, une seule relation par bloc, matrice de Q1 en `pmatrix`,
  aucune commande interdite (`\begin{align}` nu, `\newcommand`, TikZ), aucun caractère de
  contrôle, aucun emoji. Code en blocs ` ```python ` / ` ```sql `.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/ccinp_tpc_informatique_2024/` (brut, guidé, revue), **sans**
  `meta.json`, conformément à la consigne.

**Vérifications de fond.**

- Q10 : la liste annoncée `[0,1,0,2,1,0,2,3]` est redémontrée pas à pas et correspond au graphe
  retenu. Q12 : trace complète dans l'ordre [7,6,5,4,3,2,1,0] → `[4,2,1,0,3,2,1,0]`, 5 couleurs.
  Q20 : ordre Welsh-Powell `[4,0,6,7,1,3,5,2]` → `[1,0,2,1,0,1,2,3]`, 4 couleurs = $n_c$.
- Q17 : la solution applique `renverse` à la **liste des seaux** (et non à la liste aplatie) pour
  obtenir l'exemple `[1,2,3,0,4]` de l'énoncé ; piège signalé dans le guidé. Q27 : le
  `return i + 1` tient compte du `i = i - 1` exécuté après la découverte de la clique.
- Q25 : preuve en deux parties (clique → couleurs distinctes ; $K \setminus \{s\} \subseteq$
  voisins de $s$). Q30/Q31 : la frontière de 'F' peut figurer dans les deux colonnes
  (`OR` / `UNION`), jamais les deux à la fois (`code_pays1 < code_pays2`).

**Compteurs** — anomalies relevées et traitement :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0 (les 31 questions sont traitées dans le brut et le guidé)

**Incertitudes.**

- Figures 1 et 2 (images non OCRisées) : le bloc {0,1,2,3} de la matrice d'adjacence est
  reconstruit par cohérence avec les exemples textuels de l'énoncé (Q9, Q10) ; la variante
  0-3 au lieu de 2-3 n'est pas exclue par le seul texte et modifierait Q4, Q12 et Q20.
  À confirmer sur le PDF page 2 si une lecture d'image est disponible en production.
- Les squelettes du DR (Q9, Q24, Q27) ont été complétés en respectant les commentaires et la
  structure imposés (n, D, C, while pas_fini(C), Ls, return) ; les indentations du PDF
  extrait étant perdues, la version publiée suit la syntaxe Python standard.
