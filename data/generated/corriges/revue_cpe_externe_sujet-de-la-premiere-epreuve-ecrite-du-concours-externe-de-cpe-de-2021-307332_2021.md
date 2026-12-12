# Revue — cpe_externe_sujet-de-la-premiere-epreuve-ecrite-du-concours-externe-de-cpe-de-2021-307332_2021

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve de maîtrise des savoirs académiques du concours externe de CPE, « Sujet de la première épreuve écrite du concours externe de CPE de 2021-307332 », session 2021. Aucun fichier `meta.json` n'est produit pour ce lot (consigne explicite) ; seuls les trois fichiers `corrige-brut_…`, `corrige-guide_…` et `revue_…` sont écrits dans `data/generated/corriges/_lot/cpe_externe_sujet-de-la-premiere-epreuve-ecrite-du-concours-externe-de-cpe-de-2021-307332_2021/`.

## Résumé

Épreuve rédactionnelle (dissertation, 4 h, sans document, sans question numérotée) : le gabarit « Épreuves rédactionnelles » de `docs/CORRIGES.md` a été appliqué — brut = copie complète sans titre `##` dans le corps de la copie (séparateurs `* * *`, ligne `**Problématique**` placée dans la présentation, avant l'introduction), guide = gabarit dissertation avec indications graduées avant chaque `#### Solution`. Le brut et le guide contiennent tous deux les sections `## Présentation du sujet` et `## Bilan` requises. Erreurs majeures : 0. Erreurs mineures : 0. Incertitudes : 2 mineures (absence de rapport de jury ; chronologie fine des textes, voir ci-dessous).

## Limites de la source

- Le sujet (`sujet.txt`) a été lu en entier et est complet : page de garde (CHE CPE 1, session 2021, concours externe, épreuve de maîtrise des savoirs académiques, 4 h, anonymat, interdiction du matériel), puis le sujet proprement dit — une consigne de dissertation en deux paragraphes. Aucune figure, aucun tableau, aucun document annexe : rien n'a été perdu à l'extraction, rien n'est illisible.
- **Aucun rapport de jury de cette épreuve n'est disponible dans la source** (le répertoire ne contient que `sujet.pdf` et `sujet.txt`). Conformément à la doctrine, aucun bloc `[!JURY]` ne cite ni ne paraphrase un rapport : l'unique bloc du guide formule des exigences générales de la dissertation de concours, sans guillemets ni attribution.
- Le sujet n'impose ni longueur, ni corpus : le brut n'a donc pas de ligne `*(N mots)*` (réservée aux synthèses et résumés) et ne repose sur aucune donnée chiffrée de dossier. Aucune donnée chiffrée non sourcée n'a été introduite.

## Vérifications effectuées

| Élément | Résultat |
|---|---|
| Fichiers produits | exactement 3 : `corrige-brut_…md`, `corrige-guide_…md`, `revue_…md` ; pas de `meta.json` |
| En-tête brut | `# CPE Externe — Sujet de la première épreuve écrite du concours externe de CPE de 2021-307332 2021 · Corrigé` |
| En-tête guide | même titre suivi de `· Corrigé guidé` |
| Avertissement + signature | `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard` dans les deux fichiers |
| Sections requises | `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide |
| Gabarit rédactionnel | brut : copie sans titre `##` dans le corps (seuls `## Présentation du sujet` et `## Bilan` hors copie), séparateurs `* * *` entre introduction, parties et conclusion, pas de « I. » ni de `### Q` ; guide : conforme au gabarit dissertation (`## Analyse du sujet`, `## Problématique`, `## Plan détaillé`, trois `### Partie`, `## Références et exemples`, `## Introduction et conclusion rédigées`, `## Pièges à éviter`, `## Bilan`) |
| Indications | le guide compte 6 `#### Solution` (analyse du sujet, problématique, trois parties, introduction et conclusion rédigées) ; les cinq qui ouvrent une étape du travail (analyse, problématique, parties) sont chacune précédée de 2 à 3 blocs `> [!INDICATION]` gradués de la plus vague à la plus précise — 14 blocs au total —, aucune indication ne livre la problématique ni le plan ; la section « Introduction et conclusion rédigées », facultative et purement reproductive, n'en requiert pas |
| Taille | guide ≈ 1,43 × le brut (29 574 o contre 20 657 o ; consigne : au moins 1,2×), vérifié par `wc -c` |
| Rappels de cours | rappels notionnels dans la présentation du guide (autorité/pouvoir/autoritarisme, bienveillance, sanction/punition, climat scolaire, instruments de l'EPLE, mission du CPE) et rappel en tête de chaque solution de partie (socle commun 2015, Bernstein, instruments de l'EPLE) |
| LaTeX | aucune formule ; pas de `\begin{align}`, `\newcommand`, tikz, ni matrice ; aucun bloc `$$` |
| Caractères de contrôle | aucun (UTF-8 propre, sans emoji), vérifié par balayage des codes < 32 hors `\n` |
| Références | toutes vérifiables (auteur, titre, date) : Hannah Arendt, « La crise de l'éducation » (1961, trad. fr. 1972) ; loi du 28 mars 1882 ; Bourdieu et Passeron, *Les Héritiers* (1964) ; Rosenthal et Jacobson, *Pygmalion in the Classroom* (1968) ; Bernstein (1975) ; Dubet, *Le déclin de l'institution* (2002) ; Prairat, *Sanction et socialisation* (2003) ; Meirieu, *Le choix d'éduquer* (2007) ; Dweck, *Mindset* (2006) ; Hattie et Timperley, « The Power of Feedback » (2007) ; Kirschner, Sweller et Clark (2006) ; Winnicott (concept d'environnement suffisamment bon, années 1950) ; Cnesco, « L'école bienveillante » (2017) ; lois n° 2013-595 du 8 juillet 2013 et n° 2019-791 du 26 juillet 2019 ; décrets n° 2015-372 du 31 mars 2015 (socle) et n° 2008-263 du 14 mars 2008 (personnels d'éducation) ; REP+ (2014) ; « Devoirs faits » (rentrée 2017) ; programme pHARe (lancé fin 2020) ; enquêtes PISA (mention générique, sans chiffre) |
| Citations | les seules citations entre guillemets sont reprises mot pour mot du sujet (« Vous vous interrogerez sur les enjeux pour l'école de concilier autorité et bienveillance pour favoriser la réussite des élèves », « structuré et problématisé », « références règlementaires liées aux politiques éducatives », « apports académiques variés issus par exemple de la philosophie, de la sociologie, des sciences de l'éducation et des sciences cognitives », « mesures, postures, situations et pratiques professionnelles », « L'école bienveillante » [titre exact de la conférence du Cnesco 2017], « The Power of Feedback » [titre exact de l'article de Hattie et Timperley], *Pygmalion in the Classroom* [titre exact]) ; aucune citation d'auteur reproduite mot pour mot, aucun rapport de jury cité ; aucune référence inventée |
| Encadrés | zéro bloc `[!INDICATION]` etc. dans le brut ; `[!INDICATION]`, `[!PIEGE]` et `[!JURY]` présents dans le guide |
| Cohérence brut/guide | mêmes introduction, conclusion, problématique et références dans les deux fichiers ; plan et formules-forces identiques ; les dates et intitulés coïncident |

