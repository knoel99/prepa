# Revue — Mines-Ponts MPI — Informatique 1 2023

**Périmètre.** Corrigé original établi à partir du texte fourni. Les 32 questions sont traitées dans chacune des deux versions. Aucun rapport de jury ni aucune copie IA antérieure n'ont été fournis ; les indications de méthode et de gestion du temps ne sont pas attribuées au jury.

**Figures et annexe.** Le tableau de la figure 1 et les règles de la figure 2 sont lisibles. La disposition graphique de la figure 3 est partiellement perdue à l'extraction, mais aucune réponse ne dépend de la lecture d'une arête ou d'une étiquette particulière : la perfection des arbres et l'ordre préfixe gauche-droite sont explicitement définis. Aucune question n'est laissée en suspens faute de figure.

**Points de vigilance et décisions de rédaction :**

- **Q3 :** pour l'entier nul, la définition par le *plus petit indice* donne 0, même s'il n'existe pas de chiffre non nul.
- **Q5 à Q10 :** pour une transcription en C standard, `enum { N = 8 };` remplace utilement le `const int` global comme borne du tableau membre. L'arithmétique et le coût des décalages sont ceux du modèle du sujet.
- **Q7 et capacité :** la figure 2 nécessite la condition $m<M_N$ ou un traitement du débordement. En revanche, le cardinal d'une liste déjà formée peut bien être **égal** à $M_N$ ; la borne générale est large, malgré la mention « inférieur à » dans l'introduction de la partie III.
- **Q14–Q15 :** l'arbre vide est accepté exactement à la hauteur $-1$. Le test refuse une branche trop profonde sans parcourir le reste de cette branche ; la borne dépend ainsi de la hauteur demandée.
- **Q25 et Q27 :** il y a une incompatibilité réelle entre les prototypes par valeur et l'effet demandé sur `extra` et `hauteur_e`. Elle est signalée avant de donner les opérations réalisables sur `lg *`. Q24, qui écrit dans un nœud pointé, ne nécessite pas cette correction.
- **Q29–Q30 :** le gain en pire cas pour le dépilement repose sur la maintenance du successeur du premier rang occupé. Le gain par doublement d'un tableau, lui, est seulement amorti ; `realloc` ne garantit pas la conservation de l'adresse.
- **Q31–Q32 :** le contre-exemple porte sur le modèle d'entrelacement annoncé et viole un invariant structurel final. La solution synchronisée utilise la sémantique usuelle des sémaphores à jetons, avec réservation avant la prise du mutex.

**Compteurs de revue des corrigés** — les réserves sur l'énoncé ci-dessus ne sont pas comptées comme des erreurs des solutions.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
