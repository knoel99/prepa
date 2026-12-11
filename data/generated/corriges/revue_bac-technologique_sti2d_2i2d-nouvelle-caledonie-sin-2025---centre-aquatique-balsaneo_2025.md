# Bac technologique STI2D — 2I2D Nouvelle-Calédonie SIN 2025 - Centre Aquatique Balsan’éo 2025 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre de la relecture

La rédaction part de l’énoncé 25-2D2IDSINNC1. Le fichier `sujet.txt` a été lu en entier, puis les données graphiques ont été contrôlées dans le `sujet.pdf` du même dossier. Les numéros ci-dessous sont ceux imprimés dans le sujet. Les deux corrigés suivent les 17 questions de la partie commune et les 13 questions de la partie spécifique SIN.

## Données graphiques et limites de lecture

| Questions | Limite de l’extraction texte | Vérification dans le PDF du dépôt |
|---|---|---|
| 1.1 et 1.2 | Le profil des cibles du DT1 et les seuils du DT2 sont intégrés comme images. | Les pages 9 et 10 donnent quatre cibles « Performant » et quatre « Très performant ». Le seuil de l’exigence 1.1 est de 50 % des 14 cibles. |
| 2.4 à 2.6 | Le DT5 textuel conserve les surfaces mais omet les tableaux climatiques. | La page 13 donne $4{,}1\ ^\circ\mathrm{C}$ en moyenne en janvier et place l’Indre en H2. Les irradiations ouest et horizontale valent respectivement $37{,}8$ et $57{,}7\ \mathrm{W\cdot m^{-2}}$. Le seuil d’un tiers figure au DT2. |
| 3.3 | La géométrie des trois bassins du DT7 manque. | La page 15 donne les longueurs de 76 m, 100 m et 76 m, les largeurs de 3 m, 1 m et 3 m et les hauteurs utiles de 0,75 m, 0,72 m et 0,69 m, dans cet ordre. |
| 4.1 à 4.4 | Le DT8 perd la carte de confort. Les valeurs du DR3 subsistent dans le texte, avec des associations de branches ambiguës. | Les pages 15 et 19 permettent de situer le point de confort et d’attribuer les débits aux deux circuits. La case haute est l’extraction et la case basse l’insufflation. Les critères de débit et de vitesse viennent du DT2. |
| 5.1 et 5.2 | Les lettres de l’étiquette du DR4 subsistent sans les intervalles. Les deux seuils sanitaires du DT2 manquent. | Les pages 10 et 20 permettent de retenir la classe C pour 91,11 L/baigneur et de comparer aux seuils stricts de 100 L/baigneur et de $0{,}2\ \mathrm{mg\cdot L^{-1}}$, avec le sens demandé pour chacun. |
| A.5 à A.7 | Les deux extraits hexadécimaux de la page 23 et le schéma d’en-tête de DTS3 manquent dans le texte. | Les octets des deux adresses et les champs de la réponse Modbus sont lus aux pages 23 et 28. Les deux corrigés donnent les tableaux DRS2 et DRS3 et le choix du DRS4. |
| B.1 et B.2 | La caractéristique de la CTN est une image. | La page 29 permet de lire environ $10\ \mathrm{k\Omega}$ à $25\ ^\circ\mathrm{C}$. La tension calculée reprend cette précision de lecture. |
| B.4 à B.6 | Les tracés et l’algorigramme sont absents du texte. | Les pages 29, 31 et 32 donnent le sens du cycle, les quatre repères de commutation et les tests stricts du DRS6. Le temps est repéré sans graduation numérique. Les corrigés donnent un tracé de commande à reporter sur ces repères et une comparaison qualitative des extrema aux seuils. |

## Conventions et points vérifiés

- **DR1, arrondis intermédiaires.** Les produits des surfaces par les coefficients $U$ à deux décimales donnent $4\,094{,}29\ \mathrm{W\cdot K^{-1}}$ et reproduisent le sous-total de $1\,751{,}55\ \mathrm{W\cdot K^{-1}}$ des menuiseries déjà donné dans le tableau 2. En conservant les déperditions préremplies telles qu’affichées au tableau 1, la somme vaut $4\,094{,}24\ \mathrm{W\cdot K^{-1}}$. L’écart vient des arrondis ligne par ligne. Pour la Q2.4, la valeur prescrite par l’énoncé est $6\,110\ \mathrm{W\cdot K^{-1}}$.
- **DT5, vitrage nord.** La colonne des surfaces vitrées indique 274 m², valeur qui reproduit les 5 973,2 W déjà inscrits dans le DR2. La soustraction des deux autres colonnes donnerait 275 m². Les deux versions utilisent les 274 m² imprimés.
- **Rétention, scénario de vidange.** La comparaison à 24 h porte sur les $302{,}58\ \mathrm{m^3}$ de la crue de référence, comme demandé en Q3.2. Au même débit de fuite constant, la vidange du volume géométrique total de $400{,}32\ \mathrm{m^3}$ prendrait environ 27,8 h.
- **CTA, unité du critère.** Le DT2 exprime l’exigence 1.6.2 en litres par seconde. On compare donc à l’intervalle le débit d’un circuit, soit environ 22 222 L·s⁻¹, et on vérifie le même résultat pour l’autre circuit. La vitesse est calculée à partir du débit d’une de ses huit gaines.
- **IPv4 et Modbus.** Les 62 adresses sont les adresses attribuables dans le bloc /26, dont DTS2 présente des affectations. Dans la réponse Modbus, le champ longueur compte cinq octets après lui, identifiant d’unité compris. Le champ taille de valeur en compte deux, convertis séparément selon la convention de température du DTS3.
- **Hystérésis, égalité aux seuils.** Le DRS6 coupe le chauffage à 26 °C et demande une température strictement inférieure à 24 °C pour le rallumer. Le chronogramme place le front de remise en route au passage descendant du seuil bas. La période et les valeurs exactes des extrema restent indéterminées sur les axes du DTS5.
