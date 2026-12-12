# Revue — Bac technologique STI2D — Bac STI2D SIN 2024 - Parc photovoltaïque flottant 2024

## Périmètre de la relecture

Les deux corrigés ont été rédigés à partir du sujet 24-2D2IDSINME3, session du 12 septembre 2024. L’énoncé texte a été lu jusqu’au DRS6. Les schémas, courbes et tableaux qui y sont absents ou incomplets ont été consultés dans le PDF local. La relecture a porté sur les réponses rédigées pour ce lot et leur concordance avec le sujet, en l’absence de corrigé officiel dans le dossier source. [Énoncé texte](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-sin-2024---parc-photovoltaique-flottant_2024/sujet.txt) · [PDF du sujet](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-sin-2024---parc-photovoltaique-flottant_2024/sujet.pdf)

Les 49 questions sont couvertes dans l’ordre, dont 28 dans la partie commune et 21 dans la partie spécifique. Les consignes de tracé sont traitées par des sens de liaison, des points à placer, des niveaux logiques ou du pseudo-code, suivant le document réponse à compléter. Les pages indiquées ci-dessous sont les numéros imprimés sur le sujet.

## Données rétablies à partir du PDF

| Questions | Document peu ou pas restitué par le texte | Données ou lecture utilisées |
|---|---|---|
| Q1.3, Q1.6, Q2.1, Q2.2 et Q2.5 | DT3 à DT5, p. 13–14 | Recouvrement strictement inférieur à 50 %, réduction de 12 t/an visée, seuil de 13 MWc à 25 ans, garantie minimale de 92,0 %, panneau de 425 Wc à cellules monocristallines. |
| Q2.3 et Q2.4 | DT6 et DR4, p. 15 et 22 | Liaisons entre panneaux, onduleur, transformateur, poste et réseau. Le DR4 confirme le branchement des auxiliaires depuis le poste de livraison. |
| Q3.1, Q3.2 et Q3.4 | DT9, DT10, DR7 et figure 5, p. 8, 16–17 et 24 | Appuis des deux centrales alternatives, deux ouvertures du type $S_1$ et quatre du type $S_2$ dans le DT10, ouverture du flotteur décomposée en rectangle et deux demi-disques. |
| Q4.1 à Q4.5 | DT11 à DT13, p. 18–19 | Rafale de 33,7 m·s⁻¹, lecture d’environ 210 kN sur la courbe et capacité en tension de 47,3 kN pour le L5K-200 à 6 404 N·m. |
| QA.1 à QA.4 et QB.1 | DTS1, DTS2a et DRS1–2, p. 32–33 et 37 | Sortie analogique 4–20 mA de 0 à 1 600 W·m⁻², sortie numérique Modbus RTU, repérage des conducteurs du bus et câblage en parallèle des alimentations. La graduation de 2 000 W·m⁻² du DRS1 prolonge l’axe au-delà de la plage analogique documentée. |
| QC.1 et QC.2 | DTS3–4 et DRS5–6, p. 34–35 et 38–39 | Lecture du sommet de chaque courbe puissance-tension. Valeurs arrondies au vu du graphique et modélisation de la relation $P_a$–$E$ par une proportionnalité. Les trois champs d’algorithme ont été contrôlés sur l’organigramme. |
| QD.1 et QD.2 | Carte d’implantation et DTS5, p. 30 et 36 | Demi-diamètres horizontaux mesurés par rapport à la barre imprimée de 500 m. La lecture donne environ 530 m et 800 m. Les valeurs de portée du tableau conduisent à l’objectif thermique de 50 mm (détection d’un humain à 1 471 m et reconnaissance d’un véhicule à 980 m). |

## Incohérences et choix de correction

