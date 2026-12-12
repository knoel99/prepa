# BTS Environnement nucléaire — sous e42 bts environnement nucleaire juin 2015 · Revue

## Périmètre

Rédaction originale à partir de l’intégralité de `sujet.txt`, session 2015, code ENE4JCT. Les figures ont été relues dans `sujet.pdf`, les deux fichiers appartenant au même dossier d’annales. La présente revue porte sur les deux corrigés. Aucune copie candidate ni aucun rapport de jury n’a servi de référence.

Les **21 questions** se répartissent en 7 questions de manutention, 4 de motorisation, 6 de détection et 4 d’automatisme et d’hydraulique. Les deux versions suivent la numérotation du sujet. Les réponses destinées aux documents DR1 à DR5 sont intégrées aux solutions.

## Figures et données vérifiées

L’extraction texte perd la plupart des dessins et des colonnes de catalogue. Les valeurs suivantes sont lisibles dans les planches du PDF local.

- **Q1.4 à Q1.7, DT1 et DR1.** Les directions des efforts et l’échelle du tracé figurent page 20. À l’échelle de 10 mm pour 2 500 N, le vecteur du demi-poids mesure 64 mm et chaque vecteur de traction mesure 34,4 mm. La tension de 8,59 kN conduit à une capacité minimale par brin de 2 578 kg avec le coefficient 3. Page 11, le stock confirme quatre sangles jaunes de 1 000 mm, référence 4821, code C. Le tableau distinct des manilles donne 5220, code F, pour 3 250 kg.
- **Q2.1, DT2 et DT3.** L’éclaté situe le motoréducteur 015220 et les deux pignons. La nomenclature donne la désignation complète, Z21 pour la roue 013240 et Z41 pour la roue 013240 01. La figure de la page 6 confirme les dentures.
- **Q3.2.1 à Q3.3.3, DT4 à DT7, DR2 et DR3.** La plage 37 à 50 A du GV3P50 inclut 44 A. La phase 3L1 traverse C1. Les bornes 1 et 3 alimentent C1 et les bornes 7 et 9 portent la tension de mesure vers IC et son commun. La lecture croisée des trois lignes de réglage de DR2 donne ON, OFF, ON, OFF, ON.
- **Q4.1.1 et Q4.1.2, DT8 et DR4.** La géométrie de DR4 confirme le passage direct de 21 à 24 et le retour direct de 202 à 200. La flèche devant `def_dnd` indique un comptage sur front montant. Le compteur C1 et le module de courant C1 sont deux objets distincts.
- **Q4.2.1 et Q4.2.2, DT9 et DR5.** Les repères cerclés, illisibles dans le texte extrait, sont nets sur le schéma. Le distributeur porte le numéro 4 et le vérin le numéro 1. Les sept positions de la nomenclature sont renseignées. Le renvoi à la page 25/25 en Q4.2.1 est une coquille mineure. DR5 figure page 24/24.

## Écarts et limites d’interprétation

**Q2.1 à Q2.3 — Données de calcul et données de catalogue.** Confondre les deux jeux de données modifierait les couples. La désignation de DT2 porte 22 kW. Pour Q2.2, le renvoi à Q2.1 impose 22,2 kW et 1 400 tr/min. Avec le rendement de 0,94, on obtient 151,4 N·m au moteur et 11,54 kN·m en sortie du réducteur. Q2.3 fixe ensuite le couple de la roue menée à 22 000 N·m. C’est cette valeur qui sert au calcul de l’effort en M.

**Q2.4 — Longueur de coupe.** La présentation générale indique 50 mm pour l’épaisseur des couteaux. Sur DT2, le détail A porte une cote de 40 mm, tandis que la surface explicitement désignée mesure 49 mm sur 5,5 mm. La vue de côté et la nomenclature confirment les 49 mm retenus. La hauteur de 5,5 mm caractérise la dent. L’épaisseur de tôle reste l’inconnue. La borne stricte vaut environ 3,201 mm pour 49 mm de coupe et 3,922 mm pour 40 mm de coupe. L’écart influe sur la valeur décimale. Les deux lectures conduisent à 3 mm au maximum pour des épaisseurs entières.

**Q3.1 — Courant contradictoire.** Le dessin de raccordement DR3 porte 41 A près du moteur. Les documents demandés à cette question sont DT4 et DT6. À 400 V, la ligne 22 kW, 144 N·m de DT4 donne 44 A. Le contrôle à partir du rendement et du facteur de puissance donne environ 44,2 A. Le réglage de D1 et l’abscisse sur DR2 sont donc établis à partir de 44 A.

**Q3.2.2 — Précision graphique.** Le rapport 54/44 place le point vers 1,23 sur la branche thermique à chaud. La pente et l’épaisseur du trait limitent la lecture à un ordre de grandeur, autour d’un quart d’heure entre les graduations 10 et 20 minutes. La conclusion est indépendante de cette imprécision face aux 0,8 s du cahier des charges.

**Q4.1 — Choix de transcription.** Les réceptivités proposées emploient M2 et M3 pour les états de rotation décrits dans DT8, Q2 et Q1 pour les ordres correspondants. Le texte prévoit un arrêt après la marche arrière. Aucune durée supplémentaire ne figure sur DR4. La reprise en avant est décrite après cessation de l’ordre arrière. Pour Gsd_dd, le test de compteur non nul évite une boucle de remise à zéro permanente. Le délai maximal de deux minutes est compté depuis l’activation de 202, appui à l’échéance compris.

**Q4.2 — Portée du schéma.** Le repère 6 est interprété comme une prise de contrôle de pression à clapet d’après son implantation en dérivation sur le refoulement. Le repère 7 englobe la centrale. Le maintien du vérin en position se déduit des deux voies de travail obturées au centre du distributeur, dans le modèle sans fuite. Le schéma ne quantifie aucune dérive réelle.
