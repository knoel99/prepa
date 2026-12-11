# Revue — Bac technologique STI2D — 4 - Culture de végétaux et élevage en aquaponie - EE 2024

## Périmètre de la relecture

Rédaction originale à partir de l’oral de contrôle 2024-01-EE. Les dix pages de l’extraction texte ont été lues, dossier technique et ressource compris. Le PDF du même sujet, présent dans le dépôt, a servi à rétablir les informations graphiques précisées ci-dessous. Les deux corrigés traitent les dix questions, dans l’ordre du sujet.

## Limites de l’extraction et contrôle des figures

| Question | Limite du texte et vérification dans le PDF local |
|---|---|
| Q1 | Les avantages figurent dans le texte du DTR1. La figure 2 montre la circulation de l’eau et la transformation de l’ammoniaque en nitrites puis en nitrates, assimilés par les plantes. |
| Q2 et Q3 | La masse visée de 70 kg par bassin est explicite dans la mise en situation. La figure 3 du DTR2, absente du texte, confirme cette cible et fournit la limite de flèche $L/500$. La figure 4 repère les deux poutres, et la figure 5 confirme que les 0,01491 m cités dans le texte correspondent à la flèche maximale simulée. |
| Q4 | L’extraction conserve la convention des capteurs et leur classement par niveau. La figure 3 fournit les seuils exacts de commande. La figure 7 permet de vérifier les six combinaisons réalisables avec un niveau d’eau horizontal. |
| Q5 | Le masque /24 figure dans le texte. Les adresses 192.168.65.10/24 et 192.168.65.11/24 et le raccordement au même commutateur ont été relevés sur la figure 8. |
| Q6 | Le texte indique l’ordre des blocs. Le PDF confirme que les flèches 1, 2 et 3 sont orientées de l’alimentation vers le moteur, de l’arbre moteur vers la pompe et de la pompe vers l’eau. |
| Q7 | Le débit minimal de deux volumes par heure apparaît sur la figure 3. La figure 9 du DTR8 permet de rattacher les cotes de 1,20 m et 0,70 m au dénivelé de refoulement. Leur position manque dans le texte. |
| Q8 | L’extraction restitue les axes de l’abaque. La comparaison des courbes a été faite sur la figure 10 à 10 mCE. Le débit d’environ 150 L/min pour TOP5 est une lecture graphique approchée. |

## Points de contrôle

- **Q3.** Le calcul donne 16 mm admissibles. La simulation donne 14,91 mm, soit 1,09 mm sous le seuil. La conclusion porte sur le critère de flèche pour le cas de charge étudié.
- **Q4.** L’arrêt est demandé au passage sous 3/4. À la hauteur exacte du capteur cf2, celui-ci vaut encore 1. Les équations avec les cinq capteurs ont été vérifiées sur les six lignes de la table. Le modèle porte sur les états associés aux niveaux d’eau décrits.
- **Q7 à Q9.** Le débit minimal est de 8 m³/h, soit environ 133,3 L/min. Le calcul donne 9,90 mCE, puis le choix graphique se fait à 10 mCE comme demandé. La puissance hydraulique est calculée avec le point de fonctionnement donné en Q9, soit 150 L/min sous 10 mCE. Les rendements de 40 % et de 85 % conduisent à environ 721 W absorbés, à partir de 245,25 W utiles.
- **Q10.** La densité de 17,5 kg/m³ est vérifiée pour les 4 m³ de la Q7. La condition de 3,5 m³ au plus bas niveau est explicitée dans les deux versions. Le DTR6 repère le seuil 3/4 en hauteur et le dossier ne chiffre pas le volume d’eau restant lorsque ce seuil déclenche l’arrêt.
