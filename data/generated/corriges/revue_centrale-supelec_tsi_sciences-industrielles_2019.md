# Revue du corrigé — Centrale-Supélec TSI, Sciences industrielles 2019

Les deux versions traitent Q1 à Q30. La source disponible est l’extraction textuelle du sujet et du document réponse, sans rapport de jury. Les limites ci-dessous portent sur l’information contenue dans cette extraction, non sur la présence ou l’absence des figures dans le sujet original.

| Questions | Limite, contrôle et traitement retenu |
|---|---|
| Q2, Q7 | Les dentures, diamètres et pas sont conservés, mais les traits de liaison de la figure 4 ne le sont pas. Le produit de rapports est donné avec la distinction entre roue de renvoi et double pignon, ainsi que la conversion nominale indépendante fondée sur le quantum prescrit. Le quantum de la suite n’est pas utilisé comme preuve d’une solidarité mécanique. Le signe absolu du train exige de distinguer contacts extérieurs et intérieurs. |
| Q4, Q5 | Tracés SCK/MOSI illisibles. Les octets `00 C8` sont reconstitués à partir du renvoi explicite de Q5 à l’essai final de $+1$ mm et du quantum de $5\ \mu\mathrm m$. Pas de prétendue lecture bit à bit. |
| Q6 | Pas de période SCK précise. La fenêtre temporelle des deux octets donne une borne suffisante pour un échange continu ; un éventuel délai intercalaire doit être ajouté. |
| Q10–Q14 | Les torseurs, vecteurs de position et emplacements des coefficients de matrice sont disponibles : les fermetures et le rang ne nécessitent pas de lecture de cote. Le modèle isostatique proposé conserve la mobilité, ce qui est vérifié indépendamment du seul décompte de contraintes. |
| Q16 | Les courbes de la figure 9 ne sont pas lisibles. Le front, le plateau et le point à 63,2 % ne peuvent pas être datés ou relevés. Ni $R_m$ ni $L_m$ ne sont remplacés par des valeurs supposées. |
| Q20 | Pente expérimentale de la figure 12 illisible. La valeur nominale utilisée est explicitement rattachée à $K_T$ imposé pour la suite et à l’égalité numérique en SI, non à un point inventé du nuage. |
| Q22–Q25 | Le tableau de la figure 13 permet un ajustement numérique et des barres d’incertitude complètes. Pour Q23 et Q25, $R_m$ manque à la conversion finale en unités mécaniques : les résultats sont fournis en fonction de la résistance en ohms. Les encadrements tiennent compte des cinq barres et de la passivité du frottement. |
| Q26, Q27 | La borne basse de la loi par morceaux (figure 15) est distinguée de la valeur positive de la chute de tension appelée $U_{ce}$ lors du report du sommateur. La valeur de 1,4 V ressort de l’ajustement, sans avoir à supposer $R_m$. |
| Q28 | Les courbes de Bode manquent. La formule de l’énoncé sur $G_{mp}$ requiert une convention de signe ; le déficit à compenser est l’opposé du gain signé en dB. La règle de la décennie laisse un retard de phase de $5{,}71^\circ$ : le réglage prescrit et le réglage exact à $45^\circ$ sont distingués. Pas de valeurs numériques de gains sans les deux lectures nécessaires. |
| Q30 | La cote $1{,}994$ mm du volet réel est exploitée comme valeur de plateau, avec cette réserve explicite. Le temps d’établissement, le premier maximum et la marge corrigée ne sont pas lisibles. Les seuils de précision de la figure 6 (0,01 %, id 1.2.1) et de la partie III (0,1 %, id 1.2.2) ne coïncident pas. La marge est strictement supérieure à $45^\circ$ en figure 6, au moins égale à $45^\circ$ dans le tableau final. La visée d’un seuil n’est pas présentée comme sa validation. |

**Compteurs.** `questions_non_traitees_source` dénombre ici les questions dont au moins une identification, lecture numérique ou validation demandée demeure non certifiable à cause de la source : **Q2, Q6, Q7, Q16, Q20, Q23, Q25, Q28, Q30**. Aucune question n’est omise dans la rédaction. Les réserves de source et incohérences signalées dans l’énoncé ne sont pas comptées comme des erreurs du corrigé.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 9