## Erreurs trouvées et corrections

| Élément | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Brouillon de rédaction | La première formulation de la problématique juxtaposait deux questions sans articulation ; le guide l'annonçait comme « la question à laquelle répond la copie » sans la chaîner au plan | mineure | reformulée en une seule chaîne (l'opposition apparente → l'impossibilité de renoncer → la construction à inventer), identique au brut et au guide |
| Brouillon de rédaction | Un brouillon citait la « circulaire de rentrée » sur la bienveillance sans référence vérifiable (ni numéro, ni année certaine) | mineure | remplacée par la loi n° 2013-595 du 8 juillet 2013 et la conférence du Cnesco « L'école bienveillante » (2017), toutes deux vérifiables ; aucune circulaire non sourcée ne figure dans les fichiers finaux |
| Aucun | — | — | Aucune erreur majeure relevée à la relecture finale : pas de contresens, pas de hors-sujet, pas de référence inventée, pas de consigne de forme enfreinte |

## Incertitudes

- **Rapport de jury** : aucun rapport de cette épreuve n'a été consulté (indisponible dans la source, pas d'accès réseau autorisé dans cette session). Les attentes formulées dans le bloc `[!JURY]` reprennent les exigences de la consigne elle-même (« structuré et problématisé », sources imposées, exemples de pratiques), sans prétendre à la lettre d'un rapport spécifique.
- **Chronologie des textes** : toutes les références citées étaient publiées ou en vigueur à la session 2021, date à laquelle l'épreuve a été écrite. Le programme pHARe est daté « lancé fin 2020 » (l'annonce publique est de novembre 2020) ; sa généralisation à la rentrée 2021, postérieure à la session, n'est pas affirmée. Le millésime des lois et décrets (1882, 2013, 2015, 2019, 2008) a été vérifié sur leurs intitulés exacts ; les instruments d'EPLE (CESC, CVL/CVC, projet d'établissement) sont cités sans numéro de texte, par prudence.
- **Étymologies** : auctoritas rattaché à augere et bene velle pour bienveillance sont présentés comme les étymologies « les plus courantes » (formulation prudente), non comme des résultats philologiques tranchés.
- La désignation officielle de l'épreuve (« épreuve de maîtrise des savoirs académiques ») et la durée (4 heures) sont reprises de la page de garde du sujet ; le code d'épreuve (CHE CPE 1) n'est pas repris dans le corrigé, le titre imposé par la consigne suffisant à identifier l'épreuve.
