# Revue — mines-ponts_mp-pc-psi_francais_2022

Relecture du corrigé IA (brut + guidé) avant versement. Épreuve rédactionnelle (gabarit
dissertation) : pas de questions numérotées, pas de `meta.json` (consigne du lot).

## Résumé

Corrigé produit en trois fichiers (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
`data/generated/corriges/_lot/mines-ponts_mp-pc-psi_francais_2022/`. Le brut est une copie
rédigée complète (présentation, ligne `**Problématique**`, introduction, trois parties séparées
par `* * *`, conclusion, bilan ; aucune numérotation apparente et aucun titre `##` dans le corps
de la copie) ; le guidé suit le gabarit dissertation de `docs/CORRIGES.md` (présentation, analyse
du sujet, problématique, plan détaillé en trois parties, références et exemples, introduction et
conclusion rédigées, pièges à éviter, rappels de cours, bilan), avec un `> [!INDICATION]` avant
chaque `#### Solution`. Taille : brut 13 399 o, guidé 21 589 o (ratio 1,61, supérieur au minimum
1,2 exigé).

## Limite de la source — aucune figure illisible

- Le fichier `data/sources/annales/mines-ponts_mp-pc-psi_francais_2022/sujet.txt` a été lu **en
  entier** : c'est un fichier texte intégral (en-tête administratif, citation de Gérard Macé,
  question, note 1 sur les copies flammes). Il ne contient **aucune image, aucun schéma, aucune
  figure illisible** : la métaphore des « copies flammes » est entièrement définie par la note 1
  (pellicules au support de nitrate de cellulose, matière extrêmement inflammable, interdites
  depuis 1952, très fragiles, rapide décomposition chimique si mal conservées). Rien n'a été
  inventé : la méthode et les éléments de réponse sont déductibles du texte seul.
- Les consignes lues sur le sujet : épreuve de 3 heures, commune MP/PC/PSI, une seule page
  d'énoncé, « FRANÇAIS » en tête de copie, texte écrit toutes les deux lignes, aucun document ni
  appareil autorisé. Aucune contrainte de nombre de mots : la dissertation n'a pas de ligne
  `*(N mots)*`.

## Tableau de relecture

| Aspect | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Lecture du sujet | Texte intégral lisible, une page, note 1 comprise ; aucune image | — | sujet traité tel quel, rien d'inventé |
| En-tête et signature | `# Mines-Ponts MP-PC-PSI — Français 2022 · Corrigé` (guidé : `· Corrigé guidé`), avertissement en italique, `**Rédaction** · mistral-large-4 high · vitesse non renseignée` | — | conforme à la consigne du lot et au gabarit |
| Sections obligatoires | `## Présentation du sujet` et `## Bilan` présents dans le brut et dans le guidé | — | conforme |
| Gabarit rédactionnel (brut) | Pas de `### Q` ; copie sans titre `##` ni numérotation apparente dans le corps ; séparateurs `* * *` entre introduction, parties et conclusion ; ligne `**Problématique**` avant la copie ; zéro bloc `[!INDICATION]` dans le brut | — | conforme |
| Gabarit rédactionnel (guidé) | Sections du gabarit dissertation présentes : présentation, analyse du sujet, problématique, plan détaillé (3 `### Partie`), références et exemples, introduction et conclusion rédigées, pièges à éviter, rappels de cours, bilan ; `> [!INDICATION]` avant chaque `#### Solution` (6 solutions) ; sous-parties en puces en gras ; `[!PIEGE]` (3) et `[!JURY]` (1) présents | — | conforme |
| Citations entre guillemets | Macé : reproduite mot pour mot depuis le sujet. Rousseau : trois citations textuellement exactes (livre I : « Tout est bien sortant des mains de l'Auteur des choses, tout dégénère entre les mains de l'homme » ; livre II : « L'enfance a des façons de voir, de penser, de sentir qui lui sont propres ; rien n'est moins sensé que d'y vouloir substituer les nôtres » et « La nature veut que les enfants soient enfants avant que d'être hommes »). Andersen et Soyinka : aucune citation entre guillemets, paraphrase seule | — | conforme à la règle « citation exacte mot pour mot, ou paraphrase sans guillemets » |
| Références (auteur, titre, date) | Macé, *L'Art sans paroles*, Le Promeneur, 1999, p. 33 (donné par le sujet) ; Rousseau, *Émile ou de l'éducation*, 1762, livres I-II ; Andersen, *Contes*, publiés de 1835 à 1872, titres de contes usuels ; Soyinka, *Aké, les années d'enfance*, mémoires publiés en 1981 | — | aucune référence inventée ; pas de date d'édition française pour *Aké* (non citée) |
| Bloc `[!JURY]` | Un seul, appuyé sur les exigences générales de rédaction des dissertations (`docs/BAREME-DISSERTATION.md`, grille BCE 2025), formulé sans guillemets et sans attribution à un rapport Mines-Ponts 2022, qui n'a pas été consulté | — | conforme : pas de fausse citation de jury |
| Taille guidé/brut | 21 589 o / 13 399 o = 1,61 | — | conforme (minimum 1,2) |
| LaTeX | Aucune formule dans les deux fichiers (aucun bloc `$$`) ; pas de `\begin{align}`, `\newcommand`, tikz ; aucune matrice ; aucun caractère de contrôle ; pas d'emoji | — | conforme |
| Contrat de fichiers | Exactement trois fichiers dans `_lot/mines-ponts_mp-pc-psi_francais_2022/`, noms conformes, pas de `meta.json` | — | conforme à la consigne du lot |

## Incertitudes restantes

1. Le programme indique « Contes d'Andersen » **sans liste de titres** : le corrigé s'appuie sur
   les contes les plus connus du recueil (*Les Habits neufs de l'empereur*, *La Princesse au
   petit pois*, *La Petite Sirène*, *Le Vilain Petit Canard*, *Le Soldat de plomb*, *La Bergère et
   le Ramoneur*) ; la note du guidé le signale explicitement. Si le programme officiel de la
   session 2022 liste des contes précis, les remplacer dans les exemples sans changer le
   raisonnement.
2. Pour *Aké*, seule la date de publication des mémoires (1981) est donnée ; l'édition française
   (traduction, éditeur) n'est pas citée, faute de source sûre dans la session.
3. Aucun rapport de jury de l'épreuve de français Mines-Ponts 2022 n'étant disponible
   localement, le bloc `[!JURY]` du guidé ne s'appuie que sur des exigences générales de rédaction
   publiées, sans citation d'un rapport de cette épreuve.
4. Le plan et la problématique proposés sont **un plan possible** : la présentation du guidé le
   rappelle, conformément au gabarit dissertation.
