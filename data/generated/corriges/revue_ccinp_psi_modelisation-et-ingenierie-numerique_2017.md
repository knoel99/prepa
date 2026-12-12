# Revue — CCINP PSI Modélisation et ingénierie numérique 2017 (corrigé IA)

Relecture des deux corrigés (`corrige-brut_…`, `corrige-guide_…`) produits à partir de
`data/sources/annales/ccinp_psi_modelisation-et-ingenierie-numerique_2017/sujet.txt`
(extraction texte sans OCR, ~780 lignes lues en entier). Rédacteur : mistral-large-4 high,
vitesse non renseignée.

## 1. Périmètre

- Sujet : PSIMI06, épreuve spécifique PSI du concours CCINP, session 2017 (jeudi 4 mai,
  8 h – 12 h, calculatrices autorisées) ; 16 pages d'énoncé + 8 pages de document réponse ;
  **4 parties indépendantes**, **44 questions** — numérotation du sujet **Q1–Q24 puis Q31–Q50**
  (le saut Q25–Q30 est celui de la source extraite ; il est conservé tel quel dans les corrigés).
- Fichiers relus : `corrige-brut_ccinp_psi_modelisation-et-ingenierie-numerique_2017.md`
  (29 817 octets) et `corrige-guide_ccinp_psi_modelisation-et-ingenierie-numerique_2017.md`
  (39 966 octets, soit **1,34× le brut**, conforme au contrat ≥ 1,2×).

## 2. Vérifications de forme effectuées

- En-têtes exacts : `# CCINP PSI — Modélisation et ingénierie numérique 2017 · Corrigé` (brut)
  et `… · Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la
  signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut ET le guide ;
  titres de parties `## Partie I … IV` repris du sujet.
- Numérotation : `### Q1` … `### Q24`, `### Q31` … `### Q50`, chacun suivi d'un
  `#### Solution`, dans l'ordre du sujet, sans aucune question sautée (44/44 dans les deux
  fichiers).
- Guide : au moins un bloc `> [!INDICATION]` avant chaque `#### Solution` (44/44) ; blocs
  `[!METHODE]` / `[!PIEGE]` ajoutés quand ils apportent quelque chose ; rappels de cours
  (« Compléments de cours ») à chaque partie.
