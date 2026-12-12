# Revue — bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2023

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2023/`.
Le brut est une copie rédigée complète (présentation, ligne `**Problématique**`, introduction,
trois parties séparées par `* * *`, conclusion, bilan, aucune numérotation apparente, aucun
titre `##` dans le corps de la copie) ; le guidé suit le gabarit dissertation de
`docs/CORRIGES.md` (présentation, analyse du sujet, problématique, plan détaillé en trois
parties, références et exemples, introduction et conclusion rédigées, pièges, rappels de cours,
bilan), avec un `> [!INDICATION]` avant chaque `#### Solution`. Taille : brut 10 365 o, guidé
19 817 o (ratio 1,91, supérieur au minimum 1,2 exigé).

## Limite de la source — libellés du sujet 2023 non relisibles (point majeur, signalé)

- Le fichier `data/sources/annales/bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2023/sujet.txt`
  lu en entier ne contient que l'en-tête administratif : `Code sujet : 261` et la mention
  `IMPRIMERIE NATIONALE – 23 1090 – D'après documents fournis`. Le corps du sujet (titre,
  date, consignes, libellés des deux sujets) est en image dans `sujet.pdf`, que les outils de
  lecture texte de cette session ne peuvent pas ouvrir (binaire), et aucun OCR n'a été exécuté
  (session limitée à la lecture/écriture de fichiers ; shell et recherche web non disponibles).
- **Conséquence** : les libellés exacts des deux sujets de la session 2023 n'ont pas pu être
  relus. Le corrigé traite le **sujet n° 2 (dissertation philosophique)** sur la **notion de
  travail « Le temps »**, retenue à titre d'exemple de traitement complet et **non confirmée
  par la source lisible** : **à vérifier impérativement contre `sujet.pdf` (261.pdf,
  concours-bce.com) avant publication**, et à remplacer par le libellé exact si celui-ci
  diffère. Le sujet n° 1 (dissertation littéraire, citation à discuter) n'est pas développé,
  faute de libellé lisible ; rien n'a été inventé à sa place.
- Ce qui est vérifiable localement l'a été : code 261 = BCE / BEL / « Dissertation littéraire
  ou philosophique (ESSEC-HEC) », session 2023 (`src/bellecopie/corpus/banques_donnees/bce_archives_2023.py`,
  sujet `https://www.concours-bce.com/sites/default/files/2023-05/261.pdf`) ; le format de
  l'épreuve (deux sujets au choix, 4 h, aucun document, programmes ENS ULM A/L – ENS Lyon,
  « qualités de plan et d'exposition, correction de la langue ») est attesté par le sujet de
  la même épreuve (code 261) dont l'extraction texte est complète pour la session 2026
  (`bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2026/sujet.txt`, lu en entier).
  La date/horaire « lundi 24 avril 2023, 14 h – 18 h » est déduite du calendrier des écrits
  BCE 2023 et du format 2026 (lundi, 14 h – 18 h) ; à confirmer sur le PDF.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Libellés des deux sujets 2023 | Non relisables dans l'extraction texte (en-tête seul) ; corps du sujet en image dans le PDF | majeure (à confirmer) | « Le temps » retenu comme notion de travail pour le sujet n° 2, signalé comme non confirmé dans la présentation du brut et du guidé et ici ; vérification contre le PDF exigée avant publication ; sujet n° 1 non traité, non inventé |
| Date et horaire de l'épreuve | Déduits (lundi 24 avril 2023, 14 h – 18 h), non lus sur le sujet | mineure | Signalé comme déduit dans la présentation ; à confirmer sur le PDF |
| Références (auteur, titre, date) | Aucune inventée : Héraclite (Ve s. av. J.-C.), Augustin (*Confessions*, 397-400), Pascal (*Pensées*, posth. 1670), Bergson (1889, 1896), Heidegger (1927), Proust (1913, 1913-1927, 1927), Nietzsche (1882), Spinoza (1677), Arendt (1958), Baudelaire (1857) | — | Toutes conservées, dates usuelles de première édition/publication |
| Citations entre guillemets | Aucune citation d'œuvre entre guillemets dans la copie (paraphrase partout) | — | conforme à la règle « citation exacte mot pour mot ou paraphrase » |
| Bloc `[!JURY]` | Un seul, appuyé sur les rapports BCE 2025 lus dans `docs/BAREME-DISSERTATION.md` (citations exactes attribuées au rapport ESH 2025 et au rapport culture générale 2025) ; aucune citation de rapport BEL fabriquée | — | conforme : pas de fausse citation de jury |
| Forme du brut | En-tête exact (`# BCE BEL — Dissertation littéraire ou philosophique (ESSEC-HEC) 2023 · Corrigé`), avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, `## Présentation du sujet` et `## Bilan` présents, aucun autre `##` dans le brut, `* * *` entre introduction/parties/conclusion, ligne `**Problématique**`, pas de `### Q`, pas de bloc `[!INDICATION]` | — | conforme |
| Forme du guidé | En-tête `· Corrigé guidé`, sections du gabarit dissertation présentes (présentation, analyse du sujet, problématique, plan détaillé, références et exemples, introduction et conclusion rédigées, pièges, rappels de cours, bilan), `> [!INDICATION]` avant chaque `#### Solution` (6 solutions), sous-parties en puces gras, `### Partie` au nombre de 3, `[!PIEGE]` et `[!JURY]` présents | — | conforme |
| Taille guidé/brut | 19 817 o / 10 365 o = 1,91 | — | conforme (minimum 1,2) |
| LaTeX | Aucune formule, donc aucun bloc `$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; matrices non utilisées ; aucun caractère de contrôle | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/…/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Libellé exact du sujet n° 2 (et existence/intitulé du sujet n° 1) : à lire sur `sujet.pdf`
   (page image) avant publication ; si le libellé diffère de « Le temps », la copie et le plan
   doivent être réajustés sur le libellé réel.
2. Date et horaire exacts de l'épreuve 2023 (24 avril 2023, 14 h – 18 h déduits).
3. Aucun rapport de jury de cette épreuve BCE BEL 2023 n'étant disponible localement, le bloc
   `[!JURY]` du guidé ne s'appuie que sur les exigences générales publiées des rapports BCE
   2025 (via `docs/BAREME-DISSERTATION.md`), sans attribution à un rapport BEL 2023.
