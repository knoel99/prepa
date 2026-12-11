# Revue — cpe_troisieme-concours_sujet-de-la-premiere-epreuve-ecrite-du-concours-externe-et-du-troisieme-concours-de-cpe-de-2023-476495_2023

*Revue de relecture interne, rédigée par IA.*

## Objet et périmètre

Relecture des deux corrigés produits pour l'épreuve de composition (dissertation) du concours externe et du troisième concours de CPE, session 2023 (sujet « l'éducation au développement durable, appréhension de la complexité du monde et aptitude à l'engagement »), gabarit rédactionnel de `docs/CORRIGES.md` (pas de questions numérotées ; aucun `meta.json` produit, conformément à la consigne du lot). Fichiers relus : `corrige-brut_<slug>.md` (21 219 octets) et `corrige-guide_<slug>.md` (30 426 octets) — rapport guide/brut = 1,43, supérieur au seuil de 1,2.

Source lue en entier avant rédaction : `data/sources/annales/cpe_troisieme-concours_sujet-de-la-premiere-epreuve-ecrite-du-concours-externe-et-du-troisieme-concours-de-cpe-de-2023-476495_2023/sujet.txt` (une centaine de lignes) — un sujet de dissertation unique, sans dossier documentaire, sans figure, sans consigne de longueur en mots, durée 4 h, ouvrages, dictionnaires et matériel électronique interdits. Doctrine lue : `docs/CORRIGES.md` (section « Épreuves rédactionnelles » appliquée strictement) ; formes de référence : `data/generated/corriges/_ref/exemple_brut.md` et `exemple_guide.md`, et le lot jumeau de la même épreuve session 2025 (`_lot/cpe_troisieme-concours_sujet-de-la-premi-re-preuve-crite-…-2025-474784_2025/`).

## Vérifications de forme (résultats)

- En-tête exact requis repris à l'identique dans les deux fichiers : `# CPE Troisième concours — Sujet de la première épreuve écrite du concours externe et du troisième concours de CPE de 2023-476495 2023 · Corrigé` (guide : `· Corrigé guidé`), suivi de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Brut : le corps de la copie ne comporte aucun titre `##`/`###` ni numérotation apparente (« I. », « 1) ») ; l'introduction, les trois parties et la conclusion sont séparées par des lignes `* * *` (ligne vide avant et après) ; la ligne `**Problématique** : …` figure en fin de copie ; aucun bloc d'encadré pédagogique (`[!INDICATION]` etc.) dans le brut.
- Guide : gabarit dissertation respecté (Présentation du sujet, Analyse du sujet, Problématique, Plan détaillé, trois `### Partie I/II/III`, Références et exemples en tableau, Introduction et conclusion rédigées, Pièges à éviter, Bilan) ; chaque `#### Solution` est précédée d'au moins un `> [!INDICATION]` ; rappels de cours présents dans la Présentation du guide ; un bloc `[!JURY]` présent, formulé sans citation attribuée à un rapport (voir limites).
- Taille : guide ≥ 1,2 × brut (contrôle effectué sur les octets des deux fichiers, voir la ligne de contrôle ci-dessous).
- LaTeX/markdown : aucune formule mathématique dans cette dissertation, donc aucun bloc `$$`, aucun `\begin{align}`, `\newcommand`, tikz, aucune matrice ; aucun caractère de contrôle ; UTF-8, français avec accents, sans emoji.

Ligne de contrôle (à regénérer après toute retouche) :

```bash
b=$(wc -c < corrige-brut_*.md); g=$(wc -c < corrige-guide_*.md); echo "$g / $b = $(python3 -c "print(round($g/$b,2))")"
```

## Vérifications de fond (résultats)

