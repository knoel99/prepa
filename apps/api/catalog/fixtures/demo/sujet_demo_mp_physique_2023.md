# Épreuve de Physique — Démo MP 2023

> **Document de démonstration.** Ce sujet illustre le fonctionnement du site sur une
> seconde matière (rendu LaTeX, PDF, copie de la source).

**Durée : 4 heures.**

## Partie I — Oscillateurs mécaniques couplés

Deux masses identiques $m$ glissent sans frottement sur un axe horizontal. Elles sont
reliées aux parois par deux ressorts de raideur $k$, et entre elles par un ressort de
raideur $k'$. On note $x_1(t)$ et $x_2(t)$ les écarts à l'équilibre.

**Question 1.** Établir les équations du mouvement :

$$m \ddot{x}_1 = -k x_1 + k'(x_2 - x_1), \qquad m \ddot{x}_2 = -k x_2 - k'(x_2 - x_1).$$

**Question 2.** On pose $s = x_1 + x_2$ et $d = x_1 - x_2$. Montrer que $s$ et $d$
oscillent aux pulsations propres

$$\omega_s = \sqrt{\frac{k}{m}}, \qquad \omega_d = \sqrt{\frac{k + 2k'}{m}}.$$

**Question 3.** Les deux masses sont lâchées sans vitesse depuis $x_1(0) = a$ et
$x_2(0) = 0$. Décrire le phénomène de **battements** lorsque $k' \ll k$ et exprimer la
période d'échange d'énergie entre les deux oscillateurs.

## Partie II — Analogie électrique

**Question 4.** Proposer un circuit constitué de deux mailles $LC$ couplées par un
condensateur $C'$, analogue au système mécanique. Expliciter la correspondance
$(m, k, k') \leftrightarrow (L, 1/C, 1/C')$.
