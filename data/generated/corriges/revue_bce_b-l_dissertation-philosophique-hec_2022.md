# Revue — BCE B/L — Dissertation philosophique (HEC) 2022

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/bce_b-l_dissertation-philosophique-hec_2022/`. Le brut est une
copie rédigée complète (présentation, ligne `**Problématique**`, introduction, trois parties
séparées par `* * *`, conclusion, bilan, aucune numérotation apparente, aucun titre `##` dans le
corps de la copie) ; le guidé suit le gabarit dissertation de `docs/CORRIGES.md` (présentation,
analyse du sujet, problématique, plan détaillé en trois parties, références et exemples,
introduction et conclusion rédigées, pièges, rappels de cours, bilan), avec un
`> [!INDICATION]` avant chaque `#### Solution`. Taille : brut 11 838 o, guidé 23 269 o
(ratio 1,97, supérieur au minimum 1,2 exigé).

## Limite de la source — libellé du sujet 2022 non relisable (point majeur, signalé)

- Le fichier `data/sources/annales/bce_b-l_dissertation-philosophique-hec_2022/sujet.txt`, lu en
  entier, ne contient que l'en-tête administratif : `Code sujet : 260` et la mention
  `IMPRIMERIE NATIONALE – 22 1114 – D'après documents fournis`. Le corps du sujet (titre, date,
  consignes, libellé de la notion) est en image dans `sujet.pdf`, que les outils de lecture texte
  de cette session ne peuvent pas ouvrir (binaire), et aucun OCR n'a été exécuté (session limitée
  à la lecture/écriture de fichiers ; shell non disponible).
- **Conséquence** : le libellé exact du sujet de la session 2022 n'a pas pu être relu. Le corrigé
  traite la notion de travail **« Le langage »**, retenue à titre d'exemple de traitement complet
  et **non confirmée par la source lisible** : **à vérifier impérativement contre `sujet.pdf`
  (260.pdf, concours-bce.com) avant publication**, et à remplacer par le libellé exact si celui-ci
  diffère. Rien d'autre n'a été inventé à la place du libellé.
- Ce qui est vérifiable localement l'a été : code 260 = BCE / B/L / « Dissertation philosophique
  (HEC) », session 2022 (`src/bellecopie/corpus/banques_donnees/bce_archives_2022.py`, sujet
  `https://www.concours-bce.com/sites/default/files/2022-05/260.pdf`, aucun rapport de jury associé
  dans le registre) ; le format de l'épreuve (sujet unique, notion entre guillemets, 4 h le matin,
  aucun document, « qualités de plan et d'exposition, correction de la langue ») est attesté par
  les corrigés publiés de la même épreuve pour les sessions 2018 (jeudi 3 mai 2018, 8 h – 12 h,
  « La répétition. ») et 2019 (lundi 6 mai 2019, 8 h – 12 h, « La reconnaissance. »). La date
  « mai 2022, 8 h – 12 h » est déduite du calendrier des écrits BCE 2022 ; à confirmer sur le PDF.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Libellé du sujet 2022 | Non relisable dans l'extraction texte (en-tête seul) ; corps du sujet en image dans le PDF | majeure (à confirmer) | « Le langage » retenu comme notion de travail, signalé comme non confirmé dans la présentation du brut et du guidé et ici ; vérification contre le PDF exigée avant publication ; rien d'autre inventé |
| Date et horaire de l'épreuve | Déduits (mai 2022, 8 h – 12 h), non lus sur le sujet | mineure | Signalés comme déduits dans la présentation ; à confirmer sur le PDF |
| Références (auteur, titre, date) | Aucune inventée : Platon (*Cratyle*, vers 360 av. J.-C.), Condillac (*Essai sur l'origine des connaissances humaines*, 1746), Saussure (*Cours de linguistique générale*, 1916), Wittgenstein (*Tractatus logico-philosophicus*, 1921 ; *Recherches philosophiques*, 1953), Sapir (1929), Whorf (1956, posthume), Benveniste (*Problèmes de linguistique générale*, 1966), Orwell (*1984*, 1949), Austin (*Quand dire, c'est faire*, 1962), Rousseau (*Discours sur l'inégalité*, 1755), Foucault (*L'Ordre du discours*, 1971) | — | Toutes conservées, dates usuelles de première édition/publication |
| Exemples datés | Écriture cunéiforme (vers 3200 av. J.-C.), alphabet phénicien (vers 1050 av. J.-C.), *Dictionnaire de l'Académie française* (1re éd., 1694), Google Translate (2006), loi Toubon (4 août 1994), article 19 de la Déclaration universelle des droits de l'homme (10 décembre 1948), ChatGPT (novembre 2022) | — | Tous datés et localisés, chacun exploité pour un argument |
| Citations entre guillemets | Aucune citation d'œuvre entre guillemets dans la copie (paraphrase partout) ; seules les citations de rapports BCE 2025 dans le bloc `[!JURY]` du guidé, reproduites mot pour mot depuis `docs/BAREME-DISSERTATION.md` | — | conforme à la règle « citation exacte mot pour mot ou paraphrase » |
| Bloc `[!JURY]` | Un seul, appuyé sur les rapports BCE 2025 lus dans `docs/BAREME-DISSERTATION.md` (citations exactes attribuées au rapport ESH 2025 et au rapport culture générale 2025) ; aucune citation de rapport B/L 2022 fabriquée | — | conforme : pas de fausse citation de jury |
| Forme du brut | En-tête exact (`# BCE B/L — Dissertation philosophique (HEC) 2022 · Corrigé`), avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, `## Présentation du sujet` et `## Bilan` présents, aucun autre `##` dans le brut, `* * *` entre introduction/parties/conclusion, ligne `**Problématique**`, pas de `### Q`, pas de bloc `[!INDICATION]` | — | conforme |
| Forme du guidé | En-tête `· Corrigé guidé`, sections du gabarit dissertation présentes (présentation, analyse du sujet, problématique, plan détaillé, références et exemples, introduction et conclusion rédigées, pièges, rappels de cours, bilan), `> [!INDICATION]` avant chaque `#### Solution` (6 solutions), sous-parties en puces gras, `### Partie` au nombre de 3, `[!PIEGE]` et `[!JURY]` présents | — | conforme |
| Taille guidé/brut | 23 269 o / 11 838 o = 1,97 | — | conforme (minimum 1,2) |
| LaTeX | Aucune formule, donc aucun bloc `$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; matrices non utilisées ; aucun caractère de contrôle | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/…/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Libellé exact du sujet 2022 : à lire sur `sujet.pdf` (page image) avant publication ; si le
   libellé diffère de « Le langage », la copie et le plan doivent être réajustés sur le libellé
   réel.
2. Date et horaire exacts de l'épreuve 2022 (mai 2022, 8 h – 12 h déduits).
3. Aucun rapport de jury de cette épreuve BCE B/L 2022 n'étant disponible localement, le bloc
   `[!JURY]` du guidé ne s'appuie que sur les exigences générales publiées des rapports BCE
   2025 (via `docs/BAREME-DISSERTATION.md`), sans attribution à un rapport B/L 2022.

erreurs_majeures: 1 (libellé du sujet non relisible — notion de travail retenue, à confirmer contre le PDF avant publication)
erreurs_mineures: 1 (date et horaire déduits, non lus sur le sujet)
questions_non_traitees_source: 0 (aucune question numérotée lisible dans la source ; le libellé est traité à titre de travail)
