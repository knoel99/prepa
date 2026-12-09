# Revue du corrigé — X PC, Physique A, 2022

- **Source et couverture.** Les 40 questions (Q1–Q40, parties I–IV et sous-parties III A, III B, III C, IV A, IV B) sont traitées dans le brut et dans le guidé, dans la numérotation exacte du sujet, chaque question avec sa section `#### Solution`. La source est l'extraction textuelle du sujet (`data/sources/annales/x_pc_physique-a_2022/sujet.txt`) ; aucune copie de candidat, aucun corrigé officiel ni rapport de jury n'a été fourni, et aucune appréciation ni citation n'est attribuée au jury.
- **Figures illisibles.** Les figures 1, 2 et 3 sont des images sans texte dans la source. Les questions qui s'y appuient ont été traitées par la méthode et la réponse déductible du texte de l'énoncé ; aucune valeur non déductible n'a été inventée.

## Lectures qui ne peuvent pas être achevées

| Questions | Élément manquant | Résultat conservé |
|---|---|---|
| Q10 | Tracé de la figure 1 (valeurs de $D^*$) | Justification par ordre de grandeur : $D^* = c/A^2$ avec $c = 5{,}5$ mm³ donné dans la légende textuelle, donc $D^*$ de l'ordre du mm au cm, très inférieur à $H \approx 10$ m ($P_1 \approx P_0$) ; et $2/\Gamma \ll 1$ avec $\Gamma^2 = 2HA^2/c \gtrsim 10^3$ ($|P-P_1| \ll P_1$). Réponse « oui, justifiées » déductible du texte. |
| Q11 | Tracé de la figure 1 | Calcul complet à partir de la légende ($c = 5{,}5$ mm³ = $2Hg^2/\omega^4$) : $\omega \approx 7{,}7\times10^2$ rad/s, $f \approx 120$ Hz, ordre de grandeur $10^2$ Hz. |
| Q15 | Courbes de la figure 3 (amplitude $A_l/A$ et déphasage) | Méthode complète : pic de résonance → $\omega_0$ (déphasage $-90°$), hauteur du pic $A_l/A \approx Q$ ou largeur $\Delta\omega = \omega_0/Q$. **Aucune valeur numérique de $\omega_0$ ni de $Q$ n'est donnée** : non lisible dans la source textuelle. |
| Q31 | Position numérique du pic sur la figure 3 | Réponse déductible sans lecture chiffrée : $\omega = \omega_0$ (résonance), où $A_l$ est maximale ($A_l \approx QA$) et $L^*$ maximale. Aucune valeur numérique de $\omega_0$ n'est donnée. |

## Conventions et contrôles

- **Signes de l'équation (1) (Q17) et de l'équation (3) (Q25).** Dans l'extraction textuelle, les signes de $v_x$ et $v_z$ sont ambigus (signes non conservés). La solution retient la convention de signes qui rend le champ incompressible et irrotationnel et satisfait les conditions aux limites à la surface et au fond ($v_x = -\dot\xi e^{kz}\sin kx$, $v_z = +\dot\xi e^{kz}\cos kx$) ; les énergies de Q19–Q22 et le module de l'amplitude de Q26 sont indépendants de cette convention. De même, l'équation (2) de l'énoncé est reprise telle quelle (au signe près selon l'orientation de $Z$ et $h$).
- **Q8 :** $D^*$ obtenue en annulant la poussée d'Archimède moyenne (le poids de l'air de la bulle est négligé devant la poussée, $\rho_{\rm air}/\rho_l \sim 10^{-3}$).
- **Q10 :** la justification de $|P-P_1|\ll P_1$ passe par le résultat de Q9 ($2/\Gamma$) et par l'identification $c = 2Hg^2/\omega^4$ ; elle est cohérente avec le $f \approx 120$ Hz de Q11 ($\Gamma \sim 10^2$ pour $A \sim$ mm).
- **Q33 :** le déplacement $\varepsilon$ est compté vers le haut ($D = D_0-\varepsilon$, $\varepsilon < D_0$) ; le résultat $B = \rho_l g s$ est indépendant du signe de $\varepsilon$ (il n'intervient qu'en $\varepsilon^2$).
- **Q37 :** intégration de $\ddot z = \alpha\ddot Z$ avec des grandeurs oscillantes de moyenne nulle (constantes d'intégration nulles) ; cas limites $\bar D = 0$ ($\alpha = 1$) et $\bar D = D_0$ ($\alpha = 0$) discutés.
- **Q40 :** amplitude $A_l$ (et non $A$) conformément à l'indication de Q28 ; à la résonance choisie en Q31, $A_l \approx QA$ est aussi l'amplitude du mouvement de la couche liquide dans le référentiel terrestre, ce qui rend le résultat robuste. La condition $h_0 < (\rho_l/\rho_f)A_l^2\omega^2/(2g)$ et la position d'équilibre (immersion $D_0 = h_0\rho_f/\rho_l$ sous l'interface inférieure) découlent du signe de la raideur totale.
- **Cohérence interne contrôlée** : Q11 ($f\sim10^2$ Hz) cohérent avec Q10 ($\Gamma\gg1$) ; Q30 $L^* = \pi A_l^2\omega^2/(2g)$ ; Q39 $\omega'^2 = g/D_0 + A^2\omega^2/(2D_0^2)$ ; Q40 condition sur $h_0$ cohérente avec Q32 ($D_0 = h_0\rho_f/\rho_l$).
- **Mise en forme contrôlée** : en-têtes conformes, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, `### Q<n>` puis `#### Solution` pour chacune des 40 questions, `> [!INDICATION]` avant chaque solution du guidé, une seule relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand` ni TikZ, résultats finaux encadrés. Le guidé fait environ 1,34 fois la taille du brut (≥ 1,2 requis).
- Pas d'erreur majeure ou mineure identifiée dans les résultats déductibles. Les limites documentaires sont comptées à part : une question est comptée ci-dessous lorsque la valeur numérique demandée ne peut pas être livrée faute de figure lisible, même si la méthode est donnée.

erreurs_majeures : 0  
erreurs_mineures : 0  
questions_non_traitees_source : 1
