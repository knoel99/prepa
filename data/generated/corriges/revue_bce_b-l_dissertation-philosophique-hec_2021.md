# Revue — BCE B/L — Dissertation philosophique (HEC) 2021

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/bce_b-l_dissertation-philosophique-hec_2021/`. Le brut est une
copie rédigée complète (ligne `**Problématique**` après la signature, présentation, introduction,
trois parties séparées par `* * *`, conclusion, bilan, aucune numérotation apparente, aucun titre
`##` dans le corps de la copie) ; le guidé suit le gabarit dissertation de `docs/CORRIGES.md`
(présentation, analyse du sujet, problématique, plan détaillé en trois parties, références et
exemples, introduction et conclusion rédigées, pièges, rappels de cours, bilan), avec un
`> [!INDICATION]` avant chaque `#### Solution` (6 solutions). Taille : brut 13 804 o, guidé
23 248 o (ratio 1,68, supérieur au minimum 1,2 exigé).

## Limite de la source — libellé du sujet 2021 non relisable (point majeur, signalé)

- Le fichier `data/sources/annales/bce_b-l_dissertation-philosophique-hec_2021/sujet.txt`, lu en
  entier, ne contient que l'en-tête administratif : `Code sujet : 260` et la mention
  `IMPRIMERIE NATIONALE – 21 1212 – D'après documents fournis`. Le corps du sujet (titre, date,
  consignes, libellé de la notion) est en image dans `sujet.pdf`, que les outils de lecture texte
  de cette session ne peuvent pas ouvrir (binaire), et aucun OCR n'a été exécuté (session limitée
  à la lecture/écriture de fichiers ; shell non disponible).
- **Conséquence** : le libellé exact du sujet de la session 2021 n'a pas pu être relu. Le corrigé
  traite la notion de travail **« La justice »**, retenue à titre d'exemple de traitement complet
  et **non confirmée par la source lisible** : **à vérifier impérativement contre `sujet.pdf`
  (260.pdf, concours-bce.com) avant publication**, et à remplacer par le libellé exact si celui-ci
  diffère. Rien d'autre n'a été inventé à la place du libellé.
- Ce qui est vérifiable localement l'a été : code 260 = BCE / B/L / « Dissertation philosophique
  (HEC) », session 2021, sujet `https://www.concours-bce.com/sites/default/files/2021-05/260.pdf`,
  aucun rapport de jury associé dans le registre
  (`src/bellecopie/corpus/banques_donnees/bce_archives_2021.py`) ; le format de l'épreuve (sujet
  unique, notion entre guillemets, 4 h le matin, aucun document, « qualités de plan et
  d'exposition, correction de la langue ») est attesté par les corrigés publiés de la même épreuve
  pour les sessions 2018 (jeudi 3 mai 2018, 8 h – 12 h, « La répétition. ») et 2019 (lundi 6 mai
  2019, 8 h – 12 h, « La reconnaissance. »). La date « avril 2021, 8 h – 12 h » est déduite du
  calendrier des écrits BCE 2021 ; à confirmer sur le PDF.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Libellé du sujet 2021 | Non relisable dans l'extraction texte (en-tête seul) ; corps du sujet en image dans le PDF | majeure (à confirmer) | « La justice » retenue comme notion de travail, signalée comme non confirmée dans la présentation du brut et du guidé et ici ; vérification contre le PDF exigée avant publication ; rien d'autre inventé |
