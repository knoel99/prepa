# Revue du corrigé — BTS Audiovisuel, montage et postproduction, U3, session 2017

## Périmètre de la relecture

Les deux versions ont été rédigées à partir du sujet MVPTESM. La relecture porte sur ces textes et sur leur concordance avec les 35 pages de l’épreuve. Les exemples publiés servent uniquement de modèles de présentation. Aucun rapport de jury ni corrigé officiel n’est invoqué.

| Copie | Questions du sujet | Repères des corrigés | Nombre |
|---|---|---|---:|
| Technologie des équipements et supports | 1.1.1 à 1.2.6, 2.1.1 à 2.2.6, 3.1.1 à 3.2.4 | Q1 à Q35 | 35 |
| Physique | 1.1.1 à 1.2.2, 2.1 à 2.3, 3.1 à 3.3, 4.1.1 à 4.1.8, 5.1 à 5.7 | Q36 à Q63 | 28 |

La numérotation continue distingue les deux questions 1.1.1 et les autres numéros réemployés en physique. Chaque question garde aussi sa référence imprimée. **Les 63 questions sont traitées dans les deux versions.**

## Lisibilité des documents

La lecture intégrale de `sujet.txt` a fait apparaître plusieurs pertes d’information. Les vérifications ont été faites sur `sujet.pdf` dans le même dossier d’annales.

| Emplacement | Limite de l’extraction | Traitement |
|---|---|---|
| Pages 3 et 4, annexes 1 à 16 | Les schémas et la plupart des tableaux ont disparu. Certains titres et quelques paragraphes subsistent. | Lecture des pages 17 à 28 du PDF, y compris les notes de bas de page, le tableau des flux, les deux captures d’adressage et les restrictions de qualification Avid. |
| Pages 10, 11 et 35, Q36 à Q40 | Les chiffres des primaires sont disposés verticalement dans le texte et le quadrillage CIE est perdu. | Les coordonnées proviennent de la page 10. Le pas de 0,05 se lit sur le document réponse 1. Le tableau donne les déplacements exacts en carreaux. Le dessin en caractères ne représente que le triangle et les points, avec une précision graphique limitée. |
| Pages 12 à 14 et annexes 17 à 21 | La relation de conjugaison est tronquée page 13. Les tableaux de luminance, de puissance, de focale et de canaux DMX sont absents du texte. | Relecture des figures originales et des pages 29 à 33. Le schéma donne 7 m jusqu’aux écrans et 1,8 m entre la présentatrice et les écrans, ce qui confirme la distance objet de 5,2 m. |
| Page 15 et annexe 22 | La disposition des voies et la ligne de sensibilité de l’enceinte manquent dans le texte extrait. | Vérification sur le cercle d’écoute et la fiche Genelec, page 34. La sensibilité est donnée pour une enceinte à 1 m. |

## Réserves et décisions de correction

La gravité ci-dessous indique l’incidence sur la réponse si l’on omet la réserve.

