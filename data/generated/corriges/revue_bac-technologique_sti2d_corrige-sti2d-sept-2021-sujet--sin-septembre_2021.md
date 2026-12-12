# Revue — Bac technologique STI2D — Systèmes d’information et numérique — Septembre 2021

## Périmètre de la relecture

Le fichier demandé, `sujet.txt` du dossier `bac-technologique_sti2d_corrige-sti2d-sept-2021-sujet--sin-septembre_2021`, reproduit les 22 pages du document **21-2D2IDSINME3C**. Il mêle questions, réponses proposées et documents réponses complétés. La relecture porte sur ces éléments et sur les deux rédactions produites.

Le PDF du même dossier a servi à vérifier les inscriptions et les tracés perdus lors de l’extraction. L’énoncé **21-2D2IDSINME3**, conservé dans `data/sources/annales/bac-technologique_sti2d_sti2d-sept-2021-sujet--sin-septembre_2021/`, fournit les consignes manquantes et les documents techniques. Les pages indiquées ci-dessous sont celles imprimées sur les documents. En cas de variante, la consigne du document de 22 pages a été retenue.

Les deux versions couvrent **50 questions**. Les 26 questions communes sont suivies des 10 questions de A, des 4 de B, des 4 de C, des 4 de D et des 2 de E. Le candidat ne traitait que l’une des deux options B et C. La graphie des repères C1, C.2, C3 et C4 suit l’énoncé.

## Écarts et corrections apportées

| Repère | Nature et importance | Traitement retenu |
|---|---|---|
| 1.3 et 1.4 | Écart mineur d’arrondi et différence de consigne | Le document de 22 pages demande le gain du scénario tout bois. Les quatre contributions arrondies totalisent 204,9 kg éq. CO₂/MWh utile. Le gain de 167,9 représente 81,94 %, soit 82 % à l’unité. Le texte de départ indique 81 %. En conservant toutes les décimales, on trouve 204,837 puis 167,837 et le même pourcentage à l’unité. |
| 1.4 | Limite du modèle | Les quatre parts représentent 96,4 % des foyers. Les catégories « autres » et « GPL bouteilles » ne sont pas chiffrées en émissions. La réduction est une estimation dans le cadre du tableau. L’énoncé de 36 pages demande seulement par quelle énergie remplacer le fioul. Le choix du bois est aussi explicité. |
| 2.4 | Ambiguïté importante sur le dénominateur | Le remplacement fait passer les émissions des appareils concernés de 11,6 à 1,45 unités sur 100 unités régionales initiales. La baisse de 10,15 points sur cette base concerne le total initial toutes sources confondues. La part résiduelle dans le nouveau total est d’environ 1,61 %. |
| 3.4 | Réserve de dimensionnement | La plage de réglage du silo inclut des configurations trop petites. La conclusion exige que le volume utile et la charge admissible permettent tous deux de stocker la quantité calculée. |
| 4.1 | Divergence de couleur, mineure | La consigne p. 6/22 demande orange ou jaune pour l’énergie. Le trait « Chaleur » du DR1 corrigé est rouge, comme le prévoit l’énoncé p. 7/36. Le trajet est identique. Les deux textes conservent orange ou jaune. |
| 4.7 | Effet de l’arrondi | Le débit moyen conduit à 420 g et à 5,6 cycles théoriques. Six cycles entiers à remplissage maximal apportent 450 g. La réponse distingue le besoin et la quantité effectivement apportée dans ce cas. |
| A.7 à A.9 | Donnée absente du corps du texte en A.9, importante pour le résultat | Le DTS4 fixe la pleine échelle au code 1 023. Le seuil conventionnel de quatre pas vaut 7,82 kg. L’énoncé p. 22/36 ajoute 1,36 kg d’erreur de pesage. Le numérateur de 9 180 g est visible p. 13/22 du PDF. La durée attendue est 3,64 h, contre 3,10 h pour la conversion seule. |
| B.2 à B.4 | Contrôle de cohérence | La constante 1,955 du DRS2 donne 1 998,475 kg avant troncature. Les caractères ASCII de la requête donnent bien 1998. Le statut 200 atteste le succès HTTP. La capture ne permet pas de certifier à elle seule la conservation en base. |
| D.3 et D.4 | Risque de confusion entre stock et consommation | La conversion mensuelle emploie le PCI de 4,6 kWh/kg sans rendement supplémentaire. Le stock déclenche l’alerte sous 450 kg. Le signe de l’écart d’énergie détermine séparément la couleur. |

## Figures et limites de lecture

- **DT1, DT6 à DT9.** Les graphiques ont été consultés dans l’énoncé, p. 11, 12, 15 et 16/36. Les lectures de 2019 restent approximatives. Pour la courbe de chauffe, les deux séries de calculs à 43 °C et 42 °C sont conservées. Pour le mélange, le rapport retenu est 7,8 dans la plage admise de 7,4 à 8.
- **DR1 et DR2.** L’extraction ne restitue ni les couleurs ni toutes les branches. Les tracés p. 9 et 10/22 et le DR2 vierge p. 18/36 permettent de préciser les liaisons et les pauses de 10 s. Les tests stricts conservent la consigne aux deux bornes de la zone idéale.
- **DRS1 et DRS3.** La page 17/22 montre les quatre cases de A.4. La consigne C1 se trouve p. 23/36 et les trames complétées p. 19/22. Le chronogramme p. 24/36 confirme la transmission du bit de poids faible en premier et la consigne de 42 °C. La durée de 137,5 ms compte les trois trames sans ajouter de temps d’attente non renseigné.
- **Captures réseau et DRS4 à DRS6.** Les octets et les adresses ont été lus dans les captures et les schémas p. 25, 29 et 30/36. Les pages 20 à 22/22 permettent de vérifier l’ordre des actions, les deux calculs du DRS5 et le tableau final. Les cases invisibles dans le fichier texte ont ainsi pu être renseignées à partir des documents locaux.

## Contrôles de forme

Chaque version contient une présentation, 50 solutions dans l’ordre de l’énoncé et un bilan. Le guidé comporte 79 indications, avec au moins une piste avant chaque solution. Les tableaux, délimiteurs de formules, caractères de contrôle et relations par ligne ont été vérifiés. Les formules des deux versions ont été relues avec KaTeX en mode strict.
