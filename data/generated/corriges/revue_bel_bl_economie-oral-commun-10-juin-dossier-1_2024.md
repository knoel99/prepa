# Revue — bel_bl_economie-oral-commun-10-juin-dossier-1_2024

Relecture des deux corrigés rédigés par IA pour le dossier 1 du 10 juin 2024 (BEL BL, Économie, oral commun, session 2024).

## Périmètre et méthode de relecture

- Source lue en entier : `data/sources/annales/bel_bl_economie-oral-commun-10-juin-dossier-1_2024/sujet.txt` (épreuve commune sur dossier : oral ; jury Nina Guyon et Mathieu Parenti ; thème « Les politiques commerciales face au réchauffement climatique » ; cinq documents).
- Nature retenue : épreuve orale sur dossier traitée en gabarit à questions — les cinq documents du dossier sont les cinq questions (Q1 à Q5), comme pour les oraux sur dossier déjà publiés (ex. commentaire de documents historiques BEL AL) ; le sujet ne contient pas de questions numérotées explicites.
- Fichiers relus : `corrige-brut_bel_bl_economie-oral-commun-10-juin-dossier-1_2024.md` (15 162 octets) et `corrige-guide_bel_bl_economie-oral-commun-10-juin-dossier-1_2024.md` (26 029 octets), soit un rapport guide/brut de **1,72** (conforme à la règle « au moins 1,2 fois la taille du brut »). Aucun `meta.json` produit, conformément à la consigne du lot.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q2, Q4, Q5 | Figures illisibles dans la source texte (graphique UE, graphique sectoriel, carte d'inondation) : l'image n'est pas OCRisée, seules les notes de lecture sont lisibles | Majeure si inventée | Aucune valeur chiffrée inventée : méthode de lecture donnée, réponse déductible de la note uniquement. Seuls chiffres cités : 9 % et 22 % (note du document 4) ; 1 %, 10 %, 2 % de probabilité annuelle et les périodes de récurrence 100/50/10 ans (note du document 5) ; < 1 % d'électricité charbon exportée (texte du document 3). Limite signalée dans chaque solution, dans la présentation et dans le bilan des deux corrigés. |
| Q1 | Risque de citation verbatim inventée | Mineure | Aucune citation entre guillemets tirée des documents ; les références citées (Fontagné & Schubert 2023, *Annual Review of Economics* 15, 389-424 ; Nordhaus 2015, *AER* 105(4), 1339-1370 ; Farrokhi & Lashkaripour 2024, mimeo ; Banque mondiale 2012 ; Barrett 2003 ; règlement (UE) 2023/956 ; CCNUCC 1992, Kyoto 1997, Paris 2015 ; GIEC 2021-2023) sont celles du dossier ou des repères usuels vérifiables, formulées sans guillemets. |
| Q3 | Formulation du tarif à la teneur en carbone | Mineure | Écrite sous forme d'une relation par bloc `$$…$$` : τ_i = P_C × C_i, puis τ = 2 % dans un bloc séparé (pas de relations enchaînées sur une même ligne). |
| Q5 | Calcul de probabilité | Mineure | P_n = 1 − (1−p)^n avec p = 1/T ; exemple P_30 = 1 − 0,99^30 ≈ 26 % vérifié (1 − 0,7397 = 0,2603). Chaque relation dans son propre bloc `$$…$$`. |
| Ensemble | Conformité formelle | — | En-têtes exacts (`… · Corrigé` / `… · Corrigé guidé`), avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; `### Q<n>` puis `#### Solution` pour chacune des cinq questions ; `> [!INDICATION]` avant chaque solution du guidé (2 à 3 indications graduées par question, sans jamais donner le résultat), blocs `[!METHODE]` et `[!PIEGE]` ajoutés quand ils apportent quelque chose ; pas de bloc d'encadré pédagogique dans le brut. |
| LaTeX | Interdits vérifiés | — | Aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; pas de matrice (aucun `pmatrix` nécessaire) ; `$$` strictement par paires ; une seule relation par ligne de bloc `$$…$$` ; formules en ligne limitées. Recherche de caractères de contrôle (hors retour chariot) : aucun. |

## Points de vigilance restants (non corrigés, assumés)

- Les documents 2, 4 et 5 restent des images non lisibles : si le PDF du sujet est un jour OCRisé, compléter les lectures de courbes (niveaux et tendances des émissions UE inventaire vs importées ; position des secteurs dans le nuage de points ; zones géographiques les plus foncées de la carte) — aucune de ces lectures n'a été simulée ici.
- Le sujet ne consigne pas les questions posées par le jury pendant l'échange oral ; le corrigé couvre l'analyse du dossier (Q1-Q5) et liste en bilan les questions d'échange transposables, sans en inventer de « officielles ».
- La problématique transversale proposée est une construction de corrigé, présentée comme telle ; elle n'est pas attribuée au jury.

## Conclusion

Deux erreurs majeures potentielles (invention de valeurs sur figures illisibles) évitées par méthode ; erreurs mineures de forme corrigées (formules, citations, en-têtes). Les deux corrigés sont conformes à la doctrine `docs/CORRIGES.md` (gabarit à questions, sections imposées, signature, LaTeX KaTeX aéré) et au contrat de fichiers du lot (trois fichiers, pas de `meta.json`).
