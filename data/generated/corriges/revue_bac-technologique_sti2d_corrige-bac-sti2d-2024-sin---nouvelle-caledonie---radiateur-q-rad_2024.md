# Revue — Bac technologique STI2D, SIN, Nouvelle-Calédonie 2024 — Radiateur Q.RAD

## Périmètre

Le fichier `sujet.txt` demandé contient les éléments de correction de l’épreuve **24-2D2IDSINNC1C**, en 12 pages. Il a été lu intégralement. Le PDF du même dossier a permis de lire les réponses graphiques. Les consignes et les documents techniques ont été vérifiés dans l’énoncé **24-2D2IDSINNC1**, présent dans le dépôt sous `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2024-sin---nouvelle-caledonie---radiateur-q-rad_2024/`. Les pages citées ci-dessous sont les pages imprimées.

Les deux versions couvrent **29 questions distinctes**, de Q1.1 à Q1.5, de Q2.1 à Q2.11, de QA.1 à QA.7 et de QB.1 à QB.6. Les mentions répétées de Q2.2 et Q2.3 sur le DR1.3 renvoient aux mêmes questions. La revue porte sur les documents d’épreuve disponibles. Aucune copie de candidat distincte n’est fournie.

## Points vérifiés et corrections retenues

| Question | Problème ou précision concernant la source | Gravité | Correction retenue |
|---|---|---|---|
| Q1.2 | Le DR1.1 de l’énoncé parle d’économies d’énergie, le corrigé d’économies pour le consommateur. | Mineure | Conserver les signes du comparatif et expliquer que la gratuité provient du remboursement. La consommation comparative en kWh et le délai d’amortissement ne sont pas connus. |
| Q1.5 | La justification de l’innovation de rupture est inachevée. | Mineure | Justifier la rupture par l’association d’un chauffage et d’un service de calcul vendu à des tiers. Expliquer aussi le point de vue incrémental admis pour le chauffage électrique. |
| Q2.4–Q2.5 | Prise isolément, la dernière ligne de la loi de commande peut sembler exclure les petits écarts positifs. | Mineure | Suivre les trois tests stricts du DR1.4. Le dernier cas couvre tout écart inférieur ou égal à 0,5 °C, y compris 0,2 °C à 6 h 15. |
| Q2.6 | Les durées de 212,5 jours et de 208 jours sont proposées sans distinguer les hypothèses. | Mineure | Pour 2 125 kWh à 10 kWh par jour, retenir 212,5 jours. En continu à 425 W, le bilan est de 10,2 kWh par jour et les 5 000 h durent 208 jours et 8 h. |
| Q2.7 | Le troisième octet de l’adresse IP source du DT1.8 diffère de celui du préfixe donné pour l’installation. | Mineure | Réserver `192.168.23.0` et `192.168.23.255` pour la question d’adressage. Décoder séparément `C0 A8 00 16` en `192.168.0.22`. |
| Q2.8 | Le corrigé abrège le champ du compteur aux deux octets significatifs. | Mineure | Distinguer l’en-tête `07 04` des quatre octets `00 00 07 62`. La valeur numérique de 1 890 impulsions est inchangée. |
| QA.4–QA.5 | Le corrigé nomme le contrôle de trame « FSC » au lieu de « FCS » et présente l’intervalle comme des octets. | Mineure | Appliquer le découpage du DTS2, avec 24 octets d’en-tête IP en plus des 1 500 octets utiles. L’intervalle dure l’équivalent de 12 octets. Le total correspond à 1 562 octets. |
| QB.2 | La source présente le SEN0159 comme le capteur numérique le moins volumineux. | Mineure | Les volumes calculés d’après le DTS5 sont de 38 272 mm³ pour le SEN0159, 31 280 mm³ pour le MHZ16B et 37 400 mm³ pour le SEN0220. Le choix reste le SEN0159 car lui seul parmi les numériques dépasse 2 500 ppm. |
| QB.4 | Les comparaisons strictes du DRS4 classent à tort 50 ppb de COV et 500 ppm de CO₂ au niveau 1. | Majeure | Appliquer le DTS8. Les deux seuils bas appartiennent au niveau 2, de même que les seuils hauts de 750 ppb et 1 000 ppm. |
| QB.4 | Le DRS4 annonce du Python mais utilise des accolades. Les deux envois successifs ne précisent pas comment obtenir un indicateur unique. | Majeure | Donner les six cases dans l’ordre du DRS4 et une transcription Python. Retenir le plus élevé des deux codes valides d’un même relevé, conformément à la priorité des couleurs. Le DRS4 suppose que `valeur_recue` contient déjà ce résultat. |
| QB.4–QB.6 | Les caractères entre apostrophes de la correction graphique sont incompatibles avec l’octet observé sur le DTS9. | Majeure | Distinguer le caractère `'3'`, de code ASCII 51, de l’octet numérique 3. Les programmes envoient les codes numériques. Le signal observé donne `00000011` et impose l’affichage rouge. |

## Incertitudes et limites de lecture

- **Q1.3–Q1.4, Q2.2–Q2.5.** Les pages 5 à 7 du corrigé rétablissent les flèches du DR1.2, les champs du DR1.3, l’algorigramme et les paliers. Les quatre cases du DR1.2 portent sur les entrées des blocs. La conductivité `coef_cond` de la fenêtre est déjà renseignée.
- **Q2.3 et Q2.5.** Le DT1.7 montre une consigne constante dont le tracé se lit vers 19 °C, alors que le besoin annoncé est de 19,5 °C. Seule une comparaison approchée est possible. Le DR1.5 présente un autre scénario, avec deux consignes successives. Les neuf colonnes de mesures sont reprises de la page 7 du corrigé. Le passage à 80 % vers 7 h 20 est une lecture graphique, entre 7 h 15 et 7 h 45. Le maintien à 40 % jusqu’à 11 h se déduit de la consigne et de la courbe d’ambiance.
- **Q2.9.** Le DT1.9 de la page 13 de l’énoncé montre les libellés des familles sans délimiter clairement leurs domaines. Celui du cuivre est au voisinage de la limite de 10 €/kg. L’inclusion des alliages de cuivre est explicite dans les réponses Q2.9 et Q2.10 de la page 4 du corrigé. Aucun prix précis ni aucune nuance n’ont été déduits du libellé.
- **QA.2 et QA.7.** La partie A s’intitule « Étude de la rentabilité de l’installation » dans le corrigé et « Étude de l’efficience de l’installation » dans l’énoncé. Le critère vérifié porte sur 55 To d’entrées traitées en 24 h avec retour des résultats. Au minimum calculé, les résultats seuls représentent 41,1264 To, soit 70 % de 58,752 To. Une exigence de 55 To en sortie seule ne serait donc pas garantie. Le débit étudié est celui d’une liaison par radiateur. Le débit agrégé du serveur est inconnu.
- **QB.1, QB.3–QB.6.** Les pages 10 à 12 du corrigé et 23 à 27 de l’énoncé permettent de reconstituer la chaîne, les broches, les programmes et le signal que le texte seul ne restitue pas. Le signal isolé indique le code 3 sans identifier le gaz concerné.

## Contrôles

Les neuf écarts et paliers du DR1.5, les conversions hexadécimales, les empreintes à volume fixé et les capacités de calcul et de transmission ont été recalculés. Pour chaque version, le programme de la carte a été testé sur **36 couples de mesures**, juste avant, sur et juste après les deux seuils de chaque gaz. Les quatre états de visibilité de l’application ont été vérifiés. Les blocs mathématiques ont été contrôlés ligne par ligne et les formules rendues localement avec KaTeX en mode strict.
