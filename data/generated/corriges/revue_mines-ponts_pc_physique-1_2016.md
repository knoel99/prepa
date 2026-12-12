# Revue — Mines-Ponts PC — Physique 1 2016

Les deux corrigés (brut et guidé) comportent les **19 questions** du sujet, dans la numérotation exacte (Q1–Q19, parties I à III). La source disponible est l'extraction textuelle du sujet (`data/sources/annales/mines-ponts_pc_physique-1_2016/sujet.txt`) ; les figures 1 à 6 y sont des images non OCRisées. Aucune copie de candidat, aucun corrigé officiel ni rapport de jury de la session n'a été fourni.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q2, Q3, Q9 | Tracé de la charge de la figure 2 | Forme du forçage donnée par le texte ($\vec{F}(t) = \vec{F_0} + \vec{F_1}\cos(2\pi f t)$, $F_1 = 0{,}4F_0$, selon $-\vec{u_x}$) ; la période $\approx 0{,}5$ s de la charge combinée est une lecture de l'axe des temps 0–2 s, signalée comme telle. |
| Q5 | Courbe 1 de la figure 3 (Bode, axe 4–20 rad/s) | Méthode : pic de gain → $\omega_0$, hauteur du pic (gain normalisé $1/(2\xi)$, Q4) ou largeur à −3 dB ($\Delta\omega \approx 2\xi\omega_0$) → $\xi$. Ordres de grandeur retenus : $\omega_0 \approx 5$ rad/s (soit $f_0 \approx 0{,}8$ Hz, cohérent avec « fréquences de l'ordre du hertz » écrit dans le texte) et $\xi \approx 5\times10^{-2}$. La normalisation en dB du gain tracé est une hypothèse de lecture, signalée dans les deux corrigés. |
| Q8 | Tracés des quatre spectres de la figure 4 | Calcul exact de $f_e = N/T$, $\Delta f = 1/T$, $f_N = N/(2T)$ pour chaque fenêtre (179, 26, 89, 9 s) ; diagnostic de repliement pour les spectres 1 et 3 ($f_N < 2$ Hz), résolution insuffisante pour le spectre 4, spectre 2 retenu comme le plus pertinent. Fréquence caractéristique $f_{\text{marche}} \approx 2$ Hz, ordre de grandeur déductible de la période $\approx 0{,}5$ s lue sur la figure 2 et de la fréquence de pas usuelle ; la position exacte du pic est une lecture graphique. |
| Q18 | Modes a à h de la figure 6 | Critère déductible du texte : les modes de la poutre en appui simple sont les $\sin(n\pi x/L)$, caractérisés par des nœuds aux deux extrémités ; $n = 1 +$ nombre de nœuds intérieurs. L'identification lettre par lettre des modes a–h n'est pas faite (figure illisible) : aucun mode n'est nommé arbitrairement. |

## Conventions et contrôles

- **Q1–Q3 :** axe $Ox$ vertical ascendant, $O$ au sol, $\ell = x$ ; la position d'équilibre $\tilde{x} = \ell_0 - mg/k$ absorbe le poids, le changement $Y = X + F_0/(m\omega_0^2)$ absorbe la charge statique du piéton. La fonction de transfert est écrite avec le signe $-$ (forçage selon $-\vec{u_x}$) : $H(\Omega) = -1/(\omega_0^2(1-\Omega^2+2i\xi\Omega))$ ; seul le module intervient en Q4–Q5.
- **Q2 :** la force de vent $\beta\dot{x}\vec{u_x}$ s'oppose au frottement $-\alpha\dot{x}\vec{u_x}$ ; le seuil d'instabilité est $\beta > \alpha$ (amortissement effectif négatif). Aucun signe inversé.
- **Q11–Q13 :** la force de traction $F(x,t) = ES\,\partial X/\partial x\,\vec{u_x}$ est celle exercée par la partie droite sur la partie gauche (énoncé) ; l'équation des ondes obtenue est $\partial_t^2 X = (E/\rho)\partial_x^2 X$, et pour la corde $\partial_t^2 y = (T_0/\mu)\partial_x^2 y$ avec $T_0$ indépendant de $x$. Cohérence dimensionnelle vérifiée ($[E] = $ Pa ; $c_\ell = \sqrt{T_0/\mu}$ en m/s).
- **Q15–Q17 :** 6 constantes d'intégration par mode (4 pour $f$, 2 pour $g$), fixées par 4 conditions aux limites + 2 conditions initiales ; appui simple → $A = C = D = 0$ et $\beta_n = n\pi/L$, d'où $\omega_n = (n\pi/L)^2\sqrt{IE/(\rho S)}$. Cohérence : $f_n \propto n^2/L^2$.
- **Q19 :** $S = 4{,}28$ m², $I = bh^3/12 = 0{,}408$ m⁴, $\sqrt{IE/(\rho S)} \approx 1{,}56\times10^3$ m²·s⁻¹ ; fréquences verticales par travée recalculées (0,50/2,00 Hz pour 70 m ; 0,12/0,47/1,06/1,89 Hz pour 144 m ; 0,21/0,84/1,89 Hz pour 108 m) ; modes latéraux avec $I_{\mathrm{lat}} = hb^3/12$, fréquences × $b/h = 3{,}74$, dont 0,79 Hz pour la travée de 108 m — cohérent avec le $\omega_0 \approx 5$ rad/s de Q5 et les « fréquences de l'ordre du hertz » de l'énoncé.
- **Forme :** en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide, `### Q<n>` puis `#### Solution` pour chaque question, `> [!INDICATION]` avant chaque solution du guidé, une seule relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, pas de caractère de contrôle. Le guidé fait environ 1,3 fois la taille du brut.
- Pas d'erreur majeure ou mineure identifiée dans les résultats déductibles du texte. Les limites documentaires sont comptées à part : une question est comptée ci-dessous lorsque la valeur ou l'identification demandée ne peut pas être entièrement livrée faute de figure lisible, même si la méthode est donnée.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 3
