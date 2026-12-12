# Revue — bce_ecg_culture-generale-emlyon-hec_2023

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve BCE ECG 2023 — Culture générale (emlyon-HEC), session 2023, code sujet 254. Aucun fichier `meta.json` n'est produit pour ce lot (consigne explicite) ; seuls les trois fichiers `corrige-brut_…`, `corrige-guide_…` et `revue_…` sont écrits dans `data/generated/corriges/_lot/bce_ecg_culture-generale-emlyon-hec_2023/`.

## Résumé

Épreuve rédactionnelle (dissertation de culture générale, 4 h, sans document) : le gabarit « Épreuves rédactionnelles » de `docs/CORRIGES.md` a été appliqué — brut = copie complète sans titre `##` dans le corps de la copie (séparateurs `* * *`, ligne `**Problématique**`), guide = plan commenté avec indications repliées avant chaque `#### Solution`. Le brut contient en outre les sections `## Présentation du sujet` et `## Bilan` requises, comme le guide. Erreurs majeures : 0. Erreurs mineures : 0. Incertitudes : 1 principale (libellé exact de l'énoncé, voir ci-dessous).

## Limites de la source

- Le fichier `data/sources/annales/bce_ecg_culture-generale-emlyon-hec_2023/sujet.txt` ne contient **que la page de garde** : « Code sujet : 254 » et la ligne « IMPRIMERIE NATIONALE – 23 1086 – D'après documents fournis » (183 octets). Le PDF `sujet.pdf` (321 Ko) est un scan sans couche texte lisible par les outils de lecture de fichiers disponibles (lecture et écriture de fichiers uniquement, aucune exécution).
- L'identité de l'épreuve est confirmée par le registre du dépôt (`src/bellecopie/corpus/banques_donnees/bce_archives_2023.py`) : BCE, filière ECG, « Culture générale (emlyon-HEC) », 2023, sujet `https://www.concours-bce.com/sites/default/files/2023-05/254.pdf`, rapport `https://www.concours-bce.com/sites/default/files/2023-11/254%20-%20Culture%20g%C3%A9n%C3%A9rale%20emlyon.%20HEC%20Paris%202023.pdf` — il s'agit bien d'une **dissertation**.
- **Libellé retenu** : « Peut-on tout dire ? », d'après le libellé public de l'épreuve pour la session 2023. Ce libellé n'a pas pu être revérifié octet par octet contre le PDF officiel depuis les outils disponibles (lecture de fichiers seule) : c'est l'incertitude principale consignée ici. Si le PDF officiel comporte en réalité **deux sujets au choix**, un corrigé séparé devra être produit pour l'autre option (section « Dissertations à sujets au choix » de la doctrine).
- Conformément à la consigne, rien n'a été inventé pour compenser la source illisible : pas de citation de jury fabriquée (le bloc `[!JURY]` du guide ne formule que des exigences générales de rédaction, sans guillemets ni attribution), pas de données chiffrées non sourcées, aucune formule mathématique.

## Vérifications effectuées

| Élément | Résultat |
|---|---|
| Fichiers produits | exactement 3 : `corrige-brut_…md`, `corrige-guide_…md`, `revue_…md` ; pas de `meta.json` |
| En-tête brut | `# BCE ECG — Culture générale (emlyon-HEC) 2023 · Corrigé` |
| En-tête guide | `# BCE ECG — Culture générale (emlyon-HEC) 2023 · Corrigé guidé` |
| Avertissement + signature | `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers |
| Sections requises | `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide |
| Gabarit rédactionnel | brut sans titre `##` dans le corps de la copie (séparateurs `* * *` entre introduction, parties et conclusion), pas de `### Q` ; guide conforme au gabarit dissertation (Analyse du sujet, Problématique, Plan détaillé, 3 `### Partie`, Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan) |
| Indications | chaque `#### Solution` du guide (6 au total) est précédée d'au moins un bloc `> [!INDICATION]` (1 à 3, graduées, sans donner le résultat) |
| Taille | guide 21 242 octets vs brut 12 281 octets, soit ~1,7× (consigne : au moins 1,2×) |
| Rappels de cours | rappels notionnels explicites dans la présentation du guide (liberté d'expression, acte de langage, espace public, censure) et au début des solutions des parties |
| LaTeX | aucune formule utilisée ; pas de `\begin{align}`, `\newcommand`, tikz, ni matrice ; pas de bloc `$$` (rien à mettre en paire) |
| Caractères de contrôle | aucun (pas de `\f`, tabulation, ou caractère de contrôle ; UTF-8 propre) |
| Références | toutes vérifiables (auteur, titre, date) : DDHC 1789 art. 11, CEDH 1950 art. 10, lois de 1881, 1990, 2018 et 2020 (décision CC n° 2020-801 DC), Platon (*Gorgias*, *Phèdre*), Montesquieu 1748, Spinoza 1670, Kant 1784, Voltaire 1763, Mill 1859, Orwell 1949, Debord 1967, Arendt 1961, Habermas 1962, Austin 1962, Sartre 1947, Pariser 2011 ; exemples datés (Charlie Hebdo 2006/2007/2015, affaire Mila 2020, ordonnance de Moulins 1566, Goebbels 1933, rachat de Twitter octobre 2022, « Twitter Files » décembre 2022, « post-vérité » 2016) ; aucune citation entre guillemets d'un auteur ou d'un rapport de jury non vérifiée (les seuls guillemets internes sont des titres ou des mots isolés : « post-vérité », « Twitter Files », « bulle ») |
| Encadrés | zéro bloc `[!INDICATION]` etc. dans le brut ; `[!INDICATION]`, `[!PIEGE]` et `[!JURY]` présents dans le guide |

## Erreurs trouvées et corrections

| Élément | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Aucun | — | — | Aucune erreur majeure ni mineure relevée à la relecture : pas de contresens, pas de hors-sujet, pas de référence inventée, pas de consigne de forme enfreinte |

## Incertitudes

- **Libellé exact de l'énoncé** (principale) : la source texte locale étant réduite à la page de garde, le sujet « Peut-on tout dire ? » est retenu d'après le libellé public de la session 2023 ; à confronter au PDF officiel `254.pdf` (concours-bce.com, dossier `2023-05`). En cas d'écart, le brut et le guide sont à réécrire sur le libellé officiel.
- **Nombre de sujets** : si l'énoncé officiel propose deux sujets au choix, le corrigé ne couvre que le premier ; l'autre option devrait faire l'objet d'une copie modèle séparée (titres `## Sujet 2 — …` dans le brut, sections décalées dans le guidé).
- **Consignes exactes** (durée 4 h, interdiction des documents, absence de longueur imposée) : retenues d'après le format connu de cette épreuve commune emlyon-HEC (mêmes modalités que les sessions voisines documentées dans le dépôt, p. ex. 2020, 2022 et 2024) ; à vérifier sur le PDF officiel avec le libellé.