| Date et horaire de l'épreuve | Déduits (avril 2021, 8 h – 12 h), non lus sur le sujet | mineure | Signalés comme déduits dans la présentation ; à confirmer sur le PDF |
| Références (auteur, titre, date) | Aucune inventée : Hobbes (*Léviathan*, 1651), Platon (*Criton*, vers 399 av. J.-C. ; *La République*, vers 380 av. J.-C.), Sophocle (*Antigone*, vers 441 av. J.-C.), Aristote (*Éthique à Nicomaque*, livre V, vers 350 av. J.-C.), Kelsen (*Théorie pure du droit*, 1934), Thoreau (*De la désobéissance civile*, 1849), Martin Luther King Jr. (*Lettre de la prison de Birmingham*, 16 avril 1963), Rawls (*Théorie de la justice*, 1971), Arendt (*Eichmann à Jérusalem*, 1963) | — | Toutes conservées, dates usuelles de première édition/publication |
| Exemples datés | Arrestation de Rosa Parks (1er décembre 1955, Montgomery), lois de Nuremberg (15 septembre 1935), nuit du 4 août 1789, DDHC (26 août 1789), Code civil (21 mars 1804), Civil Rights Act (2 juillet 1964), procès de Nuremberg (20 novembre 1945 – 1er octobre 1946), CEDH (4 novembre 1950), Statut de Rome (17 juillet 1998, CPI en vigueur 1er juillet 2002), procès Eichmann (Jérusalem, 1961) | — | Tous datés et localisés, chacun exploité pour un argument |
| Citations entre guillemets | Aucune citation d'œuvre entre guillemets dans la copie (paraphrase partout) ; seules les citations de rapports BCE 2025 dans le bloc `[!JURY]` du guidé, reproduites mot pour mot depuis `docs/BAREME-DISSERTATION.md` | — | conforme à la règle « citation exacte mot pour mot ou paraphrase » |
| Bloc `[!JURY]` | Un seul, appuyé sur les rapports BCE 2025 lus dans `docs/BAREME-DISSERTATION.md` (citations exactes attribuées au rapport ESH 2025 et au rapport culture générale 2025) ; aucune citation de rapport B/L 2021 fabriquée | — | conforme : pas de fausse citation de jury |
| Forme du brut | En-tête exact (`# BCE B/L — Dissertation philosophique (HEC) 2021 · Corrigé`), avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, ligne `**Problématique**` après la signature, `## Présentation du sujet` et `## Bilan` présents, aucun autre `##` dans le brut, `* * *` entre introduction/parties/conclusion, pas de `### Q`, pas de bloc `[!INDICATION]` | — | conforme |
| Forme du guidé | En-tête `· Corrigé guidé`, sections du gabarit dissertation présentes (présentation, analyse du sujet, problématique, plan détaillé, références et exemples, introduction et conclusion rédigées, pièges à éviter, rappels de cours, bilan), `> [!INDICATION]` avant chaque `#### Solution` (6 solutions), sous-parties en puces gras, `### Partie` au nombre de 3, `[!PIEGE]` et `[!JURY]` présents | — | conforme |
| Taille guidé/brut | 23 248 o / 13 804 o = 1,68 | — | conforme (minimum 1,2) |
| LaTeX | Aucune formule, donc aucun bloc `$$` ; pas de `\begin{align}`, `\newcommand`, tikz ; matrices non utilisées ; aucun caractère de contrôle | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/bce_b-l_dissertation-philosophique-hec_2021/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Libellé exact du sujet 2021 : à lire sur `sujet.pdf` (page image) avant publication ; si le
   libellé diffère de « La justice », la copie et le plan doivent être réajustés sur le libellé
   réel.
2. Date et horaire exacts de l'épreuve 2021 (avril 2021, 8 h – 12 h déduits).
3. Aucun rapport de jury de cette épreuve BCE B/L 2021 n'étant disponible localement, le bloc
   `[!JURY]` du guidé ne s'appuie que sur les exigences générales publiées des rapports BCE
   2025 (via `docs/BAREME-DISSERTATION.md`), sans attribution à un rapport B/L 2021.

erreurs_majeures: 1 (libellé du sujet non relisible — notion de travail retenue, à confirmer contre le PDF avant publication)
erreurs_mineures: 1 (date et horaire déduits, non lus sur le sujet)
questions_non_traitees_source: 0 (aucune question numérotée lisible dans la source ; le libellé est traité à titre de travail)