- LaTeX : aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; pas de matrice en
  environnement autre que ceux autorisés (aucune matrice utilisée ici) ; blocs `$$…$$` par
  paires ; **une seule relation par ligne de bloc** (pas de virgules ni `\quad` séparant
  plusieurs relations sur une même ligne) ; pas de caractère de contrôle (vérifié à
  l'écriture, encodage UTF-8).

## 3. Limite de la source : figures et DR illisibles (images sans texte)

L'extraction texte ne contient pas le contenu des figures suivantes : diagramme $(P,h)$
figure 3, figure 7 (démarrage), figure 10 (réponses temporelles PI/prédictif), figures 13–15
(enregistrements et cos φ = f(P)), DR1 (accéléromètres), DR3 (Bode), DR4 (programme ordre 1),
DR5 (programme PFC). Questions concernées et traitement retenu (méthode donnée, réponse
déductible du texte, **aucune valeur de figure ou de programme inventée**) :

| Question | Figure/DR illisible | Traitement retenu dans le corrigé |
|---|---|---|
| Q6 | figure 3 ($h_2-h_1$) | comparaison d'ordres de grandeur : $v^2/2 = 0{,}5$ J/kg négligeable devant $\Delta h_{12}$ de l'ordre de 10 kJ/kg |
| Q8 | figure 3 | méthode de lecture (isotherme passant par 1 vs isotherme de la cloche à $P_{bp}$) ; signe $>$ déduit de « surchauffé » |
| Q9 | figure 3 | méthode de lecture ; signe $<$ déduit de « sous-refroidi » |
| Q11 | figure 3 ($P_{hp}-P_{bp}$) | formule $\Delta T = -\Delta P/(\rho_3 c_l)$ avec $\rho_3 = 1{,}3{\times}10^3$ kg/m³ et $c_l \approx 1$ kJ/kg/K du texte ; $\Delta P \sim 10^6$ Pa (ordre de grandeur) $\Rightarrow |\Delta T| \approx 0{,}8$ K $< 1$ K |
| Q13 | figure 3 ($L_v$, $x_4$, $T_{sat}$) | méthode complète : $L_v = h_v - h_l$ lu dans la cloche, $T_4 - T_3 = -x_4 L_v/c_l$ par isenthalpie, à comparer à la lecture directe |
| Q16 | figure 3 ($h_i$) | formule $e = (h_1-h_4)/(h_2-h_1)$ ; valeur graphique non reproduite |
| Q20 | DR1 | méthode : $T$ entre deux maxima, $f = 1/T$ |
| Q22 | DR1 | conclusion de l'énoncé (translation suivant $\vec{x}$ prépondérante) + élément (piston) ; amplitudes non reproduites |
| Q31 | figure 7 | méthode : rapport des amplitudes de $u_{courant}$ (le 0,1 V/A s'élimine) |
| Q32 | figure 7 | formules : $E = 100\times$ amplitude $u_{tension}$ en RP (car $Y \gg r_\theta$) ; $r_\theta = \sqrt{E^2 - U_{dém}^2}/I_{dém}$ avec $Y = 9{,}7\ \Omega$ donné |
| Q37 | figures 13–14 | méthode : $U = 100\times$ amplitude, $I = $ amplitude$/0{,}1$, $\Delta\varphi = 2\pi\Delta t/T$, $\langle P\rangle = UI\cos\Delta\varphi/2$ ; difficultés listées |
| Q38 | figures 13–15 | méthode complète de propagation des incertitudes (terme de phase dominant via $\tan\Delta\varphi\,u(\Delta\varphi)$) ; barres d'erreur décrites |
| Q45 | figure 10 | commentaire qualitatif fondé sur l'énoncé (prédictif plus performant que le PI ; perturbation $+5\ ^\circ\text{C}$ à $t = 700$ s, consigne $-18\ ^\circ\text{C}$) |
| Q46–Q47 | DR4 | courbe théorique $s(t) = 100(1-\mathrm{e}^{-t/10})$ calculée ; principe de la récurrence d'Euler rappelé, points superposés |
| Q48 | DR5 | rôles des lignes (saturation de $MV$, ajout de $DV$) ; amplitude $+5\ ^\circ\text{C}$ et instant $t = 700$ s **déductibles de la légende de la figure 10** |
| Q49 | DR5 | $T_e = 1$ s déduit du tableau 1 (retard 60 s = 60 échantillons) ; $SP[801] = -18{,}0$, $Sm[801] \approx -19{,}8$, $CV[801] \approx -15{,}6$ **calculés** à partir des récurrences du modèle/processus (valeurs du tableau 1) ; $MV[801]$ : méthode (ligne PFC de DR5) donnée, valeur non reproduite |
| Q42–Q43 | DR3 | calculs exacts déductibles de la FTBO du texte : $\omega_c = 0{,}01417$ rad/s, $M_\varphi \approx 49{,}4^\circ$, $M_G \approx 6{,}9$ dB (K = 1) |

## 4. Vérifications numériques refaites à la relecture

- Q17 : $e_{Carnot} = 258{,}15/(293{,}15-258{,}15) = 258{,}15/35{,}00 = 7{,}376 \approx 7{,}38$. OK.
- Q24 : $k_{eq} = 4 \times 20 = 80$ N/mm $= 8{,}0{\times}10^{4}$ N/m. OK.
- Q43 : $\omega_c = 1{,}7/120 = 0{,}014167$ rad/s ; $\varphi(\omega_c) = -90^\circ - 50 \times 0{,}014167$ rad $= -90^\circ - 40{,}59^\circ$ ; $M_\varphi = 49{,}4^\circ$. $\omega_{180} = \pi/100 = 0{,}031416$ rad/s ; $|H| = 0{,}014167/0{,}031416 = 0{,}4509$ ; $M_G = 2{,}218$ soit $6{,}92$ dB. OK.
- Q44 : $M_G(K) = 6{,}92 - 20\log_{10}K \geq 12 \Rightarrow K \leq 10^{-5{,}08/20} = 0{,}557$ ;
  $M_\varphi(K) = 90^\circ - 40{,}59^\circ K \geq 45^\circ \Rightarrow K \leq 1{,}108$. Retenu $K = 0{,}557$ (gain liant), $M_\varphi = 67{,}4^\circ$. OK.
- Q46 : $s(10) = 100(1-\mathrm{e}^{-1}) = 63{,}21$ ; $s(20) = 86{,}47$ ; $s(30) = 95{,}02$ ; $s(50) = 99{,}33$. OK.
- Q49 : $Sm[801] = -19{,}798 + (1/120)(-22{,}3805 + 19{,}798) = -19{,}8195 \approx -19{,}8$
  (discrétisation exacte : $-19{,}8194$, idem à 3 chiffres significatifs). $S_{pre}[800] = -15{,}64 - 5 = -20{,}64$ ;
  $S_{pre}[801] = -20{,}64 + (1/120)(-20{,}859 + 20{,}64) = -20{,}6418$ ; $CV[801] = -15{,}6418 \approx -15{,}6$. OK.
- Q11 : $|\Delta T| = 10^6/(1{,}3{\times}10^3 \times 10^3) = 0{,}77$ K $< 1$ K. OK (ordre de grandeur, $\Delta P$ lu sur figure).

## 5. Points de vigilance / hypothèses rendues explicites

1. **Numérotation** : la source extraite passe de Q24 à Q31 (pas de Q25–Q30 dans `sujet.txt`) ;
   les corrigés conservent cette numérotation exacte (44 questions traitées).
2. **Q32** : la relation $E^2 = (r_\theta I)^2 + U^2$ (Pythagore, car $Z = -jY$ place $U$ et $I$ en
   quadrature) est utilisée plutôt que $r_\theta = (E-U)/I$, qui serait fausse ici — piège signalé
   dans le guide.
3. **Q49** : $T_e = 1$ s est déduit du tableau 1 (indice $800-60$ pour un retard de 60 s) et de la
   perturbation à $t = 700$ s ; les récurrences du modèle ($K_m = 1{,}7$, $T_m = 120$ s) et du
   processus ($K_{pro} = 1{,}7$, $T_{pro} = 120$ s, $DV = 5$) sont celles de l'énoncé. $Sm[801]$ et
   $CV[801]$ sont robustes au choix de la discrétisation (Euler ou exacte) à 3 chiffres
   significatifs. $MV[801]$ dépend de la ligne PFC du programme DR5 (image) : non reproduit.
4. **Q6** : $h_2 - h_1$ n'est pas lisible (figure 3 image) ; seule la comparaison d'ordres de
   grandeur ($\sim 10$ kJ/kg usuel pour une compression de R134a contre 0,5 J/kg) est donnée.
5. **Signes (Q1, Q8, Q9, Q13)** : déduits des définitions de l'énoncé (surchauffe > 0,
   sous-refroidissement < 0, chute de température en détente) — cohérents avec le deuxième principe.

## 6. Statut

- 44/44 questions traitées dans le brut et dans le guide, dans la numérotation du sujet.
- 0 erreur majeure relevée ; les points de la section 3 sont des limites de la source (images
  non OCR-lisibles), traitées par la méthode et les réponses déductibles du texte — aucune
  valeur de figure ou de programme inventée.
- Questions non valorisables numériquement sans les images (liste section 3) : méthode et
  réponse déductible fournies, limite signalée.
