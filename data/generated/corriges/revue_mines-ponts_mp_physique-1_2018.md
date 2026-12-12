# Revue — Mines-Ponts MP — Physique 1 2018

Le corrigé est rédigé à partir du texte extrait de l'énoncé (9 pages, 4 documents). Aucun rapport de jury ni aucune copie antérieure n'ont été fournis. Les 21 questions ont une solution dans chacune des deux versions (brut et guidé).

## Limites de la source

| Question | Élément illisible ou ambigu dans l'extraction | Traitement retenu |
|---|---|---|
| Q3 | Valeur imprimée de $a_0$ (« 21·10⁻¹⁰ m » dans le texte extrait) et cases numériques du tableau du document i relatives à la cible « gaz » ($W_T$, $D$, $f'$) | $a_0\simeq5\times10^{-11}$ m, cohérent avec le calcul de Q2 à partir des constantes de l'énoncé (les ordres de grandeur de $E_c$ ne dépendent pas du détail) ; $E_c\simeq6\times10^{11}$ V/m. Puissance exprimée en fonction de $W_T$ ($P\simeq2\times10^{13}$ W par joule) ; $E_\ell$ et $E_f$ établis en fonction de $P$, $D$, $f'$. La comparaison $E_c$/$E_f$ est récupérée par la donnée indépendante de Q9, $U_p=\langle W_c\rangle\simeq60$ eV : $E_f\simeq9\times10^{10}$ V/m et $E_f/E_c\simeq0{,}15$. Aucune valeur du tableau n'est supposée. |
| Q6–Q7 | Tracé de la figure ii.b (puits déformé) partiellement dégradé | Le sens du champ est déduit de la condition « sortie facilitée vers les $x>0$ » (champ dirigé vers les $x<0$) ; position et hauteur du sommet de barrière calculées analytiquement, sans exploiter le tracé. |
| Q17 | Schéma géométrique (front d'onde, points $M_0$, $M$) dégradé | L'orientation de $y$ (projection de la direction incidente sur la surface) est explicitée ; l'orientation inverse change le signe des termes en $y\sin\beta$, pas la droite d'émission ni la direction spéculaire de cohérence. |
| Q20 | Pics spectraux de la figure iv.b (graduations 12–19 et épaisseurs 10–100 nm lisibles, pics non) | Formules d'inversion complètes : rang de coupure $H_\delta$ → $L=(\delta/2)[(18{,}7/H_\delta)^2-1]$ → $\theta_e=(m_i/Zk_B)(L/T)^2\simeq9{,}5\times10^4(L/1\ \mathrm{nm})^2$ K. L'échelle $\theta_e\sim10^6$ K est annoncée comme **conditionnelle** (dernières raies dans la plage graduée 12–19), ce n'est pas une lecture de pics. |
| Q21 | Mêmes spectres iv.b illisibles | Les deux lois de $\omega_{L,\max}(\delta)$ sont établies ; le test de discrimination (constance de $L$ vs de $L\sqrt{\delta}$) est donné sans trancher, la seule tendance lisible dans le texte (coupure croissante avec $\delta$) étant commune aux deux modèles. |

## Points de physique vérifiés

- **Q2–Q7** : $-W_0\simeq14$ eV est le niveau d'énergie **mécanique** de l'état fondamental (le document ii l'appelle « énergie potentielle négative $-W_0$ » ; le fond du puits vaut $-2W_0$ en potentiel). Le seuil de suppression de barrière s'obtient en égalant le sommet $-2\sqrt{AeE_{f,i}}$ au niveau $-W_0$, d'où $E_{f,i}=W_0^2/(4Ae)=E_c/16\simeq3{,}5\times10^{10}$ V/m et $\lvert\tilde x_0\rvert=4a_0$ au seuil.
- **Q6, Q9** : le potentiel laser est conservatif à instant fixé seulement si $v\ll c$ (terme magnétique $v/c$). La moyenne retenue $\langle W_c\rangle=U_p=e^2E_f^2/(4m\omega_0^2)$ est l'énergie pondéromotrice ; à phase de départ fixée, la moyenne temporelle contient en outre le terme de dérive $U_p[1+2\sin^2(\omega_0t_i)]$ — les deux ont été distinguées dans le guidé.
- **Q9** : le photon de recombinaison emporte l'énergie cinétique de retour plus l'énergie de liaison : $h\nu_{\max}\simeq3{,}2U_p+W_0\simeq2{,}1\times10^2$ eV, $\nu_{\max}\simeq5\times10^{16}$ Hz, $\delta T\sim1/\nu_{\max}\simeq20$ as ; la coupure du peigne est de rang $\nu_{\max}/\nu_0\simeq1{,}3\times10^2$.
- **Q11–Q14** : dans la zone neutre le champ est constant (non nul), $neX/\varepsilon_0$ ; la réflexion a lieu là où $n_e=n_c$ (incidence normale) ou $n_e=n_c\cos^2\beta$ (oblique, $k_y$ conservé par invariance de translation) ; le logarithme de $x_c$ n'est valide que sur la rampe ($x\ge-3L$), un saut déjà surcritique en $-3L$ réfléchissant dès le bord.
- **Q15–Q17** : la dérivée spatiale de la phase à $t$ fixé comporte les deux termes $\omega_p'(x)(t-t_0)$ et $-\omega_p t_0'(x)$ ; la condition d'émission $t-t_0=2L/v$ n'est satisfaite que pour $v>0$ (paquet entrant). La droite d'émission $x+(v\sin\beta/c)y=vt-5L$ est parallèle à la nappe d'électrons, en arrière de $2L$ ; la compensation du retard $\sin\beta\,\mathrm dy/c$ par le trajet optique dans la direction spéculaire fonde la cohérence (ECS). Spectre : harmoniques entières (paires et impaires, sans la symétrie de demi-période de Q10), coupure $\simeq\omega_{\max}$.
- **Q18–Q21** : l'invariance de température repose sur la détente libre isolée d'un gaz parfait ($\Delta U=0$) et concerne une feuille donnée ; elle n'impose rien aux comparaisons entre feuilles d'épaisseurs différentes. La conservation du nombre d'électrons par unité de surface compte les **deux** queues exponentielles : $n_{L,\max}=n_{0,\max}\delta/(\delta+2L)$. Dans le second modèle, $\theta_e\propto1/\delta$ et $L\propto\delta^{-1/2}$, d'où l'exposant $3/2$ dans $\omega_{L,\max}$.

## Compteurs

Les 21 questions ont une solution dans chacune des deux versions ; aucune n'est entièrement omise. Les sous-demandes restant limitées par des données absentes de l'extraction concernent Q3, Q20 et Q21.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0
