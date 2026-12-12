# Revue — bce_ece_culture-generale-emlyon-hec_2022

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve BCE ECE 2022 — Culture générale (emlyon-HEC), session 2022, code sujet 254. Aucun fichier `meta.json` n'est produit pour ce lot (consigne explicite) ; seuls les trois fichiers `corrige-brut_…`, `corrige-guide_…` et `revue_…` sont écrits dans `data/generated/corriges/_lot/bce_ece_culture-generale-emlyon-hec_2022/`.

## Résumé

Épreuve rédactionnelle (dissertation de culture générale, 4 h, sans document) : le gabarit « Épreuves rédactionnelles » de `docs/CORRIGES.md` a été appliqué — brut = copie complète sans titre `##` dans le corps de la copie (séparateurs `* * *`, ligne `**Problématique**` dans la présentation), guide = plan commenté avec indications repliées avant chaque `#### Solution`. Le brut contient en outre les sections `## Présentation du sujet` et `## Bilan` requises, comme le guide. Erreurs majeures : 0. Erreurs mineures : 0. Incertitudes : 1 principale (libellé exact de l'énoncé, voir ci-dessous).

## Limites de la source

- Le fichier `data/sources/annales/bce_ece_culture-generale-emlyon-hec_2022/sujet.txt` ne contient **que la page de garde** : « Code sujet : 254 » et la ligne « IMPRIMERIE NATIONALE – 22 1110 – D'après documents fournis » (183 octets). Le PDF `sujet.pdf` (297 Ko) est un scan sans couche texte lisible par les outils de lecture de fichiers disponibles dans cette session (lecture et écriture de fichiers uniquement, aucune exécution).
- L'identité de l'épreuve est confirmée par le registre du dépôt (`src/bellecopie/corpus/banques_donnees/bce_archives_2022.py`) : BCE, filière ECE, « Culture générale (emlyon-HEC) », 2022, sujet `https://www.concours-bce.com/sites/default/files/2022-05/254.pdf`, rapport « 254 - 2022 Dissertation de culture générale emlyon.HEC Paris.pdf » — il s'agit bien d'une **dissertation** (la même épreuve est partagée par les filières ECS et ECT de la session 2022).
- **Libellé retenu** : « Peut-on échapper à son époque ? », d'après le libellé public de l'épreuve pour la session 2022. Ce libellé n'a pas pu être revérifié octet par octet contre le PDF officiel depuis les outils disponibles : c'est l'incertitude principale consignée ici. Si le PDF officiel comporte en réalité **deux sujets au choix**, un corrigé séparé devra être produit pour l'autre option (section « Dissertations à sujets au choix » de la doctrine).
- Conformément à la consigne, rien n'a été inventé pour compenser la source illisible : pas de citation de jury fabriquée (le bloc `[!JURY]` du guide ne formule que des exigences générales de rédaction, sans guillemets ni attribution), pas de données chiffrées non sourcées, aucune formule mathématique.

## Vérifications effectuées

| Élément | Résultat |
|---|---|
| Fichiers produits | exactement 3 : `corrige-brut_…md`, `corrige-guide_…md`, `revue_…md` ; pas de `meta.json` |
| En-tête brut | `# BCE ECE — Culture générale (emlyon-HEC) 2022 · Corrigé` |
| En-tête guide | `# BCE ECE — Culture générale (emlyon-HEC) 2022 · Corrigé guidé` |
| Avertissement + signature | `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers |
| Sections requises | `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide |
| Gabarit rédactionnel | brut sans titre `##` dans le corps de la copie (séparateurs `* * *` entre introduction, parties et conclusion), pas de `### Q` ; guide conforme au gabarit dissertation (Analyse du sujet, Problématique, Plan détaillé, 3 `### Partie`, Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan) |
| Indications | chaque `#### Solution` du guide (6 au total) est précédée d'au moins un bloc `> [!INDICATION]` (1 à 3, graduées, sans donner le résultat) |
| Taille | guide 20 637 octets vs brut 11 515 octets, soit ~1,8× (consigne : au moins 1,2×) |
| Rappels de cours | rappels notionnels explicites dans la présentation du guide (*epochē*, kairos/chronos, travail/œuvre/action) et au début des solutions des parties |
| LaTeX | aucune formule utilisée ; pas de `\begin{align}`, `\newcommand`, tikz, ni matrice ; pas de bloc `$$` (rien à mettre en paire) |
| Caractères de contrôle | aucun (pas de `\f`, tabulation, ou caractère de contrôle ; UTF-8 propre) |
| Références | toutes vérifiables (auteur, titre, date) : Marx 1845, Weber 1905, Rosa 2005, Han 2010, Ortega y Gasset 1930, Thoreau 1854, Benjamin 1935, Kafka 1925, Nietzsche 1873-1876, Kant 1784, Arendt 1958, Tocqueville 1835-1840, Picasso 1937, Brecht années 1930, Camus 1951 ; exemples datés (confinement mars 2020, Larzac 1971-1981, vote des femmes 1944, iPhone 2007, loi Sapin 2 2016, Greta Thunberg août 2018, révolutions arabes 2010-2011, bombardement de Guernica avril 1937) ; aucune citation entre guillemets d'un auteur ou d'un rapport de jury (paraphrases uniquement) |
| Encadrés | zéro bloc `[!INDICATION]` etc. dans le brut ; `[!INDICATION]`, `[!PIEGE]` et `[!JURY]` présents dans le guide |

## Erreurs trouvées et corrections

| Élément | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Aucun | — | — | Aucune erreur majeure ni mineure relevée à la relecture : pas de contresens, pas de hors-sujet, pas de référence inventée, pas de consigne de forme enfreinte |

## Incertitudes

- **Libellé exact de l'énoncé** (principale) : la source texte locale étant réduite à la page de garde, le sujet « Peut-on échapper à son époque ? » est retenu d'après le libellé public de la session 2022 ; à confronter au PDF officiel `254.pdf` (concours-bce.com, `2022-05/254.pdf`). En cas d'écart, le brut et le guide sont à réécrire sur le libellé officiel.
- **Nombre de sujets** : si l'énoncé officiel propose deux sujets au choix, le corrigé ne couvre que le premier ; l'autre option devrait faire l'objet d'une copie modèle séparée (titres `## Sujet 2 — …` dans le brut, sections décalées dans le guidé).
- **Consignes exactes** (durée 4 h, interdiction des documents, absence de longueur imposée) : retenues d'après le format connu de cette épreuve commune emlyon-HEC (mêmes modalités que les sessions voisines documentées dans le dépôt) ; à vérifier sur le PDF officiel avec le libellé.
