# Revue — Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2022

Corrigé original (aucune copie IA source à relire) : les trois fichiers ont été rédigés puis relus contre le sujet `data/sources/annales/bac-technologique_stl_mathematiques-metropole-antilles-guyane-biotechnologies_2022/sujet.txt` et la doctrine `docs/CORRIGES.md`. Pas de `meta.json` (consigne du lot) ; pas de rapport de jury disponible pour cette session, donc aucun bloc `[!JURY]` cité, seulement des exigences générales de rédaction sans attribution.

## Vérifications portées sur les calculs et les positions

- **Q6** : $\Delta A_{\text{essai}} = 0{,}683 - 0{,}061 = 0{,}622$ ; $\Delta A_{\text{blanc}} = 0{,}059 - 0{,}058 = 0{,}001$ ; $\Delta A = 0{,}621$ ; $c = 0{,}645 \times 0{,}621 \times 10 = 4{,}005 \approx 4{,}0$ mmol·L⁻¹ (arrondi 4,0 ; cohérent avec le seuil de 3,20 et la suite leptospirose du sujet). Vérifié deux fois, dont une par décomposition séparée des deux écarts.
- **Q9/Q10** : L1 « CTCAGCGGCGAACG » retrouvée à l'identique en positions 53–66 de la séquence donnée (fin de la ligne 1, positions 53–60 « CTCAGCGG », puis 61–66 « CGAACG ») ; segment 367–383 « CGATGAAGGTCTTCGGA » retrouvé dans la ligne 6 (positions 367–383), et son complémentaire inverse correspond bien à l'amorce L2 du couple B « TCCGAAGACCTTCATCG ». Taille : $383 - 53 + 1 = 331$ pb — le « + 1 » est explicité dans le piège du guidé.
- **Q4** : 0,92 ∈ [0,86 ; 1,47] (acceptabilité du contrôle) ; **Q5** : 3,20 > 2,22 (hors gamme de validité) et 3,20/10 = 0,32 ∈ [0,30 ; 2,22] — les deux intervalles du document 2 ne sont jamais confondus, le piège est signalé dans le guidé.

## Limites de la source (figures non exploitables)

| Question | Document | Limite | Traitement |
|---|---|---|---|
| Q3 | document 1 (schéma métabolique) | schéma image, mais entièrement transcrit dans le texte du sujet (glucose, pyruvates, lactates, NAD⁺/NADH, O₂, CO₂ + H₂O) | répondu sans réserve à partir de la transcription |
| Q8 | document 3a (principe de la PCR) | image non OCRisée | méthode du cycle standard de PCR (dénaturation, hybridation, élongation) et rôle de la température ; la correspondance des lettres A/B/C du schéma au cycle standard est signalée comme hypothèse de lecture dans le corrigé |
| Q11 | document 4b (électrophorégramme à compléter) | schéma image | électrophorégramme décrit en bloc `text` (bandes attendues, sens de migration, électrodes) |
| Q13 | document 5c + consigne de schéma | image et demande de dessin | schéma moléculaire décrit en bloc `text` avec consignes de dessin et légendes |
| Q14 | document 5c (champs observés) | **résultats du MAT illisibles** : le sérotype gagnant ne peut pas être lu sans inventer | analyse des témoins complète ; conclusion formulée sous forme attendue (« le sérotype incriminé est celui dont le puits de la rangée échantillon présente le grand agglutinat blanc »), sans nom de sérotype — aucune invention |

Cette dernière limite est signalée dans les deux corrigés (présentation, Q14 et bilan). **Aucun sérotype n'est avancé** : la relecture a vérifié que ni le sujet ni le document 6 n'en permettent la déduction (le sérogroupe Icterohemorrhagiae du document 6 concerne le vaccin, pas la souche du patient).

## Points de doctrine vérifiés

- **Numérotation et choix** : les seize questions Q1–Q16 sont traitées dans l'ordre du sujet, avec les repères de compétences (Q1*, Q3*, Q8*, Q12* ; Q4**, Q11**, Q13**, Q14** ; Q2***, Q5***, Q7***, Q9*** ; Q6, Q10, Q15, Q16 obligatoires) rappelés dans la présentation des deux corrigés.
- **Forme** : titre, avertissement et signature `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard` conformes à la consigne du lot ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; `### Q<n>` + `#### Solution` partout ; indications graduées avant chaque solution du guidé ; encadrés `[!METHODE]`, `[!PIEGE]` et `[!JURY]` non systématiques, sans citation inventée de rapport.
- **LaTeX** : pas de `\begin{align}`, `\newcommand`, tikz ; formules en blocs `$$…$$` à une relation par ligne ; équation biochimique en `\xrightarrow{\text{LDH}}` (KaTeX) ; pas de caractères de contrôle ; pas de matrices.
- **Figure interdites évitées** : pas de SVG ni d'image ; les schémas nécessaires (Q11, Q13, Q15) sont en blocs ` ```text ` alignés, méthode permise par `docs/CORRIGES.md` à défaut de figure autonome.
- **Tailles** : le guidé dépasse 1,2 fois le brut.

## Défauts connus, non bloquants

1. *(mineur)* Q8 : l'attribution des lettres A/B/C du schéma du document 3a aux trois étapes du cycle standard est déduite du principe de la PCR, non lue sur l'image ; elle correspond à la répartition usuelle des schémas de PCR de ce type d'épreuve.
2. *(mineur)* Q14 : la conclusion sur le sérotype est donnée sous forme conditionnelle, faute de résultats lisibles — un lecteur disposant du sujet imprimé doit y rapporter la souche agglutinée.
3. *(mineur)* Q11 : la position exacte de la bande à 331 pb entre les marqueurs 300 et 500 pb est décrite, la proportionnalité de migration n'est pas traçable précisément en texte.
