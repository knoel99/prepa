# Revue du corrigé — Bac technologique STI2D — Bac STI2D SIN 2024 Polynésie - Complexe International Multisports et Escalade CIME 2024

## Périmètre de la relecture

Rédaction et relecture à partir de `sujet.txt`, de la première à la dernière page extraite, et des figures et documents-réponses vérifiés dans le `sujet.pdf` du même dossier. Les deux versions couvrent les **39 questions** dans l’ordre du sujet, soit 27 pour la partie commune et 12 pour la partie spécifique SIN. Les numéros de page ci-dessous sont les numéros imprimés dans le sujet.

## Limites de l’extraction texte

Plusieurs annexes techniques et documents-réponses se réduisent à leur titre dans le texte. Les données utiles ont été relevées dans le PDF local. Les tableaux, les repères de tracé et les compléments de code permettent de reporter les réponses sur les originaux.

| Questions | Limite de `sujet.txt` | Vérification et réponse retenue |
|---|---|---|
| Q1.1 | Les diagrammes du DT1 sont sous forme d’image. | Le DT1 (p. 13) confirme les enjeux d’accès au handisport et d’entraînement. Les arguments sur les circuits courts et l’économie locale sont donnés dans la mise en situation (p. 3–4). |
| Q2.3–Q2.6 | L’effort extérieur est inscrit sur la figure 3, absente de l’extraction. | La figure (p. 7) donne 19 600 N. Le calcul au pied ajoute le poids propre et utilise les sections et limites élastiques du DR1. |
| Q3.3 | L’ordre des intitulés du DT5 est peu lisible en texte. | La colonne « Salle de sport » du tableau (p. 15) fixe la valeur de 4 m/s. Les 2,33 m/s sont calculés pour un seul caisson à partir des dimensions intérieures imposées. |
| Q4.3–Q4.4 | Les connexions du bouton Stop et le placement des cases du DR5 sont graphiques. | Les DT9 et DT10 (p. 18) montrent le rappel vers 5 V et le contact à la masse. Les cases et les retours de boucle ont été vérifiés sur le DR5 (p. 24) avec l’algorithme du DT11 (p. 19). |
| Q5.1–Q5.5 | Le DT12 ne laisse que son titre dans le texte. | Le plan (p. 20) confirme les six hôtes à adresser en Q5.1 et la répartition des appareils. Le DT13 (p. 21) permet de lire les octets source aux positions 0006–000B et 001A–001D. La matrice suit la configuration d’expertise de Q5.5. |
| QA.1–QA.4 | Les fiches, la chaîne analogique, les courbes MLI et le repère du DRS1 sont en image. | Les DTS1 à DTS4 (p. 32–34) et le DRS1 (p. 42) donnent les caractéristiques du LM35, l’adaptation de dynamique, la pleine échelle de 5 V et la conversion de s3 en s6. Les deux segments du DRS1 sont spécifiés par leurs coordonnées. |
| QA.5 | La taille des lignes du CSV figure dans l’illustration du DTS5. | La page 35 donne 45 octets pour l’en-tête et 28 octets par enregistrement, avec CR et LF. |
| QA.6 | Les deux réponses thermiques du DTS6 sont graphiques. | La page 36 indique un écart statique de 0,3 °C en proportionnel et une oscillation d’environ 17 à 19 °C en tout ou rien. |
| QB.1–QB.3 | Les puissances radio, le tableau AT et l’échelle de tension du DRS4 sont en image. | Les DTS7 à DTS10 (p. 37–40) et le DRS4 (p. 43) ont fourni les données du terminal et les niveaux 0/5 V sur TX1, +10/−10 V sur TX2. Les niveaux par intervalle décrivent les deux chronogrammes. |
| QB.4 | Le signal d’entrée du DRS5 et le tracé modèle sont en image. | La séquence a été lue sur les onze cellules du DRS5 (p. 43), puis le XOR recalculé cellule par cellule. L’exemple (p. 31) détermine la convention lente/rapide. Le document fournit un tracé qualitatif. Les demi-ondes reprennent la phase initiale choisie dans cet exemple. |
| QB.5–QB.6 | Le contenu de l’algorithme et les cases C++ sont des images. | Les DTS11 et DRS6 (p. 41 et 44) ont été relus pour remplir les sept cases et vérifier le rôle du retour série. Les guillemets du paramètre GSM sont inclus dans le texte envoyé par le C++. |

## Conventions et points de vigilance

- **Q1.3–Q1.6.** Les calculs portent sur un aller de 186 km avec les capacités fournies par le sujet. La consommation par passager est donnée pour les 91 voyageurs et la valeur du car à pleine capacité est aussi indiquée. Le choix dépend du critère environnemental retenu. Les vans ont l’avantage sur les émissions en circulation et les cars sur l’énergie primaire.
- **Q2.3–Q2.6.** La valeur $g=9{,}81\ \mathrm{m\cdot s^{-2}}$ est utilisée. Le classement mécanique du DR2 repose sur la contrainte admissible, à coefficient de sécurité commun. Un classement par taux de sollicitation des poteaux ferait intervenir leurs sections et les efforts calculés. La validation mécanique porte sur la compression simple prévue par l’énoncé.
- **Q3.1–Q3.5.** Les effectifs de basket et de handball du DT3 sont interprétés comme des valeurs par équipe. Une lecture directe comme effectifs de match est également chiffrée, sans incidence sur les 54 100 m³/h dimensionnants. Les 60 000 m³/h sont le débit de projet fixé pour l’équipement. La validation de l’A7 porte sur les données nominales, avec une perte de charge initiale de 85 Pa et une filtration limitée aux tailles spécifiées au DT6.
- **Q4.2.** Les quantités de rubans sont établies d’après les longueurs totales et le pas de coupe du DT7, et les alimentations d’après les 400 W demandés. La limite de 16,5 A sous 24 V annoncée par le DT8 correspond à 396 W et donne les mêmes nombres de blocs.
- **Q5.5.** Le DT12 montre une passerelle Internet dans le schéma général. La matrice applique le scénario d’expertise fourni à la question, qui stipule l’absence de routage entre les trois /24.
- **QA.3.** Le CAN est calculé avec $2^{10}-1$ intervalles et la partie entière, conformément à l’énoncé. Son pas de 0,196 °C satisfait le critère de résolution. La tolérance du LM35 à elle seule atteint ±0,5 °C à 25 °C. La précision absolue de la chaîne entière demanderait un bilan d’erreurs.
- **QA.5.** Le calcul suppose des années de 365 jours et un en-tête unique dans le CSV. La limite de fichier est prise à $4\times10^9$ octets selon les conventions du sujet.
- **QB.3–QB.6.** Le chronogramme demandé porte sur A et T seuls. Les fins de ligne que `println` ajoute dans le programme sont propres à l’envoi des commandes au modem. Le numéro du destinataire est le gabarit masqué du sujet et l’octet 26 valide l’envoi. Le retour du modem peut servir à vérifier sa prise en charge, puis un acquittement de réception permet de vérifier le traitement de l’alerte.
