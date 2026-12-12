# Agro-Véto Licence — Mathématiques-Physique 2017 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre de la relecture

Relecture des deux corrigés produits pour l'épreuve écrite de mathématiques du concours Agro-Véto, voie B (Licence), session 2017 (slug `agro-veto_licence_mathematiques-physique_2017`) : `corrige-brut_...md` et `corrige-guide_...md`.

## Limite de la source (signalée, majeure)

- La couche texte de la source (`data/sources/annales/agro-veto_licence_mathematiques-physique_2017/sujet.txt`, lue en entier, 71 lignes) **ne contient que le rapport du jury** de la session 2017 (trois exercices décrits, observations par exercice, conseils de rédaction, moyenne 6/12, écart type 3).
- Le fichier `sujet.pdf` à côté contient les pages de l'énoncé, mais ce sont des **images sans couche texte lisible** : intitulés exacts des questions, figures, énoncés des fonctions/lois/matrices et données numériques ne sont pas accessibles en lecture de fichiers texte.
- **Conséquence** : la numérotation Q1–Q14 a été reconstruite d'après l'ordre des questions décrites dans le rapport du jury ; chaque solution donne la **méthode complète** et le **résultat déductible** (formules générales : encadrement intégré, théorème fondamental, $f'(0)=g(0)$, DL intégré, formule de Leibniz, lois de Poisson/exponentielle, loi image, $\cos u=1\iff u\in2\pi\mathbb{Z}$, critère de diagonalisabilité, $A=PDP^{-1}$). **Aucune donnée chiffrée, aucune fonction, matrice ou figure spécifique à l'énoncé n'a été inventée**, conformément à la règle « figures illisibles : méthode et réponse déductible ; n'invente rien ».
- Toute valeur numérique qui aurait dû être lue sur une figure ou un énoncé chiffré est remplacée par la méthode de lecture, avec cette limite rappelée dans la présentation du brut, dans celle du guidé et dans le bilan.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Ensemble du sujet | Source incomplet (énoncé en images, non lisible en texte) | Majeure (signalée, non corrigeable ici) | Numérotation et contenu reconstruits d'après le rapport du jury ; limite signalée dans la présentation, le bilan et la présente revue |
| Q10 | Risque d'oubli des solutions de $\cos u = 1$ au-delà de $u=0$ (piège signalé par le jury) | Mineure | Solution complète : $u\in2\pi\mathbb{Z}$, puis réduction à $\{0\}$ pour une variable entière via l'irrationalité de $\pi$ |
| Q11 | Risque de probabilités $>1$ ou négatives (constaté par le jury) | Mineure | Vérification systématique $0\le p\le 1$ et encadrement $-1\le\cos u\le 1$ exigés dans la solution |
| Q7 | Intégration par parties inutile sur une primitive évidente (constaté par le jury) | Mineure | Primitive directe affirmée, piège explicité dans le guidé |
| Q13 | Affirmations fausses relevées par le jury (« inversible donc diagonalisable », « deux valeurs propres donc non diagonalisable ») | Mineure | Contre-exemples et critère correct $\sum\dim E_\lambda=n$ donnés dans les deux corrigés |
| Q6 | Dérivée d'intégrale à bornes variables non maîtrisée (constaté par le jury) | Mineure | Formule de Leibniz écrite en entier, avec le cas des bornes constantes |

Aucune erreur mathématique interne aux solutions n'a été relevée ; aucune référence externe ni aucun chiffre non justifié n'a été introduit.

## Vérifications formelles

- En-têtes conformes : `# Agro-Véto Licence — Mathématiques-Physique 2017 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; questions en `### Q<n>` suivies de `#### Solution` dans les deux fichiers.
- Guide : au moins une `> [!INDICATION]` avant chaque `#### Solution`, indications graduées, rappels de cours en tête de partie, blocs `> [!METHODE]` / `> [!PIEGE]` ; taille du guide ≈ 1,6 × celle du brut (15,6 Ko contre 9,6 Ko), conforme à la consigne « au moins 1,2 fois la taille du brut ».
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; matrice en `pmatrix` (`\begin{pmatrix}…\end{pmatrix}`) ; `$$…$$` utilisés par paires, une seule relation par ligne de bloc ; résultats finaux en `\boxed{…}` ; aucun caractère de contrôle ; aucun emoji.
- Trois fichiers écrits exactement dans `data/generated/corriges/_lot/agro-veto_licence_mathematiques-physique_2017/` (brut, guidé, revue) ; pas de `meta.json`.

## Points de vigilance pour une version ultérieure

- Si une version OCRisée de `sujet.pdf` devient disponible, remplacer les réponses « méthode + résultat déductible » par les énoncés exacts, les données chiffrées et les valeurs numériques lues sur les figures, en conservant la numérotation du sujet officiel.
- Le rapport du jury étant la seule source textuelle, les titres d'exercices (« Exercice 1 — analyse fonctionnelle », etc.) sont des intitulés de travail déduits du rapport, pas les titres exacts du cahier.
