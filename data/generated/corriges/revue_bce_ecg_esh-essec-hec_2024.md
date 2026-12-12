# Revue — BCE ECG — ESH (ESSEC-HEC) 2024

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

- **Lecture de la source, en entier.** `data/sources/annales/bce_ecg_esh-essec-hec_2024/sujet.txt` (183 octets, 7 lignes) ne contient que la page de garde : « Code sujet : 245 » et « IMPRIMERIE NATIONALE – 24 1161 – D'après documents fournis ». Le dossier contient aussi `sujet.pdf` (412 708 octets), mais ce binaire n'est pas lisible avec les outils de lecture textuelle disponibles (aucune couche texte extraite) : le corps du sujet — intitulé de la dissertation, consignes détaillées, éventuels documents — n'a pas pu être lu.
- **Règle appliquée.** Conformément à la consigne « figures illisibles dans le texte : méthode et réponse déductible, limite signalée dans la revue ; n'invente rien », aucun intitulé, aucune problématique, aucun plan, aucune copie modèle, aucune référence ou donnée chiffrée n'a été fabriqué pour le sujet 245. Les deux corrigés se limitent à ce qui est déductible et attesté, et la limite est répétée dans leur section « Présentation du sujet » et leur « Bilan ».
- **Ce qui est déductible et retenu.** Identité de l'épreuve, attestée par le registre du dépôt (`src/bellecopie/corpus/banques_donnees/bce_archives_2024.py`) : BCE, filière ECG, matière « ESH (ESSEC-HEC) », session 2024, code sujet 245, sujet officiel publié par la banque sous le nom `245.pdf` (concours-bce.com) ; un corrigé officiel de la banque existe sous le même code (« 245 — Eco., socio. et histoire ESSEC.HEC Paris »). Conception de l'épreuve : ESSEC / HEC Paris (consigné dans `docs/BAREME-DISSERTATION.md`). Nature : dissertation unique d'ESH, sans question numérotée. Programme : arrêté 2021, quatre modules (constaté dans `data/sources/programmes/programme_ecg1_esh_2021.md`). Durée usuelle de 4 h (horaire usuel de la banque ; à confirmer sur le PDF).
- **Attentes du jury utilisées.** Aucun rapport de jury 2024 n'est présent localement ; les critères et citations du jury employés dans le guidé ([!JURY]) sont ceux du rapport ESH BCE 2025 de la même épreuve, consignés tels quels dans `docs/BAREME-DISSERTATION.md` (citations exactes : « Problématiser le sujet est le défi majeur de l'épreuve de dissertation pour les candidats. », « La problématique n'est pas le sujet », « le graphique ne prouve rien par lui-même ! », « une problématisation efficace, un plan cohérent et une démonstration qui s'appuie sur des références riches et variées » ; statistiques 2025 : 2 943 candidats, moyenne 10,67, écart type 3,63). Aucune citation de jury n'a été inventée.

| Élément | Problème rencontré | Gravité | Traitement retenu |
|---|---|---|---|
| Intitulé de la dissertation (sujet 245) | illisible dans la source textuelle (page de garde seule ; PDF non extractible) | majeure, bloquante pour une copie modèle | non fabriqué ; méthode complète fournie à la place ; limite signalée dans la présentation, le bilan et la présente revue |
| Consignes détaillées (durée exacte, longueur, documents) | non lisibles ; seule la mention d'imprimerie de garde est lisible | mineure | durée usuelle de 4 h indiquée comme telle, à confirmer sur le PDF ; aucun dossier documentaire annoncé sur la page de garde |
| Rapport de jury de la session 2024 | absent du dossier source | mineure | critères du rapport 2025 de la même épreuve, attribués comme tels |
| Références et exemples du guidé | risque d'attribution au sujet 245 | mineure | tableau de références sûres (auteur, titre, date exacts) présenté comme mobilisable « selon l'intitulé lu », aucune n'étant attribuée au sujet |

- **Erreurs trouvées et corrections apportées.** Il n'y a pas de copie source à relire (épreuve rédactionnelle sans copie IA fournie) ; aucune erreur de calcul ou de question à corriger. La seule « correction » est l'explicitation de la limite : les corrigés ne prétendent pas contenir le corrigé du sujet 245, mais la méthode de l'épreuve et ce qui en est déductible.
- **Incertitudes restantes.** L'intitulé exact du sujet 245 ; la présence éventuelle d'un dossier documentaire (la mention « D'après documents fournis » est la mention d'imprimerie standard, pas l'annonce d'un dossier) ; la durée et les consignes exactes ; d'éventuelles annexes ou figures.
- **Recommandation.** Faire lire le PDF `245.pdf` (corps en image) par OCR avant toute production d'une copie modèle attribuée au sujet 245 ; ne publier aucune dissertation présentée comme le corrigé du sujet 245 sans cette lecture. Les fichiers produits ici (brut, guidé) restent utilisables comme méthode de l'épreuve ESH de la BCE.

erreurs_majeures : 0
erreurs_mineures : 0
questions_non_traitees_source : 0
limite_source_majeure : 1 (intitulé du sujet 245 non lisible dans la source textuelle ; aucun contenu inventé en conséquence)