- **Q1.2, unité et arrondi du DR1.** Le DR1 affiche 417,56 avec une unité par MWh sur la ligne déjà renseignée. La multiplication donne 417,56715 t de CO₂ éq par an pour le gaz. Les deux versions additionnent les masses annuelles avant l’arrondi. La réduction de 572,22 t de CO₂ éq/an correspond à la substitution du mix du DT1 par une production solaire de même énergie, selon les facteurs de ce document.
- **Q1.5, sens de la notation.** Le 0 attribué aux deux parcs pour la faune et la flore traduit l’absence d’avantage comparatif établi par le DR3. Les deux implantations engendrent des nuisances décrites comme limitées et des mesures compensatoires sont prévues.
- **Q2.1 et Q2.2, puissance de référence.** L’annonce du client est de 13 MWc. La multiplication du nombre de panneaux par la puissance de la référence imposée donne 14,45 MWc, valeur sur laquelle s’applique la garantie à 25 ans. Les 13 MWc servent de seuil de conformité au DT3.
- **Q2.5, signe de l’azimut.** L’énoncé donne 15° et le DT8 précise une orientation à l’est du sud. Les corrigés indiquent la valeur angulaire demandée et rendent explicite le signe à saisir dans une convention positive vers l’ouest.
- **Q2.6, total du DT8.** Le total imprimé de la colonne $E_m$ vaut 10 002,5 kWh. La somme des douze valeurs mensuelles imprimées vaut 11 967,5 kWh. Comme le verbe de consigne est « relever », la réponse et le calcul qui en dépend reprennent le total affiché.
- **Q2.7, unité et libellé du DR6.** La figure 4 cote l’espacement en centimètres. Le DR6 présente les valeurs 158, 205 et 251 avec un en-tête en mètres et note $E_h$ dans la dernière ligne. La correction convertit les valeurs présumées en centimètres en 1,58, 2,05 et 2,51 m et applique la définition de Q2.7 avec $E_{\mathrm{an}}$. Les ratios obtenus en lisant littéralement l’en-tête du DR6 sont également donnés. Ce choix d’unité introduit un facteur 100 commun aux trois ratios et conserve leur classement.
- **Q3.5, surface de référence.** Sous la figure 6, le sujet imprime $S_1$ dans la relation d’équilibre. La valeur de 1,60 m² et la physique du problème désignent $S_a$, aire d’appui du flotteur, alors que $S_1$ désigne une ouverture dans le DT10.
- **Q5.2 et Q5.3, schéma partiel.** La caméra 1 est dessinée avec une adresse non renseignée. L’adresse proposée pour la caméra 2 est donc valable sous réserve de disponibilité. La figure permet de compter trois clients explicitement représentés, ou cinq interfaces locales en incluant le DNS et le routeur. Le /27 permet 30 adresses d’hôte. L’effectif réel du LAN dépasse éventuellement les seuls équipements figurés.
- **QB.3, octets de contrôle du DRS3.** Le CRC-16/Modbus calculé sur les octets de réponse [40] [03] [02] [08] [C2] donne [02] [1A] dans l’ordre de transmission, contre [44] [FF] imprimés. Le CRC de requête [6B] [1A] concorde avec le calcul. Les corrigés reproduisent les octets imprimés dans le DRS3 et renseignent les trois cases demandées. La durée de transmission découle du nombre de bits émis et la température est celle codée dans les deux octets de données fournis.
- **QD.1 et QD.6, limites de la modélisation.** Les rayons sont des lectures approchées sur la carte. Le choix de focale se fonde sur les portées DRI et le modèle de couverture du sujet. Une vérification sur site demanderait le champ de vision et l’orientation effective des caméras. Les 79,6 h par carte sont calculées à débit comprimé constant et capacité nominale.

## Vérifications transversales

Les rapports de surface et les conversions de mm² en m² ont été recalculés. La capacité de cinq pieux a été confrontée à celle de quatre pour l’effort lu sur le DT12. La parité de C2, le comptage des 77 bits de la réponse, le décodage de 08C2 et la durée d’enregistrement ont été contrôlés indépendamment de la mise en forme des solutions.
