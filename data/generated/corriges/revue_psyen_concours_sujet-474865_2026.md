# Revue — psyen_concours_sujet-474865_2026

Relecture des deux corrigés rédigés pour le sujet PsyEN Concours 474865 2026 (épreuve PSE EDA 2 / PSE EDC 2, session 2026) : vérifications de forme, de couverture du sujet, et limites de la source. Aucun méta.json produit (hors périmètre demandé).

## Fichiers produits

- `corrige-brut_psyen_concours_sujet-474865_2026.md` (27 570 octets)
- `corrige-guide_psyen_concours_sujet-474865_2026.md` (36 959 octets, soit 1,34 × le brut ; règle : au moins 1,2 ×)
- `revue_psyen_concours_sujet-474865_2026.md` (le présent fichier)

## Vérifications de forme

- En-têtes exacts : `# PsyEN Concours — Sujet 474865 2026 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Épreuve à questions : `### Q1` à `### Q4`, chacune suivie de `#### Solution`, dans les deux fichiers ; aucune question sautée.
- Guide : trois indications `> [!INDICATION]` graduées avant chaque `#### Solution` (elles orientent sans donner le résultat), blocs `> [!METHODE]` et `> [!PIEGE]` après chaque solution, et une section `#### Rappel de cours — …` après chaque question ; aucun bloc `[!JURY]` (aucune citation de rapport de jury, rien d'inventé).
- Brut : aucun bloc d'encadré pédagogique (`[!INDICATION]`, `[!METHODE]`, `[!PIEGE]`, `[!JURY]`).
- LaTeX : aucune formule mathématique utilisée dans les deux corrigés (sujet de sciences humaines) ; donc aucun bloc `$$`, aucun `\begin{align}`, aucun `\newcommand`, aucun tikz, aucune matrice. Aucun caractère de contrôle ; encodage UTF-8 ; pas d'emoji.

## Couverture du sujet

- **Mise en situation** (pages 1–2 du sujet) : demande du chef d'établissement au PsyEN du collège de R…, réexamen de la situation d'Enzo (12 ans, 6ème, instabilité signalée), synthèse de la collègue (bilan psychométrique sans déficience cognitive, résultats inégaux, travail du soir, découragement, comparaison aux pairs, croyance « travailler ne sert à rien », agacement face à l'aide parentale, culpabilité et retentissement familial, concentration ≤ 10 minutes d'affilée sur 50 % du temps, désorganisation), décision de la CDOEA (orientation vers l'enseignement adapté « au motif » TDA/H) contestée par les parents, maintien en 6ème ordinaire défendu avec révision possible.
- **Document A** (brochure HyperSupers-TDAH France) et **document B** (présentation du TDAH) : définition, prévalences (3,6–5,4 % écoliers, Lecendreux 2011 ; ~3 % adultes, Caci 2014), trois dimensions cliniques, perturbations de l'attention sélective/soutenue/partagée, de la mémoire de travail et des fonctions exécutives, 50–80 % de troubles associés, 71 % de difficultés d'apprentissage, retentissement sur l'estime de soi, persistance 50–60 %, formes sans hyperactivité (filles), aménagements de classe et astuces, projet thérapeutique (aménagements, guidance parentale, pluridisciplinaire).
- **Annexe 2** (Houdé, *Sciences Humaines* n° 265, déc. 2014) : heuristique vs algorithme, inhibition, expérience de Piaget (longueur/nombre).
- **Document IH2EF** (13 mars 2019) : EBEP, RASED, PPRE, enseignement adapté (SEGPA, EREA, LEA), PAP (avis médical, modèle national), PAI, PPS (MDPH/CDAPH), APAD/SAPAD, EANA/EFIV/CASNAV, circulaires citées dans le document.
- **Q1** : analyse de la situation et de la demande, cinq enjeux (diagnostique, scolaire, clinique, familial, institutionnel). **Q2** : sémiologie du TDAH et critères DSM-5/CIM-11 non documentés par le dossier, cadre Houdé (inhibition, heuristique/algorithme), facteurs motivationnels (Dweck, Weiner, Seligman, Bandura, Festinger, Deci et Ryan), hypothèse plurifactorielle retenue. **Q3** : évaluation multi-sources et multi-contextes (profil cognitif, BRIEF, TAP/TEA-Ch, apprentissages, Conners, entretiens, observation), lien médecin scolaire/RASED/équipe, compte rendu au chef d'établissement. **Q4** : posture (référentiel, code de déontologie de 1996, pas de diagnostic médical par le PsyEN), actions par publics (élève, famille, équipe éducative avec les aménagements du document A), dispositifs (PAP, PPRE, maintien en ordinaire, PPS via MDPH/CDAPH, CDOEA), réponse au chef d'établissement en quatre temps.

## Erreurs et limites signalées

- **Limite majeure de la source** : dans l'extraction texte `sujet.txt` du PDF, la page portant les questions de l'épreuve est une **image non extraite** (le texte extrait saute de la page 2, fin de la synthèse de la collègue, aux pages 3–4, début du document A ; aucune ligne « QUESTION » n'apparaît dans les 497 lignes du fichier). La **décomposition en Q1–Q4 retenue dans les deux corrigés est déduite de la mise en situation lisible** (« réexaminer la situation du jeune Enzo ») et des documents fournis, selon la structure usuelle de l'épreuve PSE EDA 2 / PSE EDC 2. Elle devra être **confrontée au PDF officiel** (`data/sources/annales/psyen_concours_sujet-474865_2026/sujet.pdf`) avant publication : si la page des questions comporte une numérotation ou un nombre de questions différent, renommer/réarticuler les `### Q<n>` en conséquence. Aucun énoncé de question, aucune question chiffrée et aucune figure n'a été inventé pour combler cette page.
- **Durée et coefficient de l'épreuve** : non présents dans l'extraction texte ; non ajoutés dans les corrigés.
- **Gabarit retenu** : épreuve de dossier à questions (gabarit `### Q<n>` + `#### Solution`), et non le gabarit rédactionnel (dissertation/synthèse) de `docs/CORRIGES.md` — cohérent avec le traitement des sujets frères du lot (474835, 474838 : PSE EDA 1 / PSE EDC 1, 4 questions numérotées traitées en `### Q<n>`).
- **Références et chiffres** : seuls les chiffres du dossier sont repris (3,6–5,4 %, ~3 %, 50–80 %, 71 %, 50–60 %, 10 minutes, 12 ans) ; les auteurs cités (Lecendreux 2011, Caci 2014, Houdé 2014, HyperSupers-TDAH France, IH2EF 2019) le sont tels que nommés dans le dossier. Les théories mobilisées (DSM-5/CIM-11, Baddeley, Miyake, Houdé, Dweck, Weiner, Seligman, Bandura, Festinger, Deci et Ryan, code de déontologie de 1996, WISC, BRIEF, Conners, TAP/TEA-Ch) sont des connaissances générales usuelles du programme PsyEN, introduites sans citation entre guillemets ; aucune citation de rapport de jury n'est attribuée. Les dispositifs (PAP, PAI, PPS, PPRE, APAD/SAPAD, CDOEA, MDPH/CDAPH, RASED, SEGPA, ULIS, EREA, LEA, EANA/CASNAV) sont décrits tels que présentés dans le document IH2EF du dossier, sans numéros de circulaires inventés.
- **Figures** : le sujet ne comporte aucune figure lisible dans l'extraction ; rien n'a été inventé pour des images illisibles.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures / limites : 2 (page des questions du PDF en image non extraite → décomposition Q1–Q4 déduite et à confronter au PDF officiel ; durée/coefficient absents de la source).
- Questions non traitées : 0 (Q1 à Q4 couvertes dans le brut et dans le guide).
