# Revue — bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2024

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2024/`.
Le brut est une copie rédigée complète (introduction, trois parties, conclusion, ligne
`**Problématique**`, séparateurs `* * *`, aucune numérotation apparente) ; le guidé suit le
gabarit dissertation de `docs/CORRIGES.md` (présentation, analyse du sujet, problématique, plan
détaillé en trois parties, références et exemples, introduction et conclusion rédigées, pièges,
rappels de cours, bilan), avec un `> [!INDICATION]` avant chaque `#### Solution`. Taille :
brut 8 612 o, guidé 18 231 o (ratio 2,1, supérieur au minimum 1,2 exigé).

## Limite de la source — libellés du sujet 2024 non relisibles (point majeur, signalé)

- Le fichier `data/sources/annales/bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2024/sujet.txt`
  lu en entier ne contient que l'en-tête administratif : `Code sujet : 261` et la mention
  `IMPRIMERIE NATIONALE – 24 1168 – D'après documents fournis`. Le corps du sujet (titre,
  date, consignes, libellés des deux sujets) est en image dans `sujet.pdf`, que les outils de
  lecture texte de cette session ne peuvent pas ouvrir (binaire), et aucun OCR n'a été exécuté
  (session limitée à la lecture/écriture de fichiers).
- **Conséquence** : les libellés exacts des deux sujets de la session 2024 n'ont pas pu être
  relus. Le corrigé traite le **sujet n° 2 (dissertation philosophique)** sous la notion
  **« La mémoire »**, retenue comme libellé le plus probable : **à vérifier impérativement
  contre `sujet.pdf` (261.pdf, concours-bce.com) avant publication**. Le sujet n° 1
  (dissertation littéraire, citation à discuter) n'est pas développé, faute de libellé lisible.
- Ce qui est vérifiable l'a été : code 261 = BCE / BEL / « Dissertation littéraire ou
  philosophique (ESSEC-HEC) », session 2024 (`src/bellecopie/corpus/banques_donnees/bce_archives_2024.py`,
  sujet `2024-04/261.pdf`) ; le format de l'épreuve (deux sujets au choix, 4 h, aucun document,
  programmes ENS ULM A/L – ENS Lyon, « qualités de plan et d'exposition, correction de la
  langue ») est attesté par le sujet 2026 de la même épreuve
  (`bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2026/sujet.txt`, lu en entier).
  La date/horaire « lundi 22 avril 2024, 14 h – 18 h » est déduite du calendrier de la session
  2024 et du format 2026 ; à confirmer sur le PDF.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Libellé du sujet n° 2 | Non relisable dans l'extraction texte (en-tête seul) ; « La mémoire » retenu par défaut | majeure (à confirmer) | Signalé ici, dans la présentation du brut et du guidé ; vérification contre le PDF exigée avant publication |
| Sujet n° 1 (littéraire) | Citation en image, non lisible ; aucune copie proposée | majeure (hors périmètre) | Non inventé ; le corrigé traite le seul sujet traitable, la présentation l'annonce |
| Date et horaire de l'épreuve | Déduits (22 avril 2024, 14 h – 18 h), non lus sur le sujet | mineure | Signalé comme déduit ; à confirmer sur le PDF |
| Références (auteur, titre, date) | Aucune inventée : Platon (*Ménon*, IVe s. av. J.-C.), Locke (*Essai*, 1690), Bergson (1896), Proust (1913-1927), Freud (1917), Halbwachs (1925, 1950), Nietzsche (1887), Nora (1984-1992), Arendt (1963), Ricoeur (2000), loi n° 2001-434 du 21 mai 2001, Nuremberg 1945-1946, Eichmann 1961 | — | Toutes conservées, dates usuelles de première édition/publication |
| Citations entre guillemets | Aucune citation d'œuvre ou d'énoncé entre guillemets dans les copies (paraphrase partout) | — | conforme à la règle « citation exacte mot pour mot ou paraphrase » |
| Bloc `[!JURY]` | Un seul, appuyé sur les rapports BCE 2025 lus dans `docs/BAREME-DISSERTATION.md` (dont la citation exacte sur la numérotation apparente, attribuée au rapport 2025 de culture générale) ; aucune citation de rapport BEL fabriquée | — | conforme : pas de fausse citation de jury |
| Forme du brut | En-tête exact, avertissement, signature, `## Présentation du sujet` et `## Bilan` présents, aucun autre `##` dans le corps, `* * *` entre introduction/parties/conclusion, ligne `**Problématique**`, pas de `### Q` | — | conforme |
| Forme du guidé | Sections du gabarit dissertation présentes, `> [!INDICATION]` avant chaque `#### Solution` (6 solutions), sous-parties en puces gras, tableau de références, rappels de cours, bilan | — | conforme |
| LaTeX | Aucune formule, donc aucun bloc `$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; matrices non utilisées ; aucun caractère de contrôle | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/…/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Libellé exact du sujet n° 2 (et existence/intitulé du sujet n° 1) : à lire sur `sujet.pdf`
   (page image) avant publication ; si le libellé diffère de « La mémoire », la copie et le
   plan doivent être réajustés.
2. Date et horaire exacts de l'épreuve 2024.
3. Aucun rapport de jury de cette épreuve 2024 n'étant disponible localement, le bloc
   `[!JURY]` du guidé ne s'appuie que sur les exigences générales publiées des rapports BCE
   2025 (via `docs/BAREME-DISSERTATION.md`), sans attribution à un rapport BEL.
