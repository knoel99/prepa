# Revue — mines-ponts_mpi_maths-2_2023

Relecture des deux corrigés (`corrige-brut_…`, `corrige-guide_…`) produits pour l'épreuve
Mines-Ponts MPI Maths 2 2023 (« Fonction de Wallis », 22 questions en 5 parties), à partir de la
source `data/sources/annales/mines-ponts_mpi_maths-2_2023/sujet.txt` (extraction texte du PDF).

## 1. Contrat de forme

- En-têtes conformes : `# Mines-Ponts MPI — Maths 2 2023 · Corrigé` (brut) et `· Corrigé guidé`
  (guide), suivis de la ligne non officielle et de la signature
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guide.
- Gabarit à questions respecté : titres de parties en `##`, `### Q1` … `### Q22` dans l'ordre et
  la numérotation exacts du sujet, `#### Solution` pour chacune ; aucune question sautée.
- Guide : `> [!INDICATION]` (1 à 3 par question, graduées, sans le résultat) avant chaque
  `#### Solution` ; blocs `[!METHODE]` / `[!PIEGE]` quand ils apportent quelque chose ;
  rappels de cours en tête de partie et « Compléments de cours » en fin de partie.
- Taille : brut ≈ 22,0 Ko, guide ≈ 36,4 Ko, soit un ratio ≈ 1,66 ≥ 1,2.
- LaTeX : aucun `\begin{align}` nu, aucun `\newcommand`, aucun TikZ ; pas de matrice (inutile
  ici) ; `$$…$$` toujours par paires ; une seule relation par ligne dans les blocs display ;
  pas de chaîne de `=` ou de `\quad` enchaînés sur une ligne. Aucun caractère de contrôle
  (les artefacts `\u0010`/`\u0011` de l'extraction du sujet n'ont pas été repris).
- Pas de bloc `[!INDICATION]` dans le brut. Pas de meta.json produit (hors périmètre demandé).

## 2. Limites de la source et choix de lecture

- **Q2** : l'extraction porte « ∀n ∈ N » avec second membre $1/n^{2}$ ; en $n=0$ le membre de
  droite n'est pas défini, l'énoncé vise donc $n\ge1$ (N*). Corrigé rédigé pour $n\ge1$,
  précision notée dans la solution.
- **Q11** : la formule extraite se lit $(-1)^{n}D_{n}=\int_{0}^{+\infty}\frac{u^{n}}{\sqrt{e^{2u}-1}}du$
  (la racine porte sur $e^{2u}-1$). Vérifiée numériquement pour $n=1 :
  $\int_{0}^{\infty}\frac{u}{\sqrt{e^{2u}-1}}du=\frac{\pi}{2}\ln2=-D_{1}$.
- **Q15** : l'extraction est « ∫₀^π Ψ(x) dx = 4π ln( (a+b)/2 )^{!!2} + 2πσ(ρ²) » ; le « !!2 »
  est un artefact de l'exposant 2. La lecture cohérente (vérifiée par le calcul : les termes
  croisés s'annulent par orthogonalité et il reste $\pi c^{2}+2\pi\sigma(\rho^{2})$ avec
  $c=2\ln\frac{a+b}{2}$) est $\int_{0}^{\pi}\Psi(x)^{2}dx=4\pi\ln^{2}\frac{a+b}{2}+2\pi\sigma(\rho^{2})$.
  C'est cette lecture qui est corrigée ; sans le carré sur $\Psi$, l'égalité serait fausse
  ($\int_{0}^{\pi}\Psi dx=2\pi\ln\frac{a+b}{2}$).
- **Q16** : le domaine $\ ]0,\pi]$ inclut $t=\pi$, où $\sin t=0$ ; la limite simple y vaut
  $-\infty=2\ln\sin\pi$ au sens étendu. Signalé dans la solution.
