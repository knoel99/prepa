# Revue — HEC Option scientifique — Mathématiques II 2003

**Périmètre.** Les deux corrigés couvrent l'intégralité du sujet extrait en texte : le préliminaire et les quatre parties, soit 13 questions numérotées Q1 à Q13 dans les deux fichiers. Aucun rapport de jury n'a été consulté. Aucune figure n'a été produite (aucun fichier SVG), la courbe de la question de la partie I.1 étant décrite en texte à partir de l'étude des variations.

**Limites de la source et décisions de lecture.** L'extraction textuelle du sujet est fortement dégradée par endroits (OCR des formules, notations dégradées). Les lectures retenues, chacune cohérente avec le reste du problème, sont les suivantes :

- **Préliminaire 2.b** : « On pose Z := (√2)U » illisible ; lu **Z := U²**, seule lecture cohérente avec la formule demandée $\varphi_Z(s) = (1-2s)^{-1/2}$ et avec la question I.3.a ($U^2$ et $X_1$ de même loi) ;
- **Préliminaire 3.b, seconde partie** : « D_{Z_ν}, φ_{Z_ν} » illisible ; lu **D_{2X} et φ_{2X}** (le « 2 » étant OCR-isé en « Z »), ce qui s'enchaîne naturellement avec la règle affine de 3.a : $D_{2X} = \left]-\infty,\frac12\right[$, $\varphi_{2X}(s) = (1-2s)^{-\nu}$ ;
- **Partie I.3** : « Z_i := √2 U_i » illisible ; lu **Z_i := U_i²** ; I.3.a lue « X_1 et U² sont de même loi » ;
- **Partie I.4** : « S² := (1/(n-1)) Σ (T_i − T̄)² » reconstituée (estimateur classique de σ²) ; I.4.b : $q_{\alpha,n} > 0$ tel que $\mathbb{P}(W_{n-1} \le q_{\alpha,n}) = 1-\alpha$ et intervalle $\left[\frac{(n-1)S^2}{q_{\alpha,n}}, +\infty\right[$ ;
- **Partie II.1.a** : lu $\mathbb{E}(U^3) = 0$ et $\mathbb{E}(U^4) = 3$ pour $U \sim \mathcal{N}(0,1)$ ;
- **Partie III.2** : « H_n := U_1² + … + U_{n+2K}² » reconstituée — confirmée par la loi conditionnelle $W_{n+2k}$ demandée en a) et par la formule de c) $\exp(2\lambda s/(1-2s))$ ;
- **III.2.e** : lue $\mathbb{E}(1/H_n) = \mathbb{E}\left(\frac{1}{n-2+2K}\right) = \sum_{k\ge0} \frac{1}{n-2+2k}\frac{\lambda^k e^{-\lambda}}{k!}$ ; l'OCR « 2+2K » est cohérent avec « n−2+2K », seule valeur correcte puisque $\mathbb{E}(1/\chi^2(m)) = 1/(m-2)$ pour $m \ge 3$ ;
- **Partie IV.2** : $K \sim \mathcal{P}(b_0/2)$ (mélange de Poisson de la partie III avec $n=p$, $\lambda_n = b_0$) ; identité admise de type lemme de Stein $\mathbb{E}\left(\frac{\langle\hat\theta-\theta,\hat\theta\rangle}{\hat b_0}\right) = (p-2)\,\mathbb{E}\left(\frac{1}{p-2+2K}\right)$ ; l'OCR « p+2K » est lu **p−2+2K**, seule lecture compatible avec III.2.e ;
- **Partie IV.2.b** : condition $0 < c < 2(p-2)$ et optimum $c = p-2$, lus sur le trinôme $c^2 - 2c(p-2)$.

**Question I.1 (courbe de $f_{X_r}$).** Aucune figure n'est présente dans l'extraction textuelle ; l'allure est décrite en texte (décroissante pour $r=1,2$, en cloche de sommet $r-2$ pour $r \ge 3$). Rien n'a été inventé ; la limite est signalée ici et dans la présentation des deux corrigés.

**Vérifications internes effectuées.** Cohérence $\varphi_{X_r}(s) = \varphi_{X_r/2}(2s)$ (Q5) ; unicité appliquée sur l'intervalle ouvert $]-\infty,\frac12[$ (Q6, Q11.d) ; Q11.d retrouve bien $\chi^2(n,2\lambda)$ par comparaison avec Q9.b ; le signe de $c(c-2(p-2))$ redonne $0<c<2(p-2)$ et le minimum en $c=p-2$ (Q13.b) ; la formule $(*)$ est vérifiée numériquement sur l'exemple de Q10. Aucune erreur majeure détectée dans les corrigés ; les points ci-dessus sont des décisions de lecture de la source, pas des erreurs de rédaction.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
