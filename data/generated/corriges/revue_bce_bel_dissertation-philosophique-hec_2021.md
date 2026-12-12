# Revue — BCE BEL — Dissertation philosophique (HEC) 2021

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/bce_bel_dissertation-philosophique-hec_2021/`. Le brut est une
copie rédigée complète (présentation, ligne `**Problématique**`, introduction, trois parties
séparées par `* * *`, conclusion, bilan, aucune numérotation apparente, aucun titre `##` dans le
corps de la copie) ; le guidé suit le gabarit dissertation de `docs/CORRIGES.md` (présentation,
analyse du sujet, problématique, plan détaillé en trois parties, références et exemples,
introduction et conclusion rédigées, pièges, rappels de cours, bilan), avec un
`> [!INDICATION]` avant chaque `#### Solution`. Taille : brut 12 447 o, guidé 24 325 o
(ratio ≈ 1,96, supérieur au minimum 1,2 exigé).

## Limite de la source — libellé du sujet 2021 non relisable (point majeur, signalé)

- Le fichier `data/sources/annales/bce_bel_dissertation-philosophique-hec_2021/sujet.txt`, lu en
  entier, ne contient que l'en-tête administratif : `Code sujet : 263` et la mention
  `IMPRIMERIE NATIONALE – 21 1213 – D'après documents fournis`. Le corps du sujet (titre, date,
  consignes, libellé) est en image dans `sujet.pdf`, que les outils de lecture texte de cette
  session ne peuvent pas ouvrir (binaire), et aucun OCR n'a été exécuté (session limitée à la
  lecture/écriture de fichiers ; shell non disponible).
- **Conséquence** : le libellé exact du sujet de la session 2021 n'a pas pu être relu. Le corrigé
  traite le libellé de travail **« Faut-il préférer l'utile à l'agréable ? »**, retenu à titre
  d'exemple de traitement complet et **non confirmé par la source lisible** : **à vérifier
  impérativement contre `sujet.pdf` (263.pdf, concours-bce.com) avant publication**, et à
  remplacer par le libellé exact si celui-ci diffère. Rien d'autre n'a été inventé à la place du
  libellé.
- Ce qui est vérifiable localement l'a été : code 263 = BCE / BEL / « Dissertation philosophique
  (HEC) », session 2021 (`src/bellecopie/corpus/banques_donnees/bce_archives_2021.py`, sujet
  `https://www.concours-bce.com/sites/default/files/2021-05/263.pdf`, rapport
  `https://www.concours-bce.com/sites/default/files/2021-10/263%20-%202021%20Disser.%20philosophique%20BEL%20HEC%20Paris.pdf`) ;
  le format de l'épreuve (sujet unique, 4 h le matin, aucun document,
  « qualités de plan et d'exposition, correction de la langue ») est attesté par les corrigés
  publiés de la même épreuve pour les sessions 2018 (jeudi 3 mai 2018, 8 h – 12 h,
  « Règles morales et conduites sociales »), 2019 (lundi 6 mai 2019, 8 h – 12 h,
  « Qu'est-ce qui n'existe pas ? ») et 2020 (avril 2020, 8 h – 12 h, « Peut-on se mentir à
  soi-même ? »). La date « épreuves écrites d'avril 2021, 8 h – 12 h » est déduite du calendrier
  des écrits BCE 2021 ; à confirmer sur le PDF.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Libellé du sujet 2021 | Non relisable dans l'extraction texte (en-tête seul) ; corps du sujet en image dans le PDF | majeure (à confirmer) | « Faut-il préférer l'utile à l'agréable ? » retenu comme libellé de travail, signalé comme non confirmé dans la présentation du brut et du guidé et ici ; vérification contre le PDF exigée avant publication ; rien d'autre inventé |