- Toutes les références citées ont été vérifiées une à une (auteur, titre, date) : rapport Brundtland, Notre avenir à tous (1987) ; sommet de Rio (1992) et Action 21 (chapitre éducation) ; Décennie des Nations unies pour l'EDD (2005-2014) ; Agenda 2030 et ODD 4 (2015) ; accord de Paris (2015, éducation et sensibilisation) ; Charte de l'environnement de 2004 (valeur constitutionnelle, décision n° 2005-519 DC) ; loi n° 2010-788 du 12 juillet 2010 (Grenelle II), art. 55 ; loi n° 2013-595 du 8 juillet 2013 ; circulaire n° 2015-198 du 30 décembre 2015 (parcours de l'EDD) ; circulaire n° 2019-121 du 27 août 2019 (« Mobiliser l'École pour l'écologie et l'environnement ») ; éco-délégués à la rentrée 2019 ; socle commun (décret du 31 mars 2015), domaine 3 ; arrêté du 1er juillet 2013 (référentiel de compétences) ; Carson (1962), Meadows et al. (1972), lois Ferry (1881-1882), Freinet (années 1920-1930), Jonas (1979), Kant (1803), Arendt (1958), Durkheim (1922), Dewey (1916), Freire (1968), Morin (1999 ×2), Perrenoud (1999), Meirieu (2007), rapport Delors (1996), Hart (1992), Festinger (1957), Deci et Ryan (1985), Bandura (années 1970), Goleman (2009), Hickman et al., The Lancet Planetary Health (2021).
- Aucune citation entre guillemets d'un texte autre que le sujet lui-même et les intitulés officiels repris de l'énoncé (« exposé structuré et problématisé », titre de la circulaire de 2019). Tous les propos des auteurs sont paraphrasés, sans guillemets.
- Numéros d'articles non certains non cités : aucun numéro d'article réglementaire au-delà de ceux sûrs (Grenelle II art. 55, socle par décret du 31 mars 2015, arrêté du 1er juillet 2013) ; l'article du Code de l'éducation consacré à l'EDD n'est pas cité avec son numéro, faute de certitude.

## Erreurs trouvées et corrections apportées

| Élément | Nature | Gravité | Correction |
|---|---|---|---|
| Auteurs pressentis dont le titre exact n'était pas certain (par exemple des manuels d'EDD ou des ouvrages de Meirieu autres que Le Choix d'éduquer) | Référence non vérifiable | Majeure (évitée) | Non cités ; remplacés par des auteurs dont titre et date sont sûrs |
| Envisagée une citation littérale de l'article 6 de la Charte de l'environnement | Risque d'inexactitude de citation | Mineure | Remplacée par une mention générale du texte et de sa valeur constitutionnelle, sans citation |
| Coquille « Cache-misère » (majuscule fautive) dans le brut | Orthographe | Mineure | Corrigée en « cache-misère » après relecture |
| Numérotation apparente dans le corps de la copie | Forme (gabarit dissertation) | Mineure | Aucune ; plan annoncé en introduction, transitions en fin de partie, séparateurs `* * *` |

Aucune erreur majeure restante ; aucune erreur mineure restante à l'issue de la relecture.

## Limites signalées

- Le sujet source est un texte seul : il ne contient **aucune figure ni aucun document annexe**, donc rien n'a été inventé pour combler un schéma illisible ; aucune figure n'est citée dans les corrigés.
- Aucun rapport de jury du concours CPE 2023 n'a été consulté : le bloc `[!JURY]` du guide se fonde sur des exigences générales de rédaction formulées sans guillemets ni attribution à un rapport ; aucune phrase de rapport n'est citée.
- Ce corrigé est une proposition de copie rédigée par IA, non un corrigé officiel ; le plan proposé est un plan possible parmi d'autres (le sujet ne comporte pas de « corrigé type »).
- Gabarit rédactionnel : pas de questions numérotées (`questions: 0` au sens de la doctrine) ; aucun `meta.json` produit selon la consigne du lot.
- L'extraction texte du sujet comporte des codes de concours (CHE / CHV) sans incidence sur le contenu : les deux concours (externe et troisième concours) partagent le même sujet et la même épreuve, d'où une seule épreuve et un seul corrigé.
