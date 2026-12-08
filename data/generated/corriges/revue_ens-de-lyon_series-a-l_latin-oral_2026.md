# Revue — ENS de Lyon Séries A/L — Latin (oral) 2026

Relecture des deux corrigés publiés (`corrige-brut_...md`, `corrige-guide_...md`) avant versement.
Fichiers relus : `data/sources/annales/ens-de-lyon_series-a-l_latin-oral_2026/sujet.txt` (sujet, 4 pages),
`docs/CORRIGES.md` (doctrine), `data/generated/corriges/_ref/exemple_brut.md` et `exemple_guide.md` (forme).

## Choix de structure retenus

- Le sujet est une **liste de loci** (52 textes proposés au tirage) pour deux épreuves (explication de
  texte, spécialité ; traduction et commentaire). Gabarit « épreuve à questions » : chaque texte proposé
  est traité comme une question, `### Q1` à `### Q52` suivis chacun de `#### Solution`, dans l'ordre exact
  du sujet, répartis en quatre parties (I : explication, 12 textes ; II : traduction-commentaire, série
  Lettres et Arts, 21 textes ; III : série Langues vivantes, 11 textes ; IV : série Sciences humaines,
  8 textes). Aucun texte n'est sauté.
- En-tête, avertissement et signature conformes : `# ENS de Lyon Séries A/L — Latin (oral) 2026 · Corrigé`
  (guide : `· Corrigé guidé`), ligne `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`,
  puis `**Rédaction** · mistral-large-4 high · vitesse non renseignée`. Sections `## Présentation du sujet`
  et `## Bilan` présentes dans le brut et dans le guide. Pas de `meta.json` (hors consigne de ce lot).

## Contrôles de forme effectués

- Numérotation : 52 questions `### Q<n>` + 52 `#### Solution` dans chaque fichier ; dans le guide,
  au moins un bloc `> [!INDICATION]` avant chaque solution (1 à 2 indications graduées par question),
  plus des blocs `> [!METHODE]` / `> [!PIEGE]` ponctuels et des rappels de cours en tête de partie.
- Taille : guide = 62 642 octets, brut = 41 323 octets, soit un rapport d'environ **1,52** (≥ 1,2 requis).
- LaTeX : aucun bloc mathématique n'est utilisé dans ce corrigé (oral de latin) ; il n'y a donc aucun
  `\begin{align}`, aucun `\newcommand`, aucun TikZ, aucune matrice, et aucun `$$` (règle des paires
  satisfaite trivialement) ; aucune relation par ligne de bloc à contrôler. Aucun caractère de contrôle
  après correction des coquilles ci-dessous.
- Zéro bloc d'encadré pédagogique (`[!INDICATION]` etc.) dans le brut — vérifié.

## Erreurs trouvées à la relecture et corrections apportées

| Localisation | Erreur | Gravité | Correction |
|---|---|---|---|
| Brut, Q6 | coquille « mêmeTheme » (fusion de mots) | mineure | « même thème » |
| Brut, Q8 | caractère parasite dans « poeta新 » | majeure (caractère non latin parasite) | « *poeta novus* » |
| Brut, Q19 | coquille « regards,_addressage » | mineure | « regards, l'abord » |
| Brut, Q29 | « economía » (espagnol) pour « économie » | mineure | « l'économie du recueil » |
| Brut, Q40 | jeton parasite en caractères cyrilliques dans la parenthèse sur le style | majeure (caractère parasite) | parenthèse réécrite « hyperbates fréquents » |
| Guide, Présentation | coquille « Psyché,punie » (espace manquante) | mineure | « Psyché, punie » |

Aucune erreur de numérotation, d'en-tête ou de structure ; aucune formule mathématique à contrôler.

## Limites de la source (signalées, rien d'inventé)

- Le sujet publié ne contient **que les références** des textes (auteur, œuvre, bornes) : les textes latins
  eux-mêmes n'y figurent pas. Aucun passage latin n'est donc cité verbatim dans les corrigés, et aucune
  traduction littérale n'est produite — aucun contenu n'a été inventé.
- Pour les passages dont le contenu est canonique et certain (Apulée, *Métamorphoses* V-VI : conte de
  Cupidon et Psyché ; Catulle 62, 64, 66, 67, 68, 99, 45 ; Ovide, *Héroïdes* IV, VII, X, XVI, XVII, XIX,
  *Art d'aimer* I et III, *Métamorphoses* VII ; Virgile, *Énéide* IV, 68-83, 279-294, 304-319 ; Sénèque,
  *Phèdre* 360-376 ; Salluste, *Catilina* X, 2-6 ; Quinte-Curce VIII, 14, 42-45, lu comme le combat de
  l'Hydaspes contre Porus), les fiches donnent le contexte, les enjeux, une problématique et un plan.
- Pour **21 fiches sur 52** (certaines lettres de Pline le Jeune — 1.12, 1.10, 1.15, 1.16, 3.1, III, 11 —
  et de Sénèque — 3, 9 (deux extraits), 35, I, 3, I, 9 —, deux élégies de Properce et Tibulle, deux
  *Pontiques*/*Tristes*, trois *exempla* de Valère Maxime, et l'extrait de Justin XII, 6), le contenu
  précis n'est pas déductible du seul locus avec certitude : la fiche donne alors la **méthode** de
  l'épreuve (traduction et commentaire) et les axes sûrs du recueil, en disant explicitement « locus seul
  fourni ». C'est l'application de la règle « figures illisibles : méthode et réponse déductible, limite
  signalée dans la revue ; n'invente rien », transposée à des textes absents du sujet.
- Aucun rapport de jury n'est cité (aucune citation entre guillemets) ; aucun bloc `[!JURY]` n'est
  utilisé, faute de rapport de la session disponible dans le dépôt.
- Incertitude assumée : la localisation exacte de certains extraits d'Apulée (VI, 3,3-5,2 ; VI, 7-8) est
  décrite au niveau de la trame du conte (errance de Psyché, reddition à Vénus), niveau certain, sans
  détail de scène inventé.

## Conclusion

Les trois fichiers du lot sont conformes à la doctrine (forme, structure, taille du guide, interdictions
LaTeX, absence de meta.json) : `corrige-brut_ens-de-lyon_series-a-l_latin-oral_2026.md`,
`corrige-guide_ens-de-lyon_series-a-l_latin-oral_2026.md`,
`revue_ens-de-lyon_series-a-l_latin-oral_2026.md`.
