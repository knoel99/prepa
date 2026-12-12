# Revue du corrigé — Informatique commune 2022

**Périmètre.** Les deux versions traitent Q1 à Q29 à partir du texte fourni. Aucun rapport de jury ni aucune copie antérieure à corriger n’ont été fournis.

**Figures et annexes.** Les dessins des trajectoires des figures 1, 3 et 4 ne sont pas restitués intégralement par l’extraction. Les listes d’instructions, la convention de signe des angles et le code de `cc` suffisent pour les questions de géométrie. Le schéma local de Q11 illustre cette convention, sans prétendre reproduire la figure 3. Les colonnes et les clés de la figure 6 sont décrites dans le texte. **Aucune question n’est bloquée par une figure manquante.**

**Conventions et points vérifiés.**

- **Q4 à Q6.** La lecture principale détecte un demi-tour après réduction des blocs de rotations ; le test littéral de deux instructions égales est aussi donné pour les écritures non minimales. La fermeture porte sur la position et sur le cap. Q6 applique strictement les critères énoncés : la liste vide les vérifie formellement ; exiger en plus une longueur non nulle demanderait un test supplémentaire.
- **Q8, Q11, Q12.** Zéro appartient à l’intervalle d’angles annoncé. Un arc d’angle nul ne produit aucun déplacement. Le premier indice de l’écran est bien la colonne. Pour une dimension paire, le code choisit l’un des pixels centraux.
- **Q20 à Q23.** Le freinage utilise `FMAX < 0`. Une vitesse de sortie non atteignable par accélération n’est pas confondue avec un plafond impossible à respecter par freinage. Pour Q22, l’énoncé ne prescrit pas de retour en cas de parcours impossible ; le code signale par `ValueError` une vitesse initiale incompatible ou un arc de longueur positive à parcourir à vitesse nulle.
- **Q26.** L’effectif annoncé est une estimation fondée sur les ordres de grandeur de l’énoncé et non une mesure du contenu de la base.
- **Q29.** Deux anomalies du SQL transcrit sont explicitées : `ci_id` ambigu dans la sous-requête et `to_tmps` inconnu dans la dernière jointure. L’absence de résultat exécutable en l’état et le résultat visé après correction sont distingués.

**Compteurs du corrigé** (les anomalies signalées dans l’énoncé ne sont pas des erreurs de la copie) :

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0
