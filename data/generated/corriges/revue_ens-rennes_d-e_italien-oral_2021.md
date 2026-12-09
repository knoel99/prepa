# Revue — ens-rennes_d-e_italien-oral_2021

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture des deux corrigés publiés pour l'épreuve orale d'italien ENS Rennes D-E 2021 (sujet n° 1) : contrôles de forme, vérification de chaque donnée contre la source, limites signalées.

## Périmètre et fichiers

- Source lue en entier : `data/sources/annales/ens-rennes_d-e_italien-oral_2021/sujet.txt` (46 lignes, texte intégral, sans image ni figure illisible — aucune donnée n'a donc été inventée pour compenser une figure illisible).
- Fichiers produits dans `data/generated/corriges/_lot/ens-rennes_d-e_italien-oral_2021/` : `corrige-brut_ens-rennes_d-e_italien-oral_2021.md`, `corrige-guide_ens-rennes_d-e_italien-oral_2021.md`, `revue_ens-rennes_d-e_italien-oral_2021.md`. Pas de `meta.json` (conforme à la consigne du lot).

## Contrôles de forme

- En-têtes exacts : `# ENS Rennes D-E — Italien (oral) 2021 · Corrigé` (brut) et `… · Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; aucun autre titre `##` dans le corps.
- Gabarit à questions (épreuve de langue, donc gabarit « à questions » et non gabarit rédactionnel, conformément à la section « Épreuves rédactionnelles » de `docs/CORRIGES.md`) : `### Q1` à `### Q4`, chacun suivi d'un `#### Solution` dans les deux fichiers. Aucune question sautée.
- Brut : proposition complète (commentaire oral rédigé en italien, langue de l'épreuve), précédée de la ligne `**Problématique** : …` ; aucun bloc `[!INDICATION]` dans le brut.
- Guide : 2 à 3 blocs `> [!INDICATION]` gradués avant chaque `#### Solution` (Q1 : 3, Q2 : 3, Q3 : 2, Q4 : 3) ; blocs `[!METHODE]`, `[!PIEGE]`, `[!JURY]` ajoutés seulement quand ils apportent quelque chose ; rappels de cours présents (`#### Compléments de cours — Analyser un article de presse italien à l'oral` : lecture de l'article, connecteurs logiques italiens, lexique socio-économique, données chiffrées, stratégie de l'oral).
- Taille : brut ≈ 11,1 Ko, guide ≈ 17,6 Ko, soit un ratio d'environ 1,6 (≥ 1,2 requis).
- LaTeX : aucune formule utilisée dans les deux fichiers ; donc aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ, aucune matrice, aucun bloc `$$` ; aucun caractère de contrôle.

## Vérification des données contre la source

Toutes les données chiffrées et les références du corrigé ont été relues une par une contre `sujet.txt` :

| Élément | Corrigé | Source (sujet.txt) | OK |
|---|---|---|---|
| Millennials | nés entre 1981 et 1996 | « nati tra il 1981 e il 1996 » | oui |
| Cohorte mobilité descendante | 26,6 %, nés entre 1972 et 1986 | « Il 26,6% di chi è nato tra il 1972 e il 1986 » | oui |
| Crises | 2008 puis Covid-19, « due crisi economiche in dieci anni » | idem | oui |
| NEET | 22,2 % des 15-29 ans en 2019, moyenne UE 12,5 % (« Ue 28 ») | « fascia… 15 e i 29 anni… 22,2%, contro una media Ue 28 del 12,5% » | oui |
| Enquête Toniolo | fin mars-début avril 2020, 18-34 ans, 2 000 en Italie, 1 000 par pays (Allemagne, France, Espagne, Royaume-Uni) | « tra la fine di marzo e l'inizio di aprile 2020… fra i 18 e i 34 anni: duemila in Italia e mille in ciascuno degli altri grandi Paesi europei (Germania, Francia, Spagna e Regno Unito) » | oui |
| Pessimisme | plus de 60 % Italie, 46 % France, 42 % Allemagne | « più del 60%… contro il 46% e il 42% dei giovani francesi e tedeschi » | oui |
| Auteur, titre, journal, date | Alice Scaglioni, « Il Covid-19 ha davvero cancellato i sogni dei Millennials ? », Corriere della Sera, 18/08/2020 | ligne de signature du sujet | oui |
| Citations italiennes entre guillemets dans Q4 | 15 citations | reproduites mot pour mot du sujet (vérifiées une à une) | oui |

## Choix éditoriaux et limites

- La consigne est unique et ouverte (« Vous ferez une analyse de ce texte et la présenterez au jury ») : le corrigé la découpe en quatre étapes (Q1 présentation/lecture globale, Q2 structure et procédés, Q3 problématique et plan, Q4 commentaire complet). Ce découpage est une proposition de travail, pas une numérotation du sujet.
- Une seule problématique et un seul plan sont proposés, présentés comme une possibilité parmi d'autres (mentionné dans la présentation du guide et dans son bilan).
- Le commentaire complet (Q4) est rédigé en italien, langue de l'épreuve ; les étapes de préparation (Q1-Q3) et l'appareil du corrigé sont en français.
- La durée de l'oral n'est pas précisée dans la source : hypothèse d'un commentaire de 8 à 10 minutes (600-900 mots) signalée dans la présentation du guide, sans la présenter comme une donnée du sujet.
- Aucun rapport de jury n'étant disponible pour cette épreuve, le bloc `[!JURY]` du guide est formulé comme une attente générale de rédaction, sans guillemets ni attribution (conforme à la doctrine).
- Aucune figure illisible dans la source (fichier texte intégral) : rien n'a été inventé ; toutes les citations et tous les chiffres proviennent du texte.

## Erreurs trouvées à la relecture et corrections

- 0 erreur majeure, 0 contresens, 0 référence inventée, 0 donnée chiffrée erronée.
- 1 erreur mineure corrigée dans le guide : la liste des connecteurs logiques italiens contenait un lambeau de texte de rédaction (« per começar » non… / « 总之 » non…), remplacé par la liste propre (« per incominciare », « in sintesi »).
- 1 point de vigilance signalé plutôt que corrigé : « Ue 28 » dans la source désigne l'Europe à 28 (et non une année) — un bloc `[!PIEGE]` du guide le signale explicitement au candidat.
