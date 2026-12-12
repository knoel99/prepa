# Revue — bce_ece_culture-generale-emlyon-hec_2021

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve BCE ECE 2021 — Culture générale (emlyon-HEC), session 2021, code sujet 254. Aucun fichier `meta.json` n'est produit pour ce lot (consigne explicite) ; seuls les trois fichiers `corrige-brut_…`, `corrige-guide_…` et `revue_…` sont écrits dans `data/generated/corriges/_lot/bce_ece_culture-generale-emlyon-hec_2021/`.

## Résumé

Épreuve rédactionnelle (dissertation de culture générale, 4 h, sans document, sans longueur imposée) : le gabarit « Épreuves rédactionnelles » de `docs/CORRIGES.md` a été appliqué — le brut porte les sections `## Présentation du sujet` et `## Bilan` requises plus un corps sans titre `##` (ligne `**Problématique**` présente), le guide suit le gabarit dissertation (Analyse du sujet, Problématique, Plan détaillé, trois `### Partie`, Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan), chaque `#### Solution` du guide (6 au total) étant précédée d'au moins un bloc `> [!INDICATION]`. Erreurs majeures : 0. Erreurs mineures : 0. Incertitudes : 1 principale (libellé exact de l'énoncé, voir ci-dessous).

## Limites de la source

