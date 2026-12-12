# Revue — CCINP TPC — Informatique 2023

**Périmètre.** Session de production pour le slug `ccinp_tpc_informatique_2023` : corrigé brut,
corrigé guidé et présente revue. Outils disponibles : lecture et écriture de fichiers uniquement
(pas de shell, aucune exécution). Aucun rapport de jury ni aucune copie antérieure à réviser n'ont
été fournis pour cette épreuve.

**Source examinée.**

- `data/sources/annales/ccinp_tpc_informatique_2023/sujet.txt` : extraction texte du sujet
  (711 lignes : 10 pages de sujet + 3 pages d'annexes + 8 pages de Document Réponse, TPC5IN,
  session 2023, épreuve de 3 h, calculatrices interdites). Le texte de l'énoncé est complet :
  **22 questions** (Q1–Q22) en cinq parties indépendantes (Partie I : numéro de sécurité sociale
  et clé modulo 97, Q1–Q4 ; Partie II : algorithme de Luhn, Q5–Q9 ; Partie III : QR code version 1,
  matrices 21×21 et rotation, Q10–Q17 ; Partie IV : Dijkstra sur le graphe des serveurs, Q18–Q19 ;
  Partie V : requêtes SQL sur `Gestion_Entreprise`, Q20–Q22). Annexes lisibles : annexe 1 (module
  `Gestion_QRCode` : `open`, `show`, `size`, `getpixel`), annexe 2 (contenu des tables `clients`,
  `produits`, `ventes`), annexe 3 (rappels de syntaxe Python : `str`, `int`, `//`, `%`, slicing).
- `data/sources/annales/ccinp_tpc_informatique_2023/sujet.pdf` : présent mais non lisible en
  lecture de fichiers seule (binaire) ; la couche de texte (`sujet.txt`) est utilisée.

