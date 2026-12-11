# Bac technologique STI2D — remplacement Bac Spécialité 2I2D/STI2D SIN 2026 - Métropole, Réunion et Mayotte - Grand Paris Express 2026 · Revue

## Périmètre

Relecture des deux corrigés rédigés à partir du sujet `26-2D2IDSINME3`. Les 39 questions ont été confrontées à l’extraction intégrale `sujet.txt` et, pour les documents illustrés, aux pages numérotées du `sujet.pdf` présents dans le dépôt. La revue porte sur cette rédaction originale. Le dossier local contient l’énoncé et ses annexes.

## Données graphiques absentes du texte extrait

La lecture du PDF local a permis de renseigner les cases et de justifier les résultats suivants. La pagination est celle imprimée dans le sujet.

| Questions | Document lu dans le PDF | Données exploitées |
| --- | --- | --- |
| Q1.4 | DT3, p. 14/32 | Pour Arcueil-Cachan – Pont de Sèvres, 50 min sans la ligne et 10 min 45 s avec elle. |
| Q2.2, Q2.4 à Q2.6 | DT7, p. 17/32 | Décarbonatation à 60 %, combustion à 40 %, leviers associés et facteur de 461 kg CO₂e/t pour le CEM III/A, contre 866 pour le CEM I. |
| Q3.4 à Q3.7 | Graphique du cycle, p. 9/32, et DR3, p. 20/32 | Priorité de l’ouverture des portes, heures des changements de niveau et cumul des plages. Les puissances du DR4, p. 21/32, sont lisibles dans le texte. |
| Q4.1, Q4.2 et Q4.4 | DR5, p. 22/32, et DT8, p. 18/32 | Cinq fonctions et cinq liaisons repérées. Temps de 30 s sur le tronçon du rez-de-chaussée au niveau −1. |
| QA.1 à QA.5 | DTS1, p. 28/32, et DRS1, p. 30/32 | Champs sur un octet, codes d’itinéraire, exemple de décodage et valeurs déjà inscrites dans la trame à compléter. |
| QB.1 à QB.5 | DRS2, p. 31/32 | Adresses, longueurs de préfixes et équipements à adresser. L’incohérence entre deux adresses subsiste dans le PDF. |
| QC.1 | DRS3, p. 32/32 | Nom du paramètre, noms des trois images et opérateurs de comparaison du gabarit. |

## Écarts de l’énoncé et traitements retenus

| Questions | Nature et portée | Traitement dans les corrigés |
| --- | --- | --- |
| Q2.6 | Hypothèse de périmètre. Les 46,8 % calculés au DR1 concernent le ciment, alors que l’exigence d’au moins 40 % vise le béton. | Le calcul du béton pondère la réduction par les 98 % d’empreinte attribués au ciment dans le DT6. Le résultat, environ 45,8 %, suppose un dosage identique et une empreinte identique des autres constituants. La conclusion porte sur les parois moulées. |
| Q3.2 à Q3.7 | Écart numérique. Le DR2 conduit à 2 178 W hors seuils. L’énoncé fixe 2 150 W à partir de Q3.3, valeur reprise dans le DR4. | La valeur de 2 178 W est conservée pour le DR2. Le bilan à puissance constante et celui du cycle circadien utilisent tous deux 2 150 W comme pleine puissance. |
| Q3.4 à Q3.7 | Domaine du DR3 et limite du modèle. L’algorigramme traite les horaires de service. Les durées des ouvertures de portes, qui imposent ponctuellement le niveau 3, sont absentes. | Le DR3 est complété sur ses branches horaires et le calcul d’énergie intègre les plateaux du profil fourni. L’économie de 21,3 % est celle de ce profil. Les ouvertures peuvent la diminuer. |
| QA.1 et QA.2 | Renvoi erroné dans le texte. Les deux questions citent DTS2, qui compare les technologies, tandis que leurs repères latéraux indiquent DTS1. | Les champs et leurs valeurs sont lus dans la trame du DTS1. La borne de 255 est la capacité de représentation de l’octet d’effectif. |
| QA.5 et QA.6 | Données de transmission théoriques. Le débit et la portée du DTS2 sont des données de comparaison. Les latences de traitement et de protocole ne sont pas précisées. | Le délai calculé est celui de l’émission de 104 bits à 5,5 kbit/s. La comparaison de portée et de délai vaut dans le modèle fourni par l’épreuve. |
| QB.4 et QB.5 | Incohérence de préfixe, déterminante pour une réponse numérique. Le routeur porte `172.116.50.225/27`, le comptage `172.16.50.254/27`. En outre, QB.4 cite le comptage déjà renseigné, tandis que le second blanc du DRS2 est celui du système sonore. | Le sous-réseau est reconstruit d’après l’adresse du comptage qui sert de référence à QB.5. Le deuxième octet du routeur est supposé être `16`. Les deux cases du DRS2 reçoivent des exemples d’adresses libres et la réponse rappelle l’adresse donnée du comptage. Le nombre de 26 ajouts dépend de cette affectation commune. |
| QC.1 | Bornes et syntaxe du DRS3. Le texte inclut 100 dans l’orange. Le gabarit impose `<` pour la borne supérieure orange et affiche une parenthèse ouvrante surnuméraire dans le deuxième test. | Le seuil strict est fixé à 101 pour un effectif entier. Le bloc JavaScript fourni équilibre les parenthèses et conserve les trois noms d’images. |
| QC.2 | Renvoi à un DRS4 absent de l’énoncé et du PDF. | Le texte de la p. 27/32 et le DRS3 suffisent. Tout entier de 50 à 100 inclus, par exemple 75, satisfait la consigne. |

## Points contrôlés

- Les 26 questions de la partie commune et les 13 questions de la partie spécifique figurent dans les deux versions, dans l’ordre du sujet.
- Les comptes du DR1, du DR2 et du DR4, les intervalles horaires et la trame du DRS1 ont été recalculés. Les valeurs déjà renseignées dans les documents-réponses sont préservées.
- Les deux préfixes `/25` et le bloc `/27` ont été recalculés à partir des adresses du DRS2. Les seuils du JavaScript ont été vérifiés sur les cas 49, 50, 100 et 101.