- **Figures** : le sujet ne comporte pas de figure ; le graphe demandé en Q8 est décrit en
  texte et par un bloc ` ```text ` (autorisé par la doctrine), aucune image n'est inventée.
- Aucune invention : toutes les formules et valeurs du corrigé sont déduites de l'énoncé.

## 3. Vérifications mathématiques ponctuelles

- Q2 : $\int_{0}^{\pi}t\cos(nt)dt=\frac{(-1)^{n}-1}{n^{2}}$, $\int_{0}^{\pi}t^{2}\cos(nt)dt=\frac{2\pi(-1)^{n}}{n^{2}}$
  (IBP deux fois) ; $\alpha=\frac{1}{2\pi}$, $\beta=-1$ donnent bien $1/n^{2}$. Noyau de Dirichlet
  conforme. Test numérique de Q13 ($a=1,b=2,x=\pi/4$) : $\Psi'(\pi/4)=6/5$ = somme de la série.
- Q3 : $\sigma(1)=\pi^{2}/6$ (cohérent avec la valeur connue de $\zeta(2)$).
- Q4 : l'IBP donne bien $(x+1)f(x)=(x+2)f(x+2)$ ; test en $x=0$ : $f(0)=\frac{\pi}{2}$, $2f(2)=2\cdot\frac{\pi}{4}=\frac{\pi}{2}$.
- Q7 : $f(n)f(n+1)=\frac{\pi}{2(n+1)}$ (test $n=0$ : $\frac{\pi}{2}\cdot1=\frac{\pi}{2}$) ; $f(x)\sim\sqrt{\pi/(2x)}$
  (cohérent avec l'asymptotique classique des intégrales de Wallis).
- Q10 : $f'(0)=-\frac{\pi}{2}\ln2\approx-1{,}0888$ (valeur classique de $\int_{0}^{\pi/2}\ln\sin$) ;
  $f'(1)=\ln2-1\approx-0{,}3069$.
- Q11 : $D_{n}\sim(-1)^{n}n!$ justifié par la coupure en $\sqrt n$ et la concentration de
  $u^{n}e^{-u}$ en $u=n$.
- Q16 : $f''(0)=D_{2}=\frac{\pi^{3}}{24}+\frac{\pi}{2}(\ln2)^{2}\approx2{,}0466$, valeur classique de
  $\int_{0}^{\pi/2}\ln^{2}(\sin t)dt$ ; cohérence : $8D_{2}=4\pi(\ln2)^{2}+\pi^{3}/3$.
- Q17 : Cauchy-Schwarz sur $1$ et $\ln\sin t$ pour $ff''\ge(f')^{2}$.
- Q18 : télescopage de (1) ; test $p=1$ : $\tilde f(x+1)-\tilde f(x)=\ln\frac{2x+1}{2x+2}$.
- Q20 : l'argument de périodicité de $\tilde g-\tilde f$ + limite nulle le long des périodes
  est valide ; l'extension à $\ ]-1,0[$ par (1) est correcte ($t+1>0$ sur $I$).
- Q21 : $g(t)=c\,f(t/T)$, $c=\frac{2g(0)}{\pi}>0$ ; réciproque vérifiée (composition avec une
  affine croissante pour la ln-convexité).
- Q22 : en $t=-T$, l'équation force $h(T)=0$, contradictoire avec $h>0$.

## 4. Erreurs trouvées et corrections apportées (relecture)

- Q15 : lecture initiale ambiguë du carré (artefact « !!2 » de l'extraction) ; corrigé en
  $\int\Psi^{2}=4\pi\ln^{2}\frac{a+b}{2}+2\pi\sigma(\rho^{2})$, seule lecture cohérente avec Q13–Q14
  (contrôle par Parseval et par le cas $a=b$ : $\int_{0}^{\pi}(2\ln a)^{2}dx=4\pi\ln^{2}a$, et
  $\rho=0$ annule $\sigma(\rho^{2})$).
- Q2 : quantificateur $n\in\mathbb N$ ramené à $n\ge1$ (le membre $1/n^{2}$ l'impose).
- Q16 : le point $t=\pi$ du domaine de convergence simple traité explicitement (limite $-\infty$).
- Q5 : la domination pour la dérivation sous le signe somme est énoncée localement (segments
  $[a,b]\subset I$), pas globalement — condition nécessaire en $x=-1$.
- Mise en forme : vérification qu'aucun bloc `$$` n'est orphelin, qu'aucune ligne de bloc ne
  contient deux relations séparées par une virgule ou `\quad`, et qu'aucun caractère de
  contrôle n'apparaît.

## 5. Bilan de la revue

- 22/22 questions traitées dans le brut et dans le guide, dans la numérotation du sujet.
- 0 erreur majeure restante ; les points de vigilance sont les deux artefacts d'extraction
  (Q2, Q15) documentés ci-dessus, résolus par cohérence mathématique, et l'absence de figures
  dans la source (graphe de Q8 décrit en texte, aucune image inventée).
- Le corrigé brut est de longueur « bonne copie » ; le guidé fait ≈ 1,66 fois le brut avec
  indications graduées avant chaque solution.
