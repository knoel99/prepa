# Revue — bel_bl_economie-oral-commun-20-juin_2024

Relecture du corrigé IA (brut et guidé) pour l'épreuve BEL BL — Économie (oral commun), 20 juin 2024, sujet « Logement, bâtiment et changement climatique ».

## Résumé

- **Nature de l'épreuve** : oral commun **sur dossier** (5 documents, aucun énoncé de questions écrit dans le sujet). Le gabarit « à questions » a été retenu : les questions Q1–Q8 sont les questions d'entretien reconstruites à partir du dossier (un axe par document, dans l'ordre, plus une synthèse), comme pour les oraux sur dossier publiés par ailleurs. Ce n'est ni une dissertation, ni une synthèse, ni une contraction : le gabarit rédactionnel de `docs/CORRIGES.md` ne s'applique pas.
- **Questions traitées** : 8/8 (Q1–Q8), aucune sautée.
- **Erreurs majeures trouvées** : 0. **Erreurs mineures** : 0. **Points de vigilance / limites de la source** : 4 figures illisibles (voir ci-dessous).

## Tableau de relecture

| Question | Problème relevé | Gravité | Correction retenue |
|---|---|---|---|
| Q1 | Aucun. Vérification : 21 + 27 = 48 Md€ ; −150 MtCO2e en 10 ans ≈ −35 % ; 85 % par substitution de capital ; ~2 pts de PIB/an — tous conformes au document 1 | — | Valeurs du document 1 restituées telles quelles |
| Q2 | Risque de confondre investissement total du tertiaire (~30 Md€, dont ~10 Md€ publics) et investissement supplémentaire (27 Md€) | mineure (prévenue) | Le brut et le guidé distinguent explicitement les deux grandeurs ; piège signalé en `[!PIEGE]` dans le guidé |
| Q3 | Définition de l'effet rebond à restituer en pourcentage de la réduction anticipée (formulation du document 2) | — | Formule donnée, canaux direct (prix du service) et macro (substitution, effet croissance : réallocation, innovation induite, multiplicateur keynésien) distingués, backfire de Jevons (> 100 %) mentionné |
| Q4 | Ne pas conclure que l'effet rebond rend les politiques d'efficacité contre-productives en général | mineure (prévenue) | Réponse nuancée : backfire non établi comme cas général, ampleur mal évaluée empiriquement (définitions, données, méthodologies hétérogènes) → complémentarité instruments prix/normes |
| Q5 | Calendrier à restituer exactement : gel des loyers F/G (août 2022), interdictions de louer G 2025, F 2028, E 2034, audit à la vente | — | Conforme au document 3 ; 55 % du parc locatif privé francilien à faible performance (Lecture du tableau, 2018) ; effet de bord sur l'offre locative signalé |
| Q6 | Tableau du document 4 illisible (image non OCRisée) | limite de source | Seules les valeurs de la « Lecture » utilisées : 37,8 M de logements, 31 031 milliers de résidences principales (82,1 %, +1,1 %/an depuis 1983) ; complémentaire déduit ≈ 6,8 M (≈ 18 %) ; aucune valeur de catégorie inventée |
| Q7 | Graphique du document 5 partiellement illisible (image non OCRisée) | limite de source | Seule la « Lecture » chiffrée utilisée : ouvriers qualifiés du gros œuvre, besoins 2030 = 37 % de l'effectif, jeunes débutants = 13 % ; OQ/OPQ/AM et bulles proportionnelles mentionnés ; autres métiers non chiffrés |
| Q8 | Synthèse : risque de paraphrase au lieu d'articulation | — | Cinq conditions (financement, réglementation, effet rebond, main-d'œuvre, équité), chacune appuyée sur un document et un chiffre du dossier |

## Incertitudes et limites de la source

- **Figures illisibles dans l'extraction texte** (sujet extrait sans OCR) : graphique du document 1 (investissements additionnels par secteur), tableau du document 3 (répartition selon le statut d'occupation), tableau du document 4 (répartition du parc par catégorie), détail du graphique du document 5 (tous métiers). Pour chacune : la méthode de lecture est donnée et seules les valeurs déductibles du texte (« Lecture », commentaires) sont utilisées ; **aucune valeur de figure n'a été inventée**. Ces limites sont rappelées dans la présentation et le bilan des deux corrigés.
- **Questions reconstruites** : le sujet ne comporte pas de questions numérotées (épreuve sur dossier) ; les Q1–Q8 sont des questions d'entretien proposées, couvrant tous les documents. Le choix est consigné ici, conformément aux règles du lot.
- **Connaissances de cours mobilisées** (SNBC, loi Climat et résilience, DEET, aides à la rénovation type MaPrimeRénov'/CEE, éco-prêt) : rappels généraux du programme, sans valeur chiffrée inventée ; les seuls chiffres du corrigé proviennent du dossier.

## Contrôle de forme

- En-tête exact `# BEL BL — Économie (oral commun) — 20 juin 2024 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement non officiel, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` : présents dans les deux fichiers.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide ; chaque question en `### Q<n>` avec `#### Solution` ; `> [!INDICATION]` avant chaque solution dans le guide (1 à 3 indications graduées, aucun résultat donné dans une indication).
- Taille du guide ≈ 1,5 × celle du brut (24,0 ko contre 15,7 ko), conforme au contrat (1,5 à 2 × viser, minimum 1,2 ×).
- LaTeX : pas de `\begin{align}`, pas de `\newcommand`, pas de tikz ; pas de matrice ; blocs `$$…$$` par paires, **une seule relation par ligne** de bloc ; `\boxed{…}` pour les résultats ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Fichiers écrits : `corrige-brut_bel_bl_economie-oral-commun-20-juin_2024.md`, `corrige-guide_bel_bl_economie-oral-commun-20-juin_2024.md`, `revue_bel_bl_economie-oral-commun-20-juin_2024.md` (pas de `meta.json`, conformément à la consigne).
