# ENS MP — Informatique 2009 · Revue

## Sources et périmètre

Le fichier sujet.txt a été lu intégralement. Il contient sept caractères de saut de page et aucun énoncé exploitable. Les sept pages du sujet.pdf fourni dans le même dossier ont donc été lues sur le scan, y compris les préliminaires et la note historique. L'encadré de MinimalSuivant est lisible dans le scan. Aucune figure du sujet ne laisse de donnée indéterminée. Les automates de Q2.4 et Q2.5 sont spécifiés par des tables de transitions complètes qui donnent l'état initial et les états finaux.

La revue compare les deux versions, rédigées à partir du sujet, à ce scan. Le dossier local de l'épreuve ne contient pas de rapport de jury. La vérification s'appuie sur les consignes de l'énoncé et sur les notions du programme de l'option informatique MP.

## Points vérifiés et précisions apportées

| Questions | Point de contrôle | Traitement |
| --- | --- | --- |
| Q1.1 à Q1.5 | Ordre en présence d'un préfixe, rotations égales et décompte exact | L'égalité avec une rotation exclut la minimalité. Les deux tests visitent toutes les coupures, ce qui rend les pires cas exacts atteignables simultanément sur un mot constant. |
| Q1.7 à Q1.10 | Cas des préfixes, doublons et ordre de sortie | La preuve de concaténation distingue le cas du préfixe propre. L'arbre de préfixes marque une seule fois chaque mot. La liste binaire et les bornes de dénombrement sont justifiées séparément. |
| Q1.11 à Q1.12 | Terminaison et absence de mot intermédiaire | La première case vaut toujours a. Le successeur est minimal par comparaison avec les queues du prolongement périodique. Un candidat entre le mot initial et le tableau périodique possède une fin plus petite. |
| Q1.13 à Q1.14 | Coût des copies et unicité | Les fusions expliquent le coût quadratique pour un alphabet d'au moins deux lettres. Le cas unaire est linéaire. Le dernier facteur est caractérisé par le plus petit suffixe non vide, lequel peut être le mot entier. |
| Q2.2 à Q2.6 | Indices à partir de zéro, écritures binaires et débordement | Le raccord de l'alternance est traité au premier rang. Les deux automates tiennent compte du mot vide et de la position du bit de poids fort. Le masque fonctionne aussi quand le premier 0 dépasse la largeur autorisée ou occupe la dernière position disponible. |
| Q2.8 à Q2.12 | Sens de rotation, similitude et intersections | La seconde portion est obtenue en partant de la première parcourue en sens inverse. La preuve des contacts exclut les répétitions orientées par descente, puis traite les répétitions en sens contraire et les intérieurs d'arêtes du quadrillage. |

Aucun défaut bloquant ou majeur ne subsiste à la relecture. Les cas limites et les choix de représentation ci-dessus sont explicités dans les solutions.

## Vérification locale

Les tests sur les mots binaires de longueur au plus neuf ont confronté le test par les fins au test par les rotations, puis vérifié l'énumération, le successeur et la factorisation. La construction des repliages a permis de confronter les deux automates et le calcul par masques à la suite de référence. Les identités géométriques et les propriétés de contact ont été contrôlées sur un préfixe de 16 383 arêtes, en complément des preuves générales.

Les 26 questions suivent la numérotation du scan dans les deux versions. Le guidé compte 44 indications et représente 1,68 fois la longueur du brut en caractères, après arrondi. Les signatures, les sections obligatoires, l'encodage et l'unicité de la relation dans chaque bloc mathématique ont été contrôlés.