| Date et horaire de l'épreuve | Déduits (écrits d'avril 2021, 8 h – 12 h), non lus sur le sujet | mineure | Signalés comme déduits dans la présentation ; à confirmer sur le PDF |
| Références (auteur, titre, date) | Aucune inventée : Aristote, *Éthique à Nicomaque* (IVe s. av. J.-C., livres I et X) ; Kant, *Fondements de la métaphysique des mœurs* (1785) ; Sénèque, *Lettres à Lucilius* (vers 63-65 ap. J.-C.) ; Bentham, *Introduction aux principes de la morale et de la législation* (1789) ; Mill, *L'Utilitarisme* (1863) ; Épicure, *Lettre à Ménécée* (début du IIIe s. av. J.-C.) ; Smith, *Théorie des sentiments moraux* (1759) et *Richesse des nations* (1776) | — | Toutes conservées, dates usuelles de première édition/publication |
| Exemples datés | Covid-19 (OMS 11 mars 2020 ; confinements en France dès le 17 mars 2020 ; passe sanitaire au printemps 2021) ; Ford Pinto (1970, « Pinto Madness », *Mother Jones*, 1977 ; 11 $ par véhicule contre 200 000 $ par vie) ; Jardin d'Épicure à Athènes (307 av. J.-C.) | — | Tous datés et localisés, chacun exploité pour un argument |
| Citations entre guillemets | Aucune citation d'œuvre entre guillemets dans la copie (paraphrase partout) ; les seules citations entre guillemets du guidé sont des extraits de rapports BCE 2025 recopiés tels quels depuis `docs/BAREME-DISSERTATION.md` | — | conforme à la règle « citation exacte mot pour mot ou paraphrase » ; aucune citation de rapport BEL 2021 fabriquée |
| Bloc `[!JURY]` | Un seul, appuyé sur les rapports BCE 2025 lus dans `docs/BAREME-DISSERTATION.md` (citations exactes attribuées au rapport ESH 2025 et au rapport culture générale 2025) ; aucune citation de rapport BEL 2021 fabriquée | — | conforme : pas de fausse citation de jury |
| Forme du brut | En-tête exact (`# BCE BEL — Dissertation philosophique (HEC) 2021 · Corrigé`), avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, `## Présentation du sujet` et `## Bilan` présents, aucun autre `##` dans le brut, `* * *` entre introduction/parties/conclusion, ligne `**Problématique**`, pas de `### Q`, pas de bloc `[!INDICATION]` | — | conforme |
| Forme du guidé | En-tête `· Corrigé guidé`, sections du gabarit dissertation présentes (présentation, analyse du sujet, problématique, plan détaillé, références et exemples, introduction et conclusion rédigées, pièges, rappels de cours, bilan), `> [!INDICATION]` avant chaque `#### Solution` (6 solutions), sous-parties en puces gras, `### Partie` au nombre de 3, `[!PIEGE]` et `[!JURY]` présents | — | conforme |
| Taille guidé/brut | 24 325 o / 12 447 o = 1,96 | — | conforme (minimum 1,2) |
| LaTeX | Aucune formule, donc aucun bloc `$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; matrices non utilisées ; aucun caractère de contrôle | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/…/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Libellé exact du sujet 2021 : à lire sur `sujet.pdf` (page image) avant publication ; si le
   libellé diffère de « Faut-il préférer l'utile à l'agréable ? », la copie et le plan doivent être
   réajustés sur le libellé réel.
2. Date et horaire exacts de l'épreuve 2021 (écrits d'avril 2021, 8 h – 12 h déduits).
3. Aucun rapport de jury de cette épreuve BCE BEL 2021 n'étant disponible localement, le bloc
   `[!JURY]` du guidé ne s'appuie que sur les exigences générales publiées des rapports BCE
   2025 (via `docs/BAREME-DISSERTATION.md`), sans attribution à un rapport BEL 2021.

erreurs_majeures: 1 (libellé du sujet non relisible — libellé de travail retenu, à confirmer contre le PDF avant publication)
erreurs_mineures: 1 (date et horaire déduits, non lus sur le sujet)
questions_non_traitees_source: 0 (aucune question numérotée lisible dans la source ; le libellé est traité à titre de travail)