**Figures illisibles et limites (règle « n'invente rien »).**

- **Figures 1 à 5 (QR code)** : images sans texte extrait, mais toutes les données utiles figurent
  dans le texte de l'énoncé : taille de l'image (420×420), taille d'un module (20×20), convention
  1 = blanc / 0 = noir, motif complet du bloc de positionnement 7×7 (exemple de Q12), positions
  des trois blocs (0, 0), (0, 14), (14, 0) (remarque de Q13), et cycle de la rotation illustré par
  l'exemple `tourHoraire(0, 1, mat1)` avec le texte de la figure 5 (b → h → o → i → b, cohérent avec
  le cycle (x, y) → (y, n−1−x) → (n−1−x, n−1−y) → (n−1−y, x) d'une rotation de 90° horaire).
  Aucune valeur numérique n'a été inventée pour Q10–Q17.
- **Figure 6 (graphe des serveurs) et tableau M+ du Document Réponse** : images sans texte extrait,
  et les pages du DR présentes dans `sujet.txt` sont vides (« NE RIEN ÉCRIRE DANS CE CADRE »). Pour
  **Q18–Q19**, seules les valeurs déductibles du texte de l'énoncé sont données : l'élément `B(2A)`
  (M[B] = 2, Parent[B] = A, donc l'arête A–B pèse 2) et, sur la ligne de B, la colonne E choisie à
  l'étape suivante avec la valeur 3. Les trois lignes manquantes de M+ et la valeur numérique du
  plus court chemin A → F ne sont **pas** déductibles de `sujet.txt` seul : la méthode complète
  (règle de construction d'une ligne de M+, relecture à rebours via Parent, squelette Python de
  Dijkstra avec poids en entrée) est donnée, et **aucune valeur numérique de chemin n'est inventée**.
  Cette limite est signalée dans la présentation des deux corrigés et dans leur bilan.

**Vérifications de forme effectuées sur les trois fichiers produits.**

- En-têtes exacts : `# CCINP TPC — Informatique 2023 · Corrigé` (brut) et
  `· Corrigé guidé` (guide), suivis de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`
  puis de `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ;
  titres de partie `## Partie I — …` à `## Partie V — …` repris du sujet.
- Épreuve à questions : chaque question est un `### Q<n>` (Q1 à Q22, aucune sautée) suivi d'un
  `#### Solution` dans le brut ; dans le guidé, chaque `#### Solution` est précédée d'au moins un
  encadré `> [!INDICATION]` (indications graduées, sans le résultat), avec des blocs
  `> [!METHODE]` / `> [!PIEGE]` et des rappels de cours (introductions de partie et rappels
  SQL/Python).
- Corrigé guidé plus long que le brut : 28 178 octets contre 18 411, rapport ≈ 1,53
  (minimum requis : 1,2).
- LaTeX : blocs `$$…$$` par paires, une seule relation par bloc, matrice du bloc de
  positionnement (Q12 du guidé) en `pmatrix`, aucune commande interdite (`\begin{align}` nu,
  `\newcommand`, TikZ), aucun caractère de contrôle, aucun emoji. Code en blocs
  ` ```python ` / ` ```sql `.
- Exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/ccinp_tpc_informatique_2023/` (brut, guidé, revue), **sans**
  `meta.json`, conformément à la consigne.

**Vérifications de fond (exemples de l'énoncé rejoués à la main).**

- Q1–Q4 : `num_secu("2 91 01 75 018 002")` = 2910175018002 ; 2910175018002 mod 97 = 29 donc
  `clef` = 68 ; `num_secu_complet` = 291017501800268 ; `test_num_secu` vrai pour la clé 68, faux
  pour 93 — conformes aux exemples de l'énoncé.
- Q5–Q9 (Luhn) : `num_en_liste(4532015112830465)` = [4, 5, 3, 2, 0, 1, 5, 1, 1, 2, 8, 3, 0, 4, 6, 5] ;
  `tuple_pairs_impairs` = ([6, 0, 8, 1, 5, 0, 3, 4], [5, 4, 3, 2, 1, 1, 2, 5]) ; `traitement_nb_pairs`
  = {'pair': [3, 0, 7, 2, 1, 0, 6, 8], …} ; somme 27 + 23 = 50, multiple de 10 → `True` ; l'exemple
  4762 de l'énoncé donne 2+7+3+8 = 20 → valide. Tous conformes.
- Q10–Q14 : `init(4)` conforme ; `charge_valeur` produit 21×21 triplets (420/20 = 21) ; `cree_bloc`
  identique à l'exemple de Q12 ; positions (0, 0), (0, 14), (14, 0) cohérentes avec un bloc 7×7 dans
  une matrice 21×21 (21 − 7 = 14).
- Q15–Q17 : le cycle (x, y) → (y, n−1−x) → (n−1−x, n−1−y) → (n−1−y, x) redonne bien b → h → o → i
  de la figure 5 pour `tourHoraire(0, 1, mat)` sur une matrice 4×4 ; pour n = 21, la boucle
  x ∈ [0, 10[, y ∈ [x, 20−x[ couvre 110 cycles de 4 (440 éléments) plus le centre fixe (10, 10) =
  441 = 21², chaque cycle une fois.
- Q18–Q19 : méthode donnée (marquage s(M[s], Parent[s]), relaxation des voisins, lecture à rebours) ;
  seules valeurs numériques retenues : B(2A) et E à 3, déductibles du texte ; aucune autre valeur.
- Q20–Q22 : résultats calculés à partir de l'annexe 2 — Q20 : num_secu commençant par 2 = ids
  1, 2, 3 → num_CB formatés 6_767_342_589_219_928, 2_324_563_490_665_454, 9_889_454_573_204_522 ;
  Q21 : clients 1, 2, 5, 6, 7 (DISTINCT) ; Q22 : ventes 2020-06-17 (client 1, produit 3),
  2020-06-21 (client 7, produit 3), 2020-07-19 (client 5, produit 4) → (6767342589219928, Table
  ronde), (8787564521392354, Table ronde), (4745342178563217, Table ovale). Cohérent avec la
  sémantique des clés étrangères de l'énoncé (`ventes.ref_produit` → `produits.id`).

**Compteurs** — anomalies relevées et traitement :

erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0 (les 22 questions sont traitées dans le brut et le guidé ;
Q18–Q19 sont traitées en méthode, la réponse numérique dépendant de la figure 6 et du DR, images
non lisibles dans le texte)

**Incertitudes.**

- Figure 6 (graphe des serveurs, poids des arêtes) et tableau M+ du DR : non extractibles de
  `sujet.txt` ; Q18–Q19 restent donc en méthode + valeurs déductibles (B(2A), E = 3). À compléter
  si une lecture d'image du PDF est disponible en production.
- Q20 : la mise en forme « séparateur de milliers _ » est proposée via `printf('%,d', …)` +
  `REPLACE` (SQLite ≥ 3.38) ; si le dialecte attendu est différent, le filtre `CAST(num_secu AS
  TEXT) LIKE '2%'` (ou l'encadrement entre 2·10^14 et 3·10^14 − 1) reste valable et le formatage
  peut être adapté.
- Q13 : la matrice testée est supposée en 0/1 (conforme aux exemples `mat1`) ; le passage par les
  triplets RVB de `charge_valeur` (Q11) impose une conversion préalable, signalée dans les deux
  corrigés.
- Les squelettes du DR (indentation perdue à l'extraction) sont supposés suivre la syntaxe
  Python standard telle que rédigée dans les deux corrigés.
