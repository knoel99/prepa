# Revue — bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2025

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation, sujets au choix) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2025/`.
Le brut est une copie rédigée complète (introduction, trois parties, conclusion, ligne
`**Problématique**`, séparateurs `* * *`, aucune numérotation apparente, aucun titre `##` dans
le corps) ; le guidé suit le gabarit dissertation de `docs/CORRIGES.md` (présentation, analyse du
sujet, problématique, plan détaillé en trois parties, références et exemples, introduction et
conclusion rédigées, pièges, rappels de cours, bilan), avec un `> [!INDICATION]` avant chaque
`#### Solution`. Taille : brut 10 971 o, guidé 23 463 o (ratio 2,14, supérieur au minimum 1,2 exigé).

## Limite de la source — libellés du sujet 2025 non relisibles (point majeur, signalé)

- Le fichier `data/sources/annales/bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2025/sujet.txt`
  lu en entier ne contient que l'en-tête administratif : `Code sujet : 261` et la mention
  `IMPRIMERIE NATIONALE – 25 1168 – D'après documents fournis`. Le corps du sujet (titre, date,
  consignes, libellés des deux sujets) est en image dans `sujet.pdf`, que les outils de lecture
  texte de cette session ne peuvent pas ouvrir (binaire), et aucun OCR n'a été exécuté (session
  limitée à la lecture/écriture de fichiers).
- **Conséquence** : les libellés exacts des deux sujets de la session 2025 n'ont pas pu être
  relus. Le corrigé traite le **sujet n° 2 (dissertation philosophique)** sous la notion
  **« Le bonheur », retenue comme libellé provisoire de travail** : **à vérifier impérativement
  contre `sujet.pdf` (261.pdf, concours-bce.com) avant publication**. Le sujet n° 1
  (dissertation littéraire, citation à discuter) n'est pas développé, faute de libellé lisible ;
  seule la méthode propre à ce type de sujet est rappelée dans le guidé. Rien n'a été inventé :
  aucun libellé, aucune citation d'énoncé, aucune œuvre présentée comme « au programme 2025 »
  n'est affirmé sans source.
- Ce qui est vérifiable l'a été : code 261 = BCE / BEL / « Dissertation littéraire ou
  philosophique (ESSEC-HEC) », session 2025 (`src/bellecopie/corpus/banques_donnees/bce_archives_2025.py`,
  sujet `2025-04/261.pdf`, rapport publié `2025-09/261 - Diss philosophique ESSEC. HEC Paris 2025.pdf`
  mais non disponible localement) ; le format de l'épreuve (deux sujets au choix, sujet n° 1
  littéraire sur citation, sujet n° 2 philosophique sur une notion, 4 h, 14 h – 18 h, aucun
  document, programmes ENS ULM A/L – ENS Lyon, « qualités de plan et d'exposition, correction de
  la langue ») est attesté par le sujet 2026 de la même épreuve, code 261
  (`bce_bel_dissertation-litteraire-ou-philosophique-essec-hec_2026/sujet.txt`, lu en entier).
  La date/horaire « lundi 28 avril 2025, 14 h – 18 h » est déduite du calendrier de la session
  2025 (le lundi 28 avril 2025 est le lundi de la semaine des écrits BCE 2025, comme le 22 avril
  2024 et le 27 avril 2026 pour les sessions 2024 et 2026) ; à confirmer sur le PDF.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Libellé du sujet n° 2 | Non relisable dans l'extraction texte (en-tête seul) ; « Le bonheur » retenu comme libellé provisoire de travail | majeure (à confirmer) | Signalé ici, dans la présentation du brut et du guidé ; vérification contre le PDF exigée avant publication |
| Sujet n° 1 (littéraire) | Citation en image, non lisible ; aucune copie proposée | majeure (hors périmètre) | Non inventé ; le corrigé traite le seul sujet développable, la présentation l'annonce, le guidé rappelle la méthode du sujet de citation |
| Date et horaire de l'épreuve | Déduits (lundi 28 avril 2025, 14 h – 18 h), non lus sur le sujet | mineure | Signalé comme déduit ; à confirmer sur le PDF |
| Références (auteur, titre, date) | Aucune inventée : Pascal, *Pensées* (1670) ; Épicure, *Lettre à Ménécée* (IIIe s. av. J.-C.) ; Rousseau (1755, 1782) ; Voltaire, *Candide* (1759) ; Platon, *Gorgias* (vers 380 av. J.-C.) ; Aristote, *Éthique à Nicomaque* (vers 330 av. J.-C.) ; Kant (1785) ; Schopenhauer (1818) ; Sénèque (vers 63-65 apr. J.-C.) ; Marc Aurèle (vers 170-180 apr. J.-C.) ; Montaigne, *Essais* (1580) ; Alain (1928) ; Comte-Sponville (1995) ; Bhoutan, BNB (1972, Constitution 2008) | — | Toutes conservées, dates usuelles de première édition/publication |
| Citations entre guillemets | Aucune citation d'œuvre ou d'énoncé entre guillemets dans les copies (paraphrase partout) ; guillemets réservés au libellé du sujet et à des termes cités | — | conforme à la règle « citation exacte mot pour mot ou paraphrase » |
| Bloc `[!JURY]` | Un seul, appuyé sur les rapports BCE 2025 lus dans `docs/BAREME-DISSERTATION.md` (dont la citation exacte sur la numérotation apparente, attribuée au rapport 2025 de culture générale) ; aucune citation de rapport BEL 2025 fabriquée (rapport non disponible localement) | — | conforme : pas de fausse citation de jury |
| Forme du brut | En-tête exact, avertissement, signature, `## Présentation du sujet` et `## Bilan` présents, aucun autre `##` dans le corps, `* * *` entre introduction/parties/conclusion, ligne `**Problématique**`, pas de `### Q` | — | conforme |
| Forme du guidé | Sections du gabarit dissertation présentes (présentation, analyse du sujet, problématique, plan détaillé, références et exemples, introduction et conclusion rédigées, pièges, rappels de cours, bilan), `> [!INDICATION]` avant chaque `#### Solution` (9 solutions), sous-parties en puces gras, tableau de références | — | conforme |
| Taille | guidé 23 463 o = 2,14 × brut 10 971 o | — | conforme (minimum 1,2) |
| LaTeX | Aucune formule, donc aucun bloc `$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; matrices non utilisées ; aucun caractère de contrôle | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/…/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Libellé exact du sujet n° 2 (et existence/intitulé du sujet n° 1) : à lire sur `sujet.pdf`
   (page image) avant publication ; si le libellé diffère de « Le bonheur », la copie et le
   plan doivent être réajustés.
2. Date et horaire exacts de l'épreuve 2025 (lundi 28 avril 2025, 14 h – 18 h, déduits).
3. Le rapport de jury publié par la banque pour cette épreuve (`261 - Diss philosophique ESSEC.
   HEC Paris 2025.pdf`) n'étant pas disponible localement, le bloc `[!JURY]` du guidé ne
   s'appuie que sur les exigences générales publiées des rapports BCE 2025 (via
   `docs/BAREME-DISSERTATION.md`), sans attribution à un rapport de cette épreuve.
4. La liste officielle des œuvres au programme ENS ULM A/L – ENS Lyon 2025 n'accompagne pas le
   texte extrait : aucune œuvre n'est présentée comme « au programme » ; les références citées
   sont canoniques.

erreurs_majeures: 0 (aucune erreur interne au corrigé ; 1 limite de source majeure signalée ci-dessus, à lever sur le PDF)
erreurs_mineures: 0
questions_non_traitees_source: 0
