# Revue — BEL BL — Arabe 2024

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve BEL BL — Arabe 2024, session 2024.

- **Couverture et contexte** : épreuve écrite d'arabe du concours BEL, filière BL, session 2024 —
  épreuve de langue vivante à option dite « analyse et commentaire de texte en langue étrangère »,
  sujet de 3 pages publié par l'ENS Paris-Saclay (`2024_blses_sujet_analyse_commentaire_arabe.pdf`,
  d'après le registre du corpus `src/bellecopie/corpus/banques_donnees/bel_2024.py`). **Aucun rapport de
  jury écrit n'a été publié pour l'arabe en 2024** (lien de rapport absent du registre) : aucun bloc
  `[!JURY]` ne cite donc de rapport, et aucune citation de rapport n'a été forgée.
- **Limite de la source (bloquante, signalée dans les deux corrigés)** :
  - `data/sources/annales/bel_bl_arabe_2024/sujet.txt` ne contient que **3 octets : trois caractères de
    saut de page**, aucun texte (constaté à la lecture intégrale du fichier).
  - `sujet.pdf` (865 700 octets, 3 pages) est un **scan sans couche de texte** : la lecture de fichiers
    binaires est refusée par les outils de la session, et la session ne disposait que d'outils de
    lecture/écriture de fichiers texte (pas d'OCR, pas de vision du PDF, pas de shell, pas de recherche
    web — les appels correspondants ont été refusés par le callback d'approbation).
  - Conséquence : le **texte arabe**, les **consignes exactes** (durée, extrait à traduire, longueur
    attendue, dictionnaire autorisé, lexique ou notes de bas de page éventuellement fournis) et la
    **numérotation des questions** du sujet n'ont pas pu être lus.
- **Choix retenus à la place** (conformes à la doctrine `docs/CORRIGES.md` et à la règle « n'inventer
  rien ») :
  - structure du corrigé en **trois étapes du travail** de l'épreuve (Q1 comprendre le texte arabe,
    Q2 traduire l'extrait, Q3 analyser et commenter), en `### Q<n>` suivi de `#### Solution`, comme dans
    les corrigés de langues BEL publiés au dépôt (`corrige-brut_bel_bl_version-grecque_2025.md`,
    `corrige-brut_bel_bl_version-latine_2025.md`) ; la numérotation propre du sujet étant illisible,
    cette convention d'étapes est annoncée comme telle dans la présentation des deux corrigés ;
  - chaque étape est traitée **par la méthode**, avec les rappels de cours nécessaires (grammaire arabe :
    racines et wazn, phrase nominale/verbale, iʿrāb, pluriels, temps, pronoms, connecteurs ; méthode de
    version ; méthode du commentaire de texte en LVE) ;
  - **aucune réponse textuelle n'est donnée** : aucune traduction, aucune citation arabe du sujet, aucun
    auteur, thème ou plan inventé — les réponses ne sont pas déductibles d'une source sans texte, et la
    limite est répétée dans le brut, le guidé et cette revue.
- **Vérifications de forme effectuées** :
  - en-têtes exacts : `# BEL BL — Arabe 2024 · Corrigé` (brut) et `# BEL BL — Arabe 2024 · Corrigé guidé`
    (guidé), suivis de `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` puis de
    `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ;
  - sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ;
  - chaque question en `### Q<n>` puis `#### Solution` ; dans le guidé, 3 blocs `> [!INDICATION]`
    gradués (du plus vague au plus précis, aucun ne donne le résultat) placés **avant** chaque
    `#### Solution`, complétés par des blocs `[!METHODE]`, `[!PIEGE]` et un `[!JURY]` (qui se fonde
    seulement sur l'absence de rapport 2024 publiée, sans citation) ; aucun bloc d'indication dans le
    brut ;
  - aucune formule LaTeX utilisée (épreuve de langue) : aucun environnement, macro ou package LaTeX
    interdit, aucun bloc d'affichage mathématique ; les mots arabes sont écrits en texte plein UTF-8,
    jamais dans des maths en ligne ;
  - **aucun caractère de contrôle** dans les trois fichiers (les trois sauts de page présents dans le
    `sujet.txt` source n'ont pas été repris) ;
  - exactement **trois fichiers** écrits dans `data/generated/corriges/_lot/bel_bl_arabe_2024/`
    (`corrige-brut_bel_bl_arabe_2024.md`, `corrige-guide_bel_bl_arabe_2024.md`,
    `revue_bel_bl_arabe_2024.md`) ; **pas de meta.json**, conformément à la consigne de la session.
- **Tailles** : brut ≈ 7,5 Ko, guidé ≈ 15,3 Ko, soit un rapport d'environ **2,05** (exigence : au moins
  1,2).
- **Compteurs** : erreurs majeures : 0 ; erreurs mineures : 0 ; questions du sujet non relues : toutes
  (numérotation illisible) ; étapes du travail traitées par la méthode : 3/3 ; réponses textuelles
  fournies : 0 (impossible sans le texte, et interdit d'inventer).
- **Incertitudes restantes** : durée de l'épreuve, consigne de traduction (extrait désigné ou texte
  entier), longueur attendue du commentaire, dictionnaire autorisé, présence de notes ou d'un lexique
  dans le sujet, auteur et thème du texte de la session 2024, numérotation exacte des questions.
- **Recommandation** : régénérer ce corrigé depuis une **lecture du PDF en vision** (Read sur le PDF,
  par tranches, comme le prévoit `docs/prompts/corriges-lot.md`) ou une **transcription OCR** du sujet
  (Mistral OCR, comme pour les programmes 2021 — voir `docs/PROMPTS-SESSIONS.md`), puis rédiger la
  traduction complète et le commentaire complet. En l'état, ce corrigé vaut comme corrigé de méthode
  pour l'épreuve « analyse et commentaire en arabe » de la BEL BL.
