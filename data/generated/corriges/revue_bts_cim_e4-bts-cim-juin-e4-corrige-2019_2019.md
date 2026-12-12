# BTS CIM — Épreuve E4, session 2019 · Revue du corrigé

## Sources et périmètre

Le fichier demandé, `sujet.txt` du dossier `bts_cim_e4-bts-cim-juin-e4-corrige-2019_2019`, contient les neuf pages du **dossier corrigé 19-CDE4CP-ME1C**. La relecture porte sur les réponses de ce dossier et leur justification. Les deux versions sont des rédactions originales.

Le PDF local correspondant restitue les équations et les dessins absents de l’extraction. L’énoncé **19-CDE4CP-ME1** de la même session, conservé dans `data/sources/annales/bts_cim_e4-bts-cim-juin-sujet-e4-2019_2019/`, fournit les données du dossier technique (DT), les consignes (TD) et les documents réponses (DR). Les références DC ci-dessous renvoient au dossier corrigé.

Les **30 questions** concordent entre le barème DC2 et les six pages du travail demandé. Les deux versions suivent les huit activités, dans l’ordre. Le barème se répartit entre 60 points de mécanique et 40 points d’électronique.

## Écarts qui changent un choix ou une valeur

- **Q3.1 · Écart majeur.** DC4 mentionne 3,6 V et un PIC 12F629 absent de DT13. TD2 fixe 3,7 V, comme la question de DC4. Le **PIC 12F675** offre six lignes pour cinq signaux et accepte de 2 à 5 V. Les PIC 10 n’ont que quatre lignes et le PIC 16LF1554 est limité à 3,6 V.
- **Q4.10 · Écart majeur.** DC6 imprime 12,7 m/s. Le produit d’un rayon de 3 mm par une vitesse angulaire de 4,23 rad/s donne **12,7 mm/s**. La durée de 0,98 s est cohérente avec cette unité.
- **Q5.5 · Écart majeur.** DT14 donne 1,2 V entre base et émetteur. Les 1,4 V utilisés en DC6 et DC7 correspondent au potentiel de base par rapport à la masse, avec 0,2 V sur R20. Il reste 2,3 V sur R10. Pour obtenir un courant compris entre 2 et 10 mA, R10 doit valoir entre 230 et 1 150 Ω. La première proposition de DC7, 1,2 kΩ, donne seulement 1,92 mA. La seconde, **270 Ω**, donne 8,52 mA et est retenue. **1 kΩ** donne 2,30 mA et constitue aussi un choix admissible dans le modèle.

## Repères et erreurs de transcription

- **Q1.1 à Q1.3 · Écart mineur.** DC3 titre la vérification « FC5 ». DT3 réserve FC5 à l’étanchéité. Le seuil d’énergie appartient à **FC6** sur DT4, TD1 et DR1. La conclusion vise ce seul critère du sujet.
- **Q2.1 · Écart mineur.** Le tableau réparti entre DC3 et DC4 porte le titre « Complexité » pour le deuxième critère. L’intitulé « Simplicité » du DR1 indique bien qu’une solution simple obtient une note élevée. Les totaux vérifiés sont 8, 9 et 7.
- **Q4.1 à Q4.8 · Écart mineur.** Le diagramme de DT4 attribue le stockage à FT216 et la conversion et la transmission à FT213 et FT214. TD3 emploie respectivement FT215, FT212 et FT213. Les deux versions suivent les numéros des questions et désignent les fonctions par leur rôle. Le rapport de dents de DT10 donne la proportion du tour en prise. Le complément définit le secteur libre.
- **Q5.1 à Q5.4 · Écart mineur.** Les courbes moteur sont sur DR2 et DT12. Q1 et R20 figurent sur DR3. L’application numérique mal composée de DC6 correspond au produit de 1 Ω par 200 mA, soit 200 mV.
- **Q7.2 à Q7.4 · Écart mineur.** DC7 imprime deux fois Q7.2 et s’arrête à Q7.3. Le barème DC2 et TD5 distinguent le choix de la DEL en Q7.2, le calcul de R30 en Q7.3 et le choix E12 en Q7.4.

## Figures et limites de lecture

- **DR1, DC3.** L’extraction conserve les axes, mais perd les courbes et les traits de construction. Le PDF donne 13,2 m/s à 0° pour une portée de 6 m depuis 1 m de hauteur. La formule de DT9 donne 13,29 m/s. La lecture graphique demandée conduit à 0,01045 J. TD3 fixe ensuite séparément 0,01 J pour Q4.1.
- **DR2, DC4 et DC5.** Le test de Fc disparaît en partie du texte. Le tracé montre les deux retours de lecture et le chronogramme de DT8 permet de distinguer le niveau haut initial de Fc de son retour à 1 en fin de cycle. Les 47 000 tr/min, 37 % et 200 mA au couple de 0,056 mN·m sont des lectures arrondies. Les 56 000 tr/min se lisent à couple nul.
- **DR3, DC9.** Le texte seul ne conserve ni la polarité de D2 ni les connexions de l’amplificateur. Le schéma confirme l’allumage au niveau bas de Lr et la contre-réaction par R2. Les réponses décrivent les nœuds à relier. La comparaison FS51 est hors du travail demandé.
- **DR4, DC8.** L’extraction de Q8.1 se réduit au titre. Le dessin du PDF permet de situer la crémaillère, le pignon double, le motoréducteur avec sa vis et la carte. Les descriptions et le croquis de principe des deux versions restituent cette disposition au repos. Seul le report sur le DR4 respecte matériellement l’échelle 2:1. Aucune cote de jeu ou de profondeur n’a été supposée.

## Portée des vérifications

Le modèle de ressort du DT11 néglige la force initiale indiquée dans le tableau, conformément à l’effort de 2 N imposé par TD3. La durée de Q4.10 repose sur la moyenne des deux vitesses exigée par TD4. Elle mesure la phase d’armement.

Le calcul de R20 reprend l’approximation du DR3 qui néglige le courant de base devant celui du moteur. Le dimensionnement de R10 emploie le gain fourni dans DT14. Pour D2, les 20 mA du DT11 sont un courant de caractérisation. Le choix E12 de 82 Ω conduit à environ 20,7 mA au niveau bas idéal. Les caractéristiques de courant de Fm dans TD4 ne permettent pas de certifier la capacité de Lr.
