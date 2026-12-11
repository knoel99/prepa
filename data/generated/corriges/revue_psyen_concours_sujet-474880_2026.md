# Revue — psyen_concours_sujet-474880_2026

Relecture des deux corrigés rédigés pour le sujet PsyEN Concours 474880 2026 (épreuve écrite « PSE », session 2026, étude de cas du CEC et du jeune Alexandre) : vérifications de forme, de couverture du sujet, et limites de la source. Aucun méta.json produit (hors périmètre demandé).

## Fichiers produits

- `corrige-brut_psyen_concours_sujet-474880_2026.md` (23 819 octets)
- `corrige-guide_psyen_concours_sujet-474880_2026.md` (39 354 octets, soit 1,65 × le brut ; règle : au moins 1,2 ×)
- `revue_psyen_concours_sujet-474880_2026.md` (le présent fichier)

## Périmètre

Le sujet a été lu en entier (extraction texte `data/sources/annales/psyen_concours_sujet-474880_2026/sujet.txt`) : page de garde (« PSE EDA 2 – PSE EDC 2 », imprimerie nationale « 19 0621 »), texte de la mise en situation (CEC de la circonscription du premier degré de D…, cas d'Alexandre, résultats du WISC-V, suspicion de TSA, projet de saisine du rectorat pour le PsyEN membre du GACS), les 4 questions, et les pièces jointes telles qu'extraites (documents n°1, n°2 et n°4 ; le document n°3 est listé mais son contenu est absent de l'extraction).

## Vérifications de forme

- En-têtes exacts : `# PsyEN Concours — Sujet 474880 2026 · Corrigé` (brut) et `# PsyEN Concours — Sujet 474880 2026 · Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Épreuve à questions : `### Q1` à `### Q4`, chacune suivie de `#### Solution`, dans les deux fichiers ; numérotation conforme au sujet (4 questions, aucune sautée). Le gabarit rédactionnel (dissertation/synthèse) de `docs/CORRIGES.md` ne s'applique pas : il s'agit d'une épreuve à questions numérotées.
- Guide : 3 indications `> [!INDICATION]` graduées avant chaque `#### Solution` (12 au total), blocs `[!METHODE]` et `[!PIEGE]` (2 par question), et un `#### Rappel de cours` après chaque question. Aucun `[!JURY]` (aucune citation de rapport de jury, rien d'inventé).
- Brut : aucun bloc d'encadré pédagogique (`[!INDICATION]`, `[!METHODE]`, `[!PIEGE]`, `[!JURY]`).
- LaTeX : aucune formule mathématique utilisée dans les deux corrigés (sujet de sciences humaines) ; donc aucun bloc `$$`, aucun `\begin{align}`, aucun `\newcommand`, aucun tikz, aucune matrice. Aucun caractère de contrôle ; encodage UTF-8 ; pas d'emoji.
- Guide ≥ 1,2 × le brut en octets (39 354 / 23 819 = 1,65).

## Couverture du sujet

- **Q1** : place des PsyEN comme personnes qualifiées invitées ponctuellement (clause d'ouverture du CEC, document n°1), non membres de droit ; bases réglementaires (article 57 de la loi n° 2013-595 du 8 juillet 2013, Code de l'éducation), infra réglementaires (référentiel de compétences des PsyEN, arrêté du 10 août 2017 ; circulaire n° 2016-045 du 29-3-2016 et groupes de bassin pouvant s'inscrire dans les CEC, document n°4) ; absence de jurisprudence spécifique ; « bon sens » (instance de concertation, parole consultative) ; limite déontologique (code de déontologie des psychologues de 1996, secret professionnel aménagé, synthèse de bilan partagée avec l'accord des parents) ; complémentarité des deux spécialités EDA et EDO/EDC.
- **Q2** : transition située dans le cycle 3 (CM1-CM2-6ème, cycle de consolidation) ; contraintes cognitives (profils hétérogènes, fonctions exécutives, mémoire de travail, vitesse de traitement — profil WISC-V d'Alexandre : ICV 143, IVS 76, IRF 126, IMT 80, IVT 78, écart de 67 points, QI total non interprétable), sociales (pairs, climat de classe, lien école-famille) et affectives (pyramide de Maslow, document n°2 : sécurité, appartenance, estime avant accomplissement) ; modalités d'interaction : expliciter, partager l'information (fiches de liaison, synthèses), co-construire le projet de liaison, commissions, formation, médiation ; posture de tiers (neutralité bienveillante).
- **Q3** : cadre GACS (circulaire 2016-045, approche systémique, groupes pluricatégoriels pilotés par le recteur, groupes départementaux du 1er degré avec attention au cycle 3, groupes de bassin dans les CEC) ; outils (application locale d'enquête climat scolaire, application Faits Établissement et signaux faibles, site Canopé, formations PNF) ; leviers du PsyEN (diagnostic partagé, repérage, médiation, pHARe, CPS, appui aux équipes, coéducation, partenariats médico-sociaux : médecin scolaire, infirmier, service social scolaire, CMP/CMPP, MDS) ; relais du PsyEN membre du GACS sollicité par le rectorat (projet de la réunion) ; « École de la confiance » (loi du 26 juillet 2019) ; prévention primaire/secondaire/tertiaire.
- **Q4** : stratégie en sept temps au CEC (représentativité du cas, qualification des besoins éducatifs particuliers, orientation vers l'évaluation pluridisciplinaire de la suspicion de TSA — CRA, CMPP, médecin scolaire, neuropédiatre —, aménagements pour la 6ème : prévisibilité, consignes explicites, compensation visuo-spatiale, temps majoré, AESH, PAP/PAI, ULIS si notification MDPH/GEVA-Sco, choix d'un établissement au climat bienveillant sur critères objectifs issus de l'enquête climat scolaire, saisine du rectorat pour le PsyEN GACS, continuité du suivi PsyEN 1er/2nd degré avec fiche de liaison, visite préalable, référent, cellule de veille) ; option EDA (remédiation, fonctions exécutives, aménagements des apprentissages, estime de soi) ; option EDO/EDC (projet de scolarisation, aménagements d'examens, orientation, CIO, MDPH, visite et stage d'observation en 6ème).

## Erreurs et limites signalées

- **Document n°3 absent de l'extraction (limite majeure de la source, non corrigée dans les corrigés)** : la liste des pièces jointes annonce « Document n°3 : Points de repères à propos du climat scolaire », mais l'extraction texte passe du document n°2 au document n°4 sans aucun contenu pour le n°3. Conformément à la règle, rien n'a été inventé pour ce document : les éléments relatifs au climat scolaire dans les corrigés s'appuient uniquement sur le texte du sujet (bienveillance, bien-être, empathie, éthique relationnelle), le document n°4 (GACS, enquête climat scolaire, Faits Établissement, signaux faibles) et les connaissances générales du programme. Si le PDF source est disponible, relire le document n°3 et compléter éventuellement Q3.
- **Écart de nommage dans la source (mineur, non corrigé dans les corrigés)** : la question 4 mentionne « l'option de concours que vous avez choisie (EDA ou EDO) », tandis que la page de garde porte « PSE EDA 2 – PSE EDC 2 ». Les corrigés traitent les deux options telles que nommées (EDA et EDO, avec la mention EDC de la page de garde) et laissent les deux libellés tels quels ; aucune hypothèse n'est faite sur un troisième libellé.
- **Données chiffrées** : seuls les chiffres du texte du sujet sont repris (les cinq indices du WISC-V : 143, 76, 126, 80, 78). L'écart de 67 points et le caractère non interprétable du QI total sont des conséquences des règles d'interprétation usuelles du WISC-V (hétérogénéité des indices), présentées comme telles ; aucun autre chiffre n'est introduit.
- **Diagnostic de TSA** : les corrigés ne posent pas de diagnostic — le PsyEN « évoque » la suspicion et oriente vers l'évaluation pluridisciplinaire (CRA, CMPP, médecin scolaire, neuropédiatre), conformément au texte du sujet (« suspicion de TSA »).
- **Références institutionnelles** : les textes sont nommés avec leur date (loi n° 2013-595 du 8 juillet 2013, arrêté du 10 août 2017, circulaire n° 2016-045 du 29-3-2016, loi du 26 juillet 2019, loi n° 2005-102 du 11 février 2005, code de déontologie des psychologues de 1996) mais sans numéros d'article autres que l'article 57 cité par le sujet lui-même, ni numéros de circulaires subsidiaires, qui n'étaient pas vérifiables dans la source et n'ont pas été inventés. À vérifier avant publication si une précision au numéro près est exigée.
- **Citations** : seules les citations entre guillemets du dossier lui-même sont reproduites (« continuité pédagogique par l'explicitation », « le conseil école-collège peut inviter à participer ponctuellement à ses travaux toute personne dont les compétences peuvent lui être utiles », « au titre de sa représentativité », « bienveillant », « signaux faibles », « École de la confiance » telle que nommée dans le sujet) ; le reste est paraphrasé. Aucune citation de rapport de jury n'est attribuée.
- **Figures** : le sujet ne comporte aucune figure. La page de garde, la page de codes et la durée de l'épreuve ne figurent pas dans l'extraction texte ; elles n'ont pas été ajoutées.
- **Gabarit retenu** : épreuve à questions (4 questions numérotées), donc gabarit `### Q<n>` + `#### Solution`, et non le gabarit rédactionnel (dissertation/synthèse) de `docs/CORRIGES.md`.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures / limites : 3 (document n°3 absent de l'extraction et non inventé, écart de libellé EDO/EDC laissé tel quel, références juridiques nommées sans numéros de circulaires subsidiaires non vérifiables).
- Questions non traitées : 0 (Q1 à Q4 couvertes dans le brut et dans le guide).
