# Comparaison de corrigés — X-ENS Maths A MP 2022

*Juge : claude-opus-4-8 (effort high) — 2026-06-11T02:00:02*  
*Corrigé A = **opus-high**, Corrigé B = **fable-high** (anonymisés pour le juge)*

## Verdict global

- **Gagnant : opus-high**  
- Score opus-high : **88** / Score fable-high : **85**

> Deux corrigés de très haute qualité, quasi jumeaux dans leur architecture, leur fidélité exemplaire au rapport du jury et leur complétude. Le Corrigé B est même légèrement supérieur sur le plan de la clarté (lemme factorisant) et du strict respect du programme (chemins explicites en 15, caractérisation autonome en 13a, évitant le recours à $SO(V)$). Cependant le critère prioritaire est l'exactitude mathématique : le Corrigé B publie une erreur de signe avérée en 8b ($e_1+w=n$ au lieu de $e_1-w=n$ dans l'opération de colonne), alors que le Corrigé A est exempt d'erreur mathématique (sa seule faiblesse étant une étape hors-programme non signalée en 15, qui n'est pas une erreur). Conformément à la règle « une seule erreur mathématique prime sur toute qualité de forme », le Corrigé A l'emporte de justesse. Recommandation : corriger le signe en 8b de B (le résultat final y est correct) ; signaler ou supprimer le recours à $SO(V)$ en 15 de A.

## Notes par dimension

| Dimension | opus-high | fable-high | Gagnant |
|---|:--:|:--:|---|
| Exactitude mathématique | 9 | 7 | opus-high |
| Fidélité au rapport du jury | 9 | 9 | égalité |
| Respect du périmètre programme | 8 | 9 | fable-high |
| Complétude | 9 | 9 | égalité |
| Concision et clarté pédagogique | 8 | 9 | fable-high |
| Qualité des commentaires du correcteur | 9 | 9 | égalité |

### Justifications par dimension

- **Exactitude mathématique** (opus-high) — Le Corrigé A ne présente aucune erreur mathématique repérée : toutes les démonstrations (notamment 8b par multilinéarité, 9b, 13a par cas d'égalité de Cauchy-Schwarz, 14b par extraction) sont correctes. Le Corrigé B contient en revanche une erreur de signe avérée en 8b : l'opération de colonne est écrite $C_1\leftarrow C_1+\sum\lambda_j C_j$ avec la conclusion fausse $\langle e_i,e_1+w\rangle=\langle e_i,n\rangle$, alors que $e_1+w=n+2w\neq n$ (il fallait soustraire, $e_1-w=n$). Le résultat final est juste mais l'étape publiée est erronée. Critère prioritaire : une erreur prime sur la forme.
- **Fidélité au rapport du jury** (égalité) — Les deux corrigés citent fidèlement et exactement les statistiques (2272 copies, 8,06/20, 6,59/20 internationaux, ~100 copies >14, 12 à 20/20) et reprennent à bon escient les mises en garde du rapport question par question (1a borne atteinte, 7a matrice non inversible, 8b décomposition du projeté, 10b colonne nulle, 14b extraction). Aucune remarque inventée détectée des deux côtés.
- **Respect du périmètre programme** (fable-high) — Le Corrigé A invoque en 15 la connexité par arcs de $SO(V)$ comme un fait acquis sans la signaler ni en proposer une voie au programme (de plus l'étape est en réalité superflue, puisque $\Omega_p(f)=\Omega_p(u)$ exactement pour des bases orthonormées de même orientation). Le Corrigé B construit explicitement tous les chemins (retournement via vecteur normal, rotations simultanées dans les plans $W_k$) en restant strictement dans le cadre MP, sans recours à un résultat extérieur.
- **Complétude** (égalité) — Les deux corrigés traitent l'intégralité des questions (1 à 15) avec une profondeur calibrée sur la difficulté, consacrant le plus de soin aux questions peu réussies signalées par le jury (3b, 8b, 9b, 13a, 14b, 15).
- **Concision et clarté pédagogique** (fable-high) — Les deux rédactions sont claires et structurées (cartes stratégiques, mise en évidence des résultats). Le Corrigé B introduit un lemme préliminaire factorisant l'expansion multilinéaire alternée (réutilisé en 7a, 7b, 10a), ce qui évite les répétitions et clarifie l'architecture. Léger avantage à B.
- **Qualité des commentaires du correcteur** (égalité) — Commentaires utiles, ciblés et fidèles au rapport dans les deux corrigés : pièges récurrents (norme 1 en 4a, $p\neq d$ en 7b, transposition en 6b), méthodes attendues et hiérarchie des difficultés sont restituées avec précision.

## Erreurs critiques repérées

- **fable-high**, Q8b — Erreur de signe dans l'opération élémentaire sur le déterminant de Gram : B écrit $C_1\leftarrow C_1+\sum_{j\geq2}\lambda_j C_j$ et affirme que la première colonne devient $(\langle e_i,e_1+w\rangle)_i=(\langle e_i,n\rangle)_i$. Or $n=e_1-w$, donc $e_1+w=n+2w\neq n$ ; il fallait soustraire ($C_1\leftarrow C_1-\sum\lambda_j C_j$) pour obtenir $\langle e_i,e_1-w\rangle=\langle e_i,n\rangle$. Le résultat final est correct mais l'étape démonstrative publiée est fausse.
- **opus-high**, Q15 — Non pas une erreur mathématique mais une faiblesse : recours en 15 (étape 2) à la connexité par arcs de $SO(V)$, fait non au programme MP, invoqué sans justification ni signalement — étape de surcroît inutile puisque $\Omega_p(f)=\Omega_p(u)$ pour deux bases orthonormées de même orientation.

## Questions discriminantes

- **Q2** → égalité : Les deux mènent la récurrence, exhibent un vecteur unitaire commun donnant sup=1 et concluent par le cas d'égalité de Cauchy-Schwarz. Rédactions correctes et équivalentes.
- **Q3b** → égalité : Argument variationnel identique (perturbation admissible $u_k(t)$, annulation de la dérivée en un maximum intérieur, $f'(0)=\langle u_l,u_k'\rangle$). Tous deux exploitent correctement la maximalité, point sanctionné par le jury.
- **Q8b** → opus-high : A décompose $e_1=\mathrm{pr}(e_1)+w$ et conclut par multilinéarité/annulation alternée, sans erreur. B suit une voie par opérations élémentaires entachée d'une erreur de signe ($e_1+w=n$ faux). A est mathématiquement irréprochable ici.
- **Q13a** → fable-high : Les deux sens sont corrects des deux côtés. A passe par le cas d'égalité de Cauchy-Schwarz dans $A_p$ puis ramène à l'égalité de 9b et à 4c (valide mais demande de retracer finement l'égalité de 9b). B établit une caractérisation $(\ast)$ de $V^\perp$ par les zéros de $\Omega_p(e)$, plus autonome et directe.
- **Q14b** → égalité : Même critère séquentiel, extractions successives sur les frames orthonormés via compacité de la sphère unité de $E$, orthonormalité de la limite par continuité du produit scalaire, continuité de $\Omega_p$. Corrects et équivalents.
- **Q15** → fable-high : Les deux sens sont justes. Mais B construit explicitement tous les chemins (retournement et rotations dans les $W_k$) en restant dans le programme, tandis que A s'appuie sur la connexité de $SO(V)$ (hors-programme, non signalée et redondante). B est plus rigoureux et self-contained.

---

*Avertissements : (1) le juge est lui-même un des modèles comparés — biais de préférence possible ; (2) ordre A/B fixe — pour neutraliser un biais de position, relancer en inversant les deux corrigés.*
