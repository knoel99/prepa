# Revue — Bac technologique STI2D — 2I2D SIN — Mayotte 2022

## Périmètre de la relecture

Le fichier `sujet.txt` demandé correspond aux 23 pages de la **correction 22-2D2IDSINLR1C**. Plusieurs solutions y sont remplacées par un renvoi à un document réponse. La relecture porte sur ces éléments de correction et sur les deux rédactions produites. Aucune copie IA antérieure n’est fournie.

L’énoncé candidat **22-2D2IDSINLR1**, disponible dans le dépôt sous `data/sources/annales/bac-technologique_sti2d_sti2d-2i2d-sin-mayotte-2022_2022/`, a servi à vérifier les consignes, les données et les annexes. Les références ci-dessous suivent la pagination imprimée des deux PDF locaux.

Les deux corrigés couvrent **32 questions communes et 18 questions spécifiques**. Le candidat avait 45 questions à traiter, les parties 4 et 5 étant au choix. Les deux options sont corrigées séparément. Les documents réponses sont intégrés aux questions correspondantes.

## Écarts et corrections

**Q1.3 — Erreur numérique mineure.** La correction indique 58 tep/an. Le produit de 7,8 ha par la productivité maximale de 7,5 tep par hectare et par an donne 58,5 tep/an. Les deux versions conservent ce produit.

**Q1.5 — Erreur de report sur le DR1.** La maintenance annuelle de 83 500 € coûte 1 670 000 € sur vingt ans. Le DR1 corrigé (p. 9/23) porte 1 678 000 €, soit 8 000 € de trop. Le total imprimé de 3 800 000 € est juste avec la ligne rectifiée et la taxe cumulée de 2 130 000 €. L’investissement initial de 12 300 000 € porte les coûts cumulés à 16 100 000 €.

**Q1.5 et Q1.6 — Écart majeur sur le gain, sans changement de conclusion.** L’énoncé distingue la production approchée de la présentation (p. 3/34) de la moyenne donnée pour le contrat (p. 4/34). Les deux hypothèses sont explicitées afin de retrouver également le calcul de la correction.

- La production moyenne de **5 680 MWh/an** au tarif de 0,15 €/kWh donne 852 000 €/an et 17 040 000 € sur vingt ans. Le gain de référence est **940 000 €** et le délai de retour simple est d’environ 18,6 ans.
- Les **5 700 MWh/an** de la présentation, repris dans le DR1 corrigé, donnent 855 000 €/an et 17 100 000 € sur vingt ans. On retrouve le **gain de 1 000 000 €** de la correction. L’écart de 60 000 € sur les recettes est indépendant de la coquille sur la maintenance.

**Q3.2 — Réponse incomplète dans la correction.** L’énoncé (p. 6/34) demande aussi la capacité théorique du terrain. Avec 78 000 m² et une emprise de 750 m² par bloc, on trouve **104 blocs** avant les contraintes de forme et de circulation. En Q3.4, le calcul s’appuie sur les 101 blocs réellement implantés.

**Q3.3 et Q6.6 — Renvois décalés.** Le DR4 est titré « Question 3.4 » alors qu’il sert à proposer l’implantation en Q3.3. Le DR7 corrigé porte « Question 6.7 » alors que la répartition relève de Q6.6. Les deux rédactions suivent les numéros des questions dans le corps du sujet.

**Q5.3 — Arrondi intermédiaire.** Le calcul de la variation de tension à partir de 3 km/h donne 166,7 mV si l’on conserve la vitesse sans l’arrondir après conversion. L’emploi littéral de 0,8 m/s, valeur abrégée dans la correction, donnerait 160 mV. Les deux dépassent le pas de 39,2 mV. La conclusion concerne la résolution du convertisseur.

**QC.3 à QC.5 — Notation du DRS2.** La déclaration est donnée avec les noms longs du document. Le pseudo-code emploie ensuite les noms courts de l’énoncé et l’orthographe `MesureInclinaison()` de la fonction. Les comparaisons sont strictes. Une erreur de +0,5° laisse le moteur à l’arrêt.

## Figures et limites de lecture

- **Q2.1 à Q2.3, DR2 (p. 10/23 et 15/34).** Les tracés manquent dans l’extraction textuelle. Le PDF montre la zone masquée du côté du bord inférieur du panneau 2. La proportion éclairée, absente des réponses écrites, est estimée par le rapport des longueurs sur le dessin, environ 22 mm sur 57 mm au format d’origine. Retenir **environ 40 % éclairés**. L’épaisseur du trait ne justifie pas une valeur plus précise. Le rayon limite de 10 h atteint le bord inférieur.
- **Q2.4 et Q2.5, DR3 (p. 11/23 et 16/34).** Le tracé et la réponse écrite donnent −20° à 9 h. La plage de 10 h à 18 h indiquée dans la correction correspond à un suivi sans correction d’ombre. La courbe de septembre de QC.1 distingue aussi les paliers mécaniques. Elle sert à reconnaître les sept phases.
- **Q3.3, Q5.1 et Q6.1 à Q6.7.** Le plan, la caractéristique de l’anémomètre et les schémas électriques ont été relus dans les PDF. Le calcul du DR4 emploie les cotes inscrites. Les quatre bandes reçoivent 34, 30, 26 et 11 blocs. Le DR7 répartit les 101 blocs entre cinq lignes de 17 et une ligne de 16.
- **QA.2 à QA.5 et QB.1.** Les pastilles du DTS2, les signaux du DRS1 et la trame de l’inclinomètre disparaissent en texte. Le DTS2 (p. 28/34) rétablit les quatre repères. Sur le DRS1 (p. 22/23), START est le premier front descendant de SDA pendant que SCL est haut. Le premier ACK occupe le neuvième cycle. L’adresse sur sept bits est `0x1D`. La réponse de la partie B (p. 17/23) commence par `0x1E` et `0xC0`.
- **QD.1 à QE.1.** Le plan du DTS6 donne des distances approximatives. Les valeurs de 460 m pour le trajet direct le plus long et d’environ 100 m entre contrôleurs voisins sont des ordres de grandeur. Le synoptique (p. 20/23) situe B sur le site et A chez l’exploitant.

Les solutions décrivent les constructions en précisant les points à relier et les intersections à relever. Aucun tracé n’a été ajouté aux documents de la banque.

## Vérifications finales

- **Énergie électrique.** Les 11 817 modules concordent avec le DT2. La surface non arrondie du module est de 1,630714 m². Le rendement vaut environ 19,6 %. Pour 17 blocs, le produit de 711,1 V par 896,58 A donne 637,56 kW, soit 638 kW à l’arrondi retenu.
- **Mesure et réseau.** Les 14 bits utiles donnent 1 968 pas, puis 0,492 g et 29,47°. La destination IPv4 de la requête SCADA, `C0 A8 C8 64`, correspond à l’adresse du contrôleur principal donnée en partie 5.
- **Édition.** Les deux textes ont les mêmes 50 repères et 50 solutions. Le guide comprend 69 indications. Les tableaux de réponse sont en texte aligné pour conserver les colonnes au rendu. Les contrôles locaux de structure et de rendu KaTeX portent sur les deux fichiers Markdown.
