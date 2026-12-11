# Revue — psyen_concours_sujet-474868_2026

Relecture des deux corrigés rédigés pour le sujet PsyEN Concours 474868 2026 (épreuve écrite « PSE », session 2026) : vérifications de forme, couverture du dossier, et limites de la source. Aucun méta.json produit (hors périmètre demandé).

## Fichiers produits

- `corrige-brut_psyen_concours_sujet-474868_2026.md` (24 138 octets)
- `corrige-guide_psyen_concours_sujet-474868_2026.md` (37 544 octets, soit 1,56 × le brut ; règle : au moins 1,2 ×)
- `revue_psyen_concours_sujet-474868_2026.md` (le présent fichier)

## Vérifications de forme

- En-têtes exacts : `# PsyEN Concours — Sujet 474868 2026 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Épreuve à questions : `### Q1` à `### Q4`, chacune suivie de `#### Solution`, dans les deux fichiers.
- Guide : trois indications graduées `> [!INDICATION]` avant chaque `#### Solution` (elles orientent — dimensions cliniques à confronter, notions à mobiliser, conditions des dispositifs, actions à dérouler — sans donner le résultat), rappels de cours dédiés (`#### Rappel de cours — …`) après chaque question, blocs `[!METHODE]` et `[!PIEGE]` présents ; aucun `[!JURY]` (aucun rapport de jury disponible pour cette épreuve, rien d'inventé).
- Brut : aucun bloc d'encadré pédagogique (`[!INDICATION]`, `[!METHODE]`, `[!PIEGE]`, `[!JURY]`).
- LaTeX : aucune formule mathématique utilisée (sujet de sciences humaines) ; donc aucun bloc `$$`, aucun `\begin{align}`, aucun `\newcommand`, aucun tikz, aucune matrice `pmatrix`. Aucun caractère de contrôle ; encodage UTF-8 ; pas d'emoji.

## Couverture du dossier

- **Texte de cadrage** : attention comme habileté cognitive déterminante des conduites adaptatives, « première condition de la réussite scolaire », en construction durant l'enfance et l'adolescence, perfectible ; insuffisance pouvant « gravement entraver » les comportements scolaires « jusqu'à générer des carences d'apprentissages » ; « TDA/H » « souvent invoqué par les enseignants » — traité en Q1 (signalement vs diagnostic) et Q2 (attention perfectible).
- **Vignette Enzo** : PsyEN du collège sollicité par le chef d'établissement ; synthèse du collègue de l'école (demande de l'enseignante de CM2, entretiens avec les parents puis seul, comportement « instable », résultats inégaux sans carence profonde, envisagement d'orientation adaptée / dossier MDPH, examen psychométrique sans déficience cognitive, plaintes d'Enzo, comparaison aux copains, découragement, culpabilité et retentissement familial, méthodes de travail — concentration sur la moitié du temps, 10 minutes d'affilée, affaires perdues, CDOEA prononcée pour l'enseignement adapté au motif « TDA/H », parents opposés, maintien en 6e ordinaire avec révision d'affectation) — traitée en Q1 (analyse), Q2 (fonctions exécutives/inhibition), Q3 (cadre institutionnel), Q4 (actions du PsyEN).
- **Annexe A** (plaquette HyperSupers – TDAH France) : définition neurodéveloppementale polyfactorielle, 3 dimensions cliniques, perturbations cognitives durables, troubles « Dys » associés, retentissement sur l'estime de soi (opposition, provocation, anxiété, dépression), échec scolaire et handicap cognitif, aménagements éducatifs « préalable indispensable au traitement médicamenteux éventuel », projet thérapeutique (aménagements + guidance parentale + prise en charge pluridisciplinaire) — cités en Q1, Q2 et Q4.
- **Annexe B** (infographie TDAH) : prévalences (3,6 % à 5,4 % des écoliers, Lecendreux 2011 ; 1 à 2 enfants par classe ; environ 3 % des adultes, Caci 2014) ; symptoms des trois dimensions ; perturbations attentionnelles (sélective/soutenue/partagée), mnésiques (boucle phonologique, calepin) et exécutives ; troubles associés (50 à 80 %) ; retentissement ; « tous les enfants ne présentent pas l'ensemble de ces troubles » ; TDAH sans hyperactivité « en particulier les filles » ; persistance adulte (50 à 60 %) ; repérage des difficultés d'apprentissage (71 %) ; aménagements de classe détaillés (placement, segmentation, consignes, reformulation, écriture au tableau, présence derrière l'élève, code anti-impulsivité, canalisation de l'hyperactivité, check-lists, objectifs atteignables, renforcement positif, intégration sociale) — cités en Q1, Q2 et Q4.
- **Annexe C** (Olivier Houdé, *Sciences Humaines* mensuel n° 265, décembre 2014) : heuristique (rapide, intuitive, piège perceptif longueur/nombre de Piaget) vs algorithme (effort, analyse, résultat certain) ; coexistence des deux stratégies dès la naissance ; inhibition comme « troisième système » pour résister aux heuristiques et activer les algorithmes, dans toutes les formes de connaissance ; « l'intelligence consiste à arbitrer » ; « apprendre à résister » comme moteur du développement — traité en Q2.
- **Annexe D** (IH2EF, « Scolarisation des élèves à besoins éducatifs particuliers », maj 13 mars 2019) : définition des EBEP ; RASED, PPRE, enseignement adapté (SEGPA, EREA, LEA), dispositifs relais ; PAP (avis médical, Dys/TDAH/EHP, médecin scolaire, modèle national), PAI, PPS (MDPH, CDAPH, moyens humains/matériels), APAD/SAPAD, refus scolaire anxieux ; EANA/EFIV, UPE2A, CASNAV ; textes en vigueur cités — traité en Q3 et mobilisé en Q1 (conditions du PPS et du PAP) et Q4 (PPRE/PAP).

## Erreurs et limites signalées

- **LIMITE MAJEURE — page des questions non extraite** : le fichier `sujet.txt` (extraction `pdftotext -layout`, sans OCR) contient le texte de cadrage, la vignette et les annexes A à D, mais **pas la page de consignes/énoncé des questions**, qui est une page image du PDF. La décomposition en quatre questions (Q1 analyse de la situation et discussion du « TDA/H » ; Q2 psychologie cognitive ; Q3 cadre institutionnel ; Q4 posture du PsyEN) est **reconstituée** à partir du dossier et du format des sujets voisins de la même épreuve session 2026 (sujet 474835 : quatre questions ; sujet 474862 : trois questions). Les intitulés exacts et la numérotation du sujet sont **à vérifier impérativement sur `sujet.pdf`** avant toute publication ; les solutions couvrent l'intégralité du dossier afin que le corrigé reste exploitable quelle que soit la formulation exacte des questions. Aucun intitulé de question n'est présenté comme cité du sujet.
- **Figure illisible (annexe C)** : le « schéma ci-dessous » heuristique/algorithme de l'article Houdé est une image non extraite ; il est décrit en texte (deux stratégies + système d'inhibition) et **non reproduit** ; rien n'a été inventé.
- **Infographie (annexe B)** : extraction partielle en texte (colonnes lisibles) ; les valeurs numériques reprises (3,6 %–5,4 %, 3 %, 50–80 %, 71 %, 50–60 %) sont celles du texte extrait ; aucune valeur extérieure inventée.
- **Durée et coefficient de l'épreuve** : absents de l'extraction texte ; non ajoutés (même choix que la revue du sujet 474835).
- **Citations** : seules les expressions entre guillemets du dossier sont citées telles quelles (« apparente instabilité », « perturbe le climat de la classe », « TDA/H », « tous les enfants ne présentent pas l'ensemble de ces troubles », « ne pas les oublier dans leur coin », « préalable indispensable au traitement médicamenteux éventuel », « grave et persistante », « constaté par un avis médical », etc.) ; le reste est paraphrasé. Aucune citation de rapport de jury (aucun rapport disponible).
- **Références institutionnelles** : décret n° 2017-889 du 9 mai 2017, arrêté du 10 août 2017, code de déontologie des psychologues de 1996 nommés tels que repris dans les corrigés PsyEN voisins du même concours ; aucun numéro d'article inventé.
- **Gabarit retenu** : épreuve à questions, donc gabarit `### Q<n>` + `#### Solution` (et non le gabarit rédactionnel dissertation/synthèse de `docs/CORRIGES.md`), conformément aux sujets PsyEN voisins publiés (474835, 474862).

## Bilan de la revue

- Erreurs majeures : 0 dans les fichiers produits ; 1 limite majeure de la source (page des questions en image, décomposition reconstituée et signalée dans les trois fichiers).
- Erreurs mineures / limites : 3 (figure annexe C non extraite, infographie annexe B partiellement textuelle, durée/coefficient absents de la source).
- Questions non traitées : 0 (Q1 à Q4 couvertes dans le brut et dans le guide, sur l'ensemble du dossier : cadrage, vignette, annexes A–D).