| Questions | Nature et gravité | Décision retenue |
|---|---|---|
| Q2 | Donnée absente, majeure pour le relevé | L’annexe 2 indique un MOS de type 2/3 de pouce pour l’AG-HPX610 sans préciser son nombre de pixels. Le format de sortie ne permet pas de le déduire. La comparaison à 2 073 600 pixels se fait par capteur pour l’AJ. |
| Q3, Q4 et Q7 | Modes de mesure différents, majeure | Le renvoi 3 de l’annexe 2 rattache F13 et 59 dB au mode LOW LIGHT. Le couple F10 en NORMAL et F13 en HIGH SENS concerne l’AJ. La sensibilité de l’AG en NORMAL demeure inconnue. Le choix de l’AJ privilégie les variations d’éclairage et les performances d’image. L’AG garde un avantage de portage. |
| Q8 à Q11 | Périmètre du débit, majeure | La meilleure option de l’annexe 3 pour quatre voies est le 48 kHz sur 24 bits. Avec le son, le facteur de transfert des P2 E et F est 11,47. La seule vidéo donne 12. Les 50 211 840 000 octets calculés sont un volume utile. L’indication approximative de 64 minutes sur 64 Go ne permet pas de ventiler l’écart entre encapsulation, capacité disponible et autres surcharges. |
| Q12 | Définition du débit net, majeure | Les 50 trames forment 25 images complètes par seconde. La référence demandée porte sur les pixels actifs, soit 1 036,8 Mbit/s. Le guide distingue les 1 485 Mbit/s issus des fréquences d’échantillonnage de la ligne complète. Les facteurs du SHQ et de l’AVC-Intra 100 utilisent la même référence active, hors audio. |
| Q14 à Q20 | Unités et arrondis, mineure pour la durée | La ligne 1080i 50 de l’annexe 6 donne 14 Mo/s avec provision audio et 50 Go/h. Le calcul horaire donne 2 560 h sur 128 To utiles en miroir. En repartant de 14 Mo/s, on obtient environ 2 540 h. Les deux arrondis satisfont les 1 500 h demandées. |
| Q22 à Q26 | Confusion possible entre exemples réseau, majeure | Le masque /26 de l’annexe 10 offre 62 adresses utilisables, dont 51 figurent dans chaque bloc d’affectation. Les serveurs NTP sont hors sous-réseaux. L’annexe 11 et l’inventaire conduisent à 17 adresses par châssis et par côté, puis 207 interfaces et 100 adresses de réserve par VLAN. Le nouveau masque /23 est justifié indépendamment du premier exemple. |
| Q28 à Q35 | Portée de la qualification, majeure | La référence du Xeon est validée en configuration double processeur. Le maximum de 1 To concerne la plateforme HP. L’annexe 16 réserve le double 10 Gbit/s aux autres modèles indiqués. Le choix de Windows 8.1 Pro 64 bits pour Media Composer 8.2.0 résulte du croisement des annexes 12, 13 et 15. |
| Q40 à Q42 | Unités photométriques et arrondis, mineure | Les commandes de la page 12 redonnent des coordonnées proches de M et une luminance d’environ 414 cd/m². La réflectance de la feuille n’est pas fournie. Aucune valeur d’éclairement en lux n’est déduite de cette seule luminance. |
| Q43 à Q45 | Modèle électrique, majeure | Les puissances actives maximales totalisent 15,87 kW. Le produit de 230 V par 16 A donne 3 680 VA. Cinq départs constituent un minimum théorique sous les hypothèses indiquées. Les facteurs de puissance et la répartition réelle des charges ne sont pas tous spécifiés. |
| Q52 à Q56 | Convention de quantification, mineure pour la perception | Le tableau du mode 1 fait correspondre les codes 0 et 255 aux deux bornes physiques. Sur une réponse linéaire, le code 128 donne 501,96 lx. La convention de 256 intervalles donne 500 lx. Le guide explicite la différence et la comparaison des pas au seuil de 25 lx. |
| Q60 à Q63 | Référence acoustique et sommation, majeure | Le calcul à +4 dBu suppose un fonctionnement linéaire. Après réglage, on repart de 86 dB SPL à 1 m. La sommation énergétique des cinq voies suppose des signaux non corrélés et exclut le canal LFE. Les 85,03 dB SPL correspondent à la cible arrondie au décibel. |

## Contrôles des fichiers

- Les deux séries de 63 solutions suivent les repères de l’énoncé dans l’ordre. Le guide contient 72 indications et reprend toutes les réponses du brut.
- Les calculs de débit, de capacité, de sous-réseaux, de colorimétrie, de puissance, d’optique, de quantification et de niveau acoustique ont été refaits séparément.
- Les indices accentués ont été placés en mode texte pour le rendu mathématique. Les expressions des deux fichiers ont été vérifiées avec KaTeX en mode strict. Chaque bloc comporte une seule relation.
- Le contrôle de forme a porté directement sur les Markdown, sans création de métadonnées. Le document réponse est traité dans les deux solutions de Q39, sans fichier graphique supplémentaire.
