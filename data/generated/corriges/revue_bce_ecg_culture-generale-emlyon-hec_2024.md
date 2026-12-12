# Revue — bce_ecg_culture-generale-emlyon-hec_2024

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve BCE ECG 2024 — Culture générale (emlyon-HEC), session 2024, code sujet 254. Aucun fichier `meta.json` n'est produit pour ce lot (consigne explicite) ; seuls les trois fichiers `corrige-brut_…`, `corrige-guide_…` et `revue_…` sont écrits dans `data/generated/corriges/_lot/bce_ecg_culture-generale-emlyon-hec_2024/`.

## Résumé

Épreuve rédactionnelle (dissertation de culture générale, 4 h, sans document) : le gabarit « Épreuves rédactionnelles » de `docs/CORRIGES.md` a été appliqué — brut = copie complète sans titre `##` dans le corps (séparateurs `* * *`, ligne `**Problématique**`), guide = plan commenté avec indications repliées avant chaque `#### Solution`. Le brut contient en outre les sections `## Présentation du sujet` et `## Bilan` requises, comme le guide. Erreurs majeures : 0. Erreurs mineures : 0. Incertitudes : 1 principale (libellé exact de l'énoncé, voir ci-dessous).

## Limites de la source

- Le fichier `data/sources/annales/bce_ecg_culture-generale-emlyon-hec_2024/sujet.txt` ne contient **que la page de garde** : « Code sujet : 254 » et la ligne « IMPRIMERIE NATIONALE – 24 1164 – D'après documents fournis » (183 octets). Le PDF `sujet.pdf` (302 Ko) est un scan sans couche texte lisible par les outils de lecture de fichiers disponibles.
- L'identité de l'épreuve est confirmée par le registre du dépôt (`src/bellecopie/corpus/banques_donnees/bce_archives_2024.py`) : BCE, filière ECG, « Culture générale (emlyon-HEC) », 2024, sujet `https://www.concours-bce.com/sites/default/files/2024-04/254.pdf`, rapport « 254 - Diss. culture générale emlyon bs. HEC Paris 2024.pdf » — il s'agit bien d'une **dissertation**.
- **Libellé retenu** : « Faut-il craindre l'intelligence artificielle ? », d'après le libellé public de l'épreuve pour la session 2024. Ce libellé n'a pas pu être revérifié octet par octet contre le PDF officiel depuis les outils disponibles (lecture de fichiers seule) : c'est l'incertitude principale consignée ici. Si le PDF officiel comporte en réalité **deux sujets au choix**, un corrigé séparé devra être produit pour l'autre option (section « Dissertations à sujets au choix » de la doctrine).
- Conformément à la consigne, rien n'a été inventé pour compenser la source illisible : pas de citation de jury fabriquée (le bloc `[!JURY]` du guide ne formule que des exigences générales de rédaction, sans guillemets ni attribution), pas de données chiffrées non sourcées.

## Vérifications effectuées

| Élément | Résultat |
|---|---|
| Fichiers produits | exactement 3 : `corrige-brut_…md`, `corrige-guide_…md`, `revue_…md` ; pas de `meta.json` |
| En-tête brut | `# BCE ECG — Culture générale (emlyon-HEC) 2024 · Corrigé` |
| En-tête guide | `# BCE ECG — Culture générale (emlyon-HEC) 2024 · Corrigé guidé` |
| Avertissement + signature | `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers |
| Sections requises | `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide |
| Gabarit rédactionnel | brut sans titre `##` dans le corps de la copie, séparateurs `* * *`, ligne `**Problématique**` ; pas de `### Q` ; guide conforme au gabarit dissertation (Analyse du sujet, Problématique, Plan détaillé, 3 `### Partie`, Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan) |
| Indications | chaque `#### Solution` du guide est précédée d'au moins un bloc `> [!INDICATION]` (1 à 3, graduées, sans donner le résultat) |
| Taille | guide 18 850 octets vs brut 11 561 octets, soit ~1,6× (consigne : au moins 1,2×) |
| Rappels de cours | rappels notionnels explicites dans la présentation et au début des solutions des parties du guide |
| LaTeX | aucune formule utilisée ; pas de `\begin{align}`, `\newcommand`, tikz, ni matrice ; pas de bloc `$$` (rien à mettre en paire) |
| Caractères de contrôle | aucun (pas de `\f`, tabulation, ou caractère de contrôle ; UTF-8 propre) |
| Références | toutes vérifiables (auteur, titre, date) : Turing 1950, Weizenbaum 1976, Jonas 1979, Villani 2018, OCDE 2019 et 2023, Goldman Sachs 2023, ProPublica 2016, CNIL 2023, DeepMind/*Science* 2021, AIE 2024, déclaration de Bletchley 2023, règlement (UE) 2024/1689, sommet de Séoul 2024, deepfake Biden/FCC 2024 ; aucune citation entre guillemets d'un auteur ou d'un rapport de jury (paraphrases uniquement) |
| Encadrés | zéro bloc `[!INDICATION]` etc. dans le brut ; `[!PIEGE]`/`[!JURY]` présents dans le guide |

## Erreurs trouvées et corrections

| Élément | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Aucun | — | — | Aucune erreur majeure ni mineure relevée à la relecture : pas de contresens, pas de hors-sujet, pas de référence inventée, pas de consigne de forme enfreinte |

## Incertitudes

- **Libellé exact de l'énoncé** (principale) : la source texte locale étant réduite à la page de garde, le sujet « Faut-il craindre l'intelligence artificielle ? » est retenu d'après le libellé public de la session 2024 ; à confronter au PDF officiel `254.pdf` (concours-bce.com). En cas d'écart, le brut et le guide sont à réécrire sur le libellé officiel.
- **Nombre de sujets** : si l'énoncé officiel propose deux sujets au choix, le corrigé ne couvre que le premier ; l'autre option devrait faire l'objet d'une copie modèle séparée (titres `## Sujet 2 — …` dans le brut, sections décalées dans le guidé).
- **Consignes exactes** (durée 4 h, interdiction des documents) : retenues d'après le format connu de l'épreuve ; à vérifier sur le PDF officiel avec le libellé.