- Le fichier `data/sources/annales/bce_ece_culture-generale-emlyon-hec_2021/sujet.txt` a été **lu en entier** : 183 octets, 7 lignes, la **page de garde seule** — « Code sujet : 254 » et la ligne « I M P R I M E R I E N A T I O N A L E – 21 1208 – D'après documents fournis » (le caractère de saut de page du fichier n'est pas repris dans les corrigés). Le PDF `sujet.pdf` (295 149 octets) est un fichier binaire que les outils de lecture seule de cette session ne peuvent pas lire (lecture refusée ; aucune exécution ni OCR possible).
- L'identité de l'épreuve est confirmée par le registre du dépôt (`src/bellecopie/corpus/banques_donnees/bce_archives_2021.py`) : BCE, filières ECE/ECS/ECT, « Culture générale (emlyon-HEC) », 2021, sujet `https://www.concours-bce.com/sites/default/files/2021-05/254.pdf`, rapport « 254 - 2021 Culture générale HEC.emlyon.pdf » (dossier `2021-09`) — il s'agit bien d'une **dissertation** (question unique, sans numérotation).
- **Conséquence, assumée conformément à la règle « n'inventer rien »** : l'intitulé du sujet 254 n'étant lisible dans aucune source disponible localement, **aucun libellé, aucune problématique, aucun plan, aucune copie modèle ni aucune référence de contenu n'est attribué au sujet 254**. Le brut donne les éléments déductibles (identité de l'épreuve, consignes usuelles, méthode exigée et barème) et la méthode complète de la dissertation ; le guide détaille cette méthode étape par étape. C'est la même conduite que les corrigés déposés dans ce `_lot` pour les autres épreuves 2021 illisibles (ESH 2021, contraction 2021), à la différence des sessions 2020/2022/2024 de la même épreuve, dont le libellé public était connu et a été traité en copie complète.
- Rien n'a été inventé pour compenser la source illisible : pas de citation de jury fabriquée (le bloc `[!JURY]` du guide ne formule que des exigences générales de rédaction, sans guillemets ni attribution directe au rapport 2021, illisible), pas de données chiffrées non sourcées, aucune formule mathématique.

## Vérifications effectuées

| Élément | Résultat |
|---|---|
| Fichiers produits | exactement 3 : `corrige-brut_…md`, `corrige-guide_…md`, `revue_…md` ; pas de `meta.json` |
| En-tête brut | `# BCE ECE — Culture générale (emlyon-HEC) 2021 · Corrigé` |
| En-tête guide | `# BCE ECE — Culture générale (emlyon-HEC) 2021 · Corrigé guidé` |
| Avertissement + signature | `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis `**Rédaction** · mistral-large-4 high · vitesse non renseignée` dans les deux fichiers |
| Sections requises | `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide |
| Gabarit rédactionnel | brut : aucun titre `##` dans le corps (hors les deux sections requises), pas de `### Q`, ligne `**Problématique**` présente ; guide : sections du gabarit dissertation (Analyse du sujet, Problématique, Plan détaillé, 3 `### Partie`, Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan) |
| Indications | chaque `#### Solution` du guide (6) précédée d'au moins un `> [!INDICATION]` (1 à 3, graduées, sans donner de résultat) |
| Taille | guide 18 679 octets vs brut 7 622 octets, soit ≈ 2,45× (consigne : au moins 1,2×) |
| Rappels de cours | rappels notionnels explicites dans la présentation du guide (démonstration vs récitation, problématique, plan, numérotation apparente proscrite, références, exemples, barème par tranches) et lignes « Rappel notionnel » dans les solutions |
| LaTeX | aucune formule utilisée ; pas de `\begin{align}`, `\newcommand`, tikz, ni matrice ; aucun bloc `$$` (rien à mettre en paire) |
| Caractères de contrôle | aucun (pas de saut de page, tabulation ou autre caractère de contrôle ; UTF-8 propre) |
| Encadrés | zéro bloc `[!INDICATION]` etc. dans le brut ; `[!INDICATION]`, `[!PIEGE]` et `[!JURY]` présents dans le guide |
| Références citées | toutes vérifiables dans le dépôt ou auprès de la banque : registre `src/bellecopie/corpus/banques_donnees/bce_archives_2021.py` ; URLs `2021-05/254.pdf` et `2021-09/254 - 2021 Culture générale HEC.emlyon.pdf` (concours-bce.com) ; `docs/BAREME-DISSERTATION.md` (rapport culture générale BCE 2025) ; corrigés publiés des sessions 2020, 2022, 2024 de la même épreuve. Aucune citation entre guillemets d'un auteur ou d'un rapport non lu ; les citations entre guillemets reprises du rapport 2025 via `docs/BAREME-DISSERTATION.md` (« la problématique n'est pas le sujet », « une problématisation efficace, un plan cohérent et une démonstration qui s'appuie sur des références riches et variées ») sont celles consignées dans ce document du dépôt |

## Erreurs trouvées et corrections

| Élément | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Guide, partie III (III.3) | coquille parasite (caractères CJK égarés) dans la puce « Se relire » | mineure | puce réécrite proprement (orthographe, connecteurs, progression, absence de numérotation apparente, respect du sujet, conclusion) |
| Aucun autre | — | — | Pas d'autre contresens, hors-sujet, référence inventée ni consigne de forme enfreinte à la relecture |

## Incertitudes

- **Libellé exact de l'énoncé** (principale) : la source texte locale étant réduite à la page de garde, l'intitulé de la dissertation 2021 n'est pas connu de cette session et n'est pas reproduit. À lire sur le PDF officiel `254.pdf` (concours-bce.com, dossier `2021-05`) par OCR de la page 1 ; en cas de divergence avec un libellé public, le brut et le guide sont à réécrire en copie complète sur le libellé officiel (comme pour les sessions 2020, 2022, 2024).
- **Nombre de sujets** : si l'énoncé officiel propose deux sujets au choix, le corrigé ne couvrirait que le premier ; l'autre option devrait faire l'objet d'une copie modèle séparée (titres `## Sujet 2 — …` dans le brut, sections décalées dans le guidé, section « Dissertations à sujets au choix » de la doctrine).
- **Consignes exactes** (durée 4 h, interdiction des documents, absence de longueur imposée) : retenues d'après le format connu de cette épreuve commune emlyon-HEC, documenté dans ce dépôt pour les sessions voisines (2020, 2022, 2024) ; à vérifier sur le PDF officiel avec le libellé.

## Pour compléter plus tard

Extraire la page 1 du PDF (OCR ou décompression), y lire l'intitulé, puis rédiger la copie modèle (brut) et le plan commenté sur cet intitulé (guide) selon la méthode détaillée dans le guide actuel, en remplaçant les sections « méthode » par l'analyse, la problématique, le plan et la copie relatifs au libellé officiel.
