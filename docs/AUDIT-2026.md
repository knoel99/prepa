# Audit des corrigés X/X-ENS 2026

> Revue multi-agents du 27 juillet 2026 (25 agents, 2,6 M tokens). Chaque défaut a été
> confronté à un réfutateur avant d'être retenu ; ce document ne liste que les défauts survivants.
>
> **Méthode.** Un auditeur par épreuve, recevant le corrigé `.tex`, le sujet 2026, les programmes
> officiels de la filière et les rapports de jury antérieurs de la même épreuve (2023–2025 en MP,
> 2025 en PC ; aucun pour Phys-SI, Info B, Info C et Physique MPI, où le rapport de l'épreuve la
> plus proche a été fourni). Priorité donnée à l'exactitude (tout calcul contesté refait), puis au
> périmètre programme (grep obligatoire avant de déclarer un outil hors programme), puis à la
> fidélité aux attentes du jury (toute attente invoquée porte une citation littérale datée).
>
> Le détail question par question est hors dépôt (citations verbatim d'énoncés et de rapports) :
> `data/generated/evaluations/evaluation_audit_*_2026.md`, régénérable depuis le workflow.


## 1. Verdict global

Neuf des douze corrigés sont publiables après des retouches ponctuelles ; trois ne le sont pas en l'état — **Chimie A PC** (une dizaine de questions du problème 2 sont fausses parce que les figures 7 à 14 n'ont pas été lues), **Informatique B** (la requête SQL de la Q16, seule réponse à la question terminale, est rejetée par tout moteur) et **Physique/SI X-ESPCI** (la Q27, un « montrer que », n'est pas démontrée). Le fond mathématique et numérique est, partout ailleurs, exact et intégralement couvert : aucune question esquivée sur les douze sujets, applications numériques vérifiées, et deux détections remarquables d'erreurs dans les énoncés eux-mêmes. Le défaut le plus systématique n'est pas scientifique mais éditorial : les 311 mentions « Le rapport ne commente pas cette question », qui contredisent l'avertissement liminaire de chaque document et affirment une confrontation à un rapport 2026 qui n'existe pas.

## 2. Défauts à corriger en priorité

### Bloquants — le corrigé induit l'élève en erreur

**1. Chimie A PC — Q35 à 38 et Q50 à 59 : contresens de structure en chaîne.**
Le corrigé a renoncé à dessiner les molécules et, semble-t-il, à lire les figures. Conséquences : Q35-36 mécanisme d'addition d'organométallique écrit à la place d'une aldolisation croisée dirigée (aucun des deux fragments ne peut être magnésien) ; Q50 l'alcène désigné (« le plus substitué et non chloré ») n'existe pas, c'est la double liaison terminale qui est époxydée ; Q51 une réduction de cétone présentée comme une oxydation d'alcool primaire ; Q54 stabilités inversées — le cation issu de la protonation terminale est *vinylique* (lacune sp orthogonale au π, non délocalisable), celui du carbone central est *allylique* ; Q56 le « diastéréoisomère » demandé est l'isomère Z/E de la double liaison, aucun carbone asymétrique n'est créé ; Q57-58-59 séquences génériques qui ne relient pas les molécules dessinées et détruisent l'acétonide du fragment B ; Q37 et Q38 ne reçoivent aucune réponse (formule générale + « méthode à appliquer sur la copie » : zéro sur une copie).
→ Réécrire intégralement Q35-38 et Q50-59 à partir des structures de l'énoncé, avec de vraies formules développées (réponses correctes détaillées dans l'audit : N = 8 stéréoisomères en Q37, (18R,19R) en Q38, réduction NaBH₄/Luche en Q51, déshydratation activée MsCl/DBU en Q58, TBAF puis DMP en Q59).

**2. Informatique B — Q16 : la requête SQL ne s'exécute pas.**
Le terme récursif référence deux fois la table `nf` (`JOIN nf AS n0` + `JOIN nf AS n1`) ; SQLite 3.45.1 la rejette (« multiple references to recursive table »), PostgreSQL aussi. Même légale, la sémantique de « working table » l'empêcherait de calculer fn(e) sur la figure 1. S'y ajoutent trois constructions absentes de la liste close du §3.1 (`WITH RECURSIVE`, `CAST`, `||`), dont deux non signalées, et une annonce de hors-programme sans la voie au programme promise.
→ Reformuler à récursion linéaire : propager les chemins vers les sommets libres, puis comparer les ensembles R(s) par `EXCEPT` ou `NOT EXISTS`.

**3. Physique/SI X-ESPCI — Q26-Q27 : le « montrer que » n'est pas montré.**
Le terme −Eα₃ de la forme (54) imposée est purement omis, E jamais identifié, A et B sont ceux d'un autre isolement ({2∪3} en O₂, qui rend le ressort K₃ interne et interdit structurellement d'aboutir à (54)), et le regroupement annoncé des termes quadratiques en −C(α₃)(α̇₂+α̇₃)² est impossible pour l'équation écrite. L'encadré « Transparence » revient à admettre l'escamotage.
→ Isoler le solide 2 seul en O₂ et éliminer la liaison en O₃ par le PFD sur 3 : A = C₂ + m₂L²/16 + (m₃L²/4)(1+cos α₃), B = (m₃L²/4)cos α₃, C = (m₃L²/4)sin α₃, E = K₃. Écrire le produit vectoriel O₂O₃ ∧ m₃a(G₃) en toutes lettres.

**4. Physique/SI X-ESPCI — token parasite `\addlabel`** (ligne 193, au milieu d'un environnement `axis`). L'auditeur en concluait qu'aucun PDF ne sortait du document ; **vérification faite, c'est faux** : `nonstopmode` avale la macro inconnue, le PDF fait ses 20 pages et la courbe de dispersion de la page 5 est correcte. Défaut réel mais trivial — supprimer la ligne.

### Majeurs — résultat de cours faux ou outil pivot non justifié

**5. Résultats hors programme employés sans démonstration, là où ils portent la question.**
- *Maths A MP, Q13* : unicité de la racine carrée hermitienne positive, pivot de la question, que le corrigé qualifie lui-même d'« indispensable » sans la prouver. Le programme MP ne traite les autoadjoints positifs que dans le cadre euclidien réel.
- *Maths PC, Q4* (réemployée en 16, 18, 30) : liminf/limsup, adossées aux valeurs d'adhérence que le programme PCSI déclare explicitement hors programme. Une rédaction en ε de trois lignes existe.
- *Info C MPI, Q9* : théorème des parenthèses et théorème du chemin blanc, avec dates d(x)/f(x), absents du §4.5 du programme MPI — toute la question repose dessus.
- *Chimie A PC, Q58 et 59* : Wittig/HWE et oxydation de Pinnick, hors §3.1 et §3.2 et non fournis par l'énoncé (la banque du sujet ne porte que sur les groupes protecteurs).
→ Dans tous les cas, soit démontrer, soit basculer sur la voie au programme (les alternatives courtes sont identifiées dans l'audit). C'est exactement la faute que le rapport 2024 sanctionne nommément.

**6. Physique/SI X-ESPCI, Q19 : rotule au lieu de pivot.** Deux rotules en parallèle (J₃, I₃) entre les mêmes solides équivalent à une **pivot** d'axe (J₃I₃), pas à une rotule — c'est d'ailleurs ce que dit l'énoncé en 2.2 et ce qui autorise le paramétrage par le seul α₃. Le schéma dessine des cercles pleins en O₃, O₄, O₅.

**7. Physique B PC, Q13.4 : encadré démenti par la question suivante.** « dω/dk = 0 en k = ±π/2a pour les deux branches » est faux dans le cas dégénéré ω₁ = ω₂ (forme 0/0 ; pentes réelles ∓2aω₀²), cas qui est précisément l'un des deux tracés demandés en Q14 — où le corrigé écrit lui-même « croisement à tangentes non nulles ».

### Mineurs mais visibles pour un élève

**8. Résultats encadrés ou signes faux.**
- *Physique MP, Q56* : le résultat final de tout le problème, une amplitude, est encadré négatif. Retirer le signe : aₑ = (c₀/2f_l)·|f_D|max/ω.
- *Physique MP, Q52* : oscillations « resserrées quand f_D < 0 » — c'est l'inverse, et cela contredit la Q50 du même document.
- *Physique MPI, Q25* : les ions reçoivent +F(d)uₓ, pas −F(d)uₓ ; tel qu'écrit, la réaction annoncée contredit la conclusion (pourtant juste).
- *Physique A PC, Q20* : le critère à 1/√2 donne la largeur de |Z₀|², pas de |Z₀|. Largeur à mi-hauteur de |Z₀| = 2√3/τ, pas 2/τ.
- *Physique B PC, Q32* : la matrice n'est pas hermitienne (M₁₂ = Hkₓ vs M₂₁ = gkₓ) et le facteur employé est +i, pas −i.
- *Physique MPI, Q3* : 1,6^{3/2} ≈ 2,0 et non 2,1 — la valeur encadrée ne découle pas du calcul affiché.

**9. Auto-contradictions laissées dans le texte** (artefact de génération, très lisible pour un élève) : *Maths A Q6*, où l'affirmation fausse sur les colonnes de U coexiste avec sa propre rectification en milieu de phrase, points de suspension compris ; *Maths A Q16*, invariant de récurrence faux au rang j = k+1, contredit par la phrase suivante.

**10. Questions traitées à côté ou incomplètes.**
- *Physique MP Q45* : l'énoncé demande l'intensité « à un instant donné » ; le corrigé moyenne d'emblée et vide la Q46 de son objet.
- *Physique MP Q34* : ordre de grandeur donné pour ℓ_c au lieu de D, et chiffre incohérent avec la condition |D−d| ≲ ℓ_c/2.
- *Info C Q3* : trois propriétés sont régulières, un seul automate est dessiné ; ĥP₁ et P̂₄ manquent alors que l'énoncé les demande.
- *Physique B PC Q19* : ν est signé, le corrigé encadre |ν| = 1 ; la paramétrisation donnée impose ν = +1. *Q33* : seul le gap 0 < ω < |f₀| est traité, le gap symétrique est oublié.
- *Maths B Q9b* : la valeur frontière y = a − 2√(bc) n'est traitée nulle part ; et q_n(y) = 0 pour tout n ≥ 2, pas « à partir d'un certain rang ».
- *Info A III.6* : `kmeans` renvoie un `centroid_of` calculé avant le dernier `update`, donc violant l'invariant que l'énoncé attache au type — et la III.7 s'en sert. Un `pick` final rétablit l'invariant.
- *Info C Q11* : la spécification de `Found` est fausse si `start` est déjà marqué (cas central, le tableau étant partagé).
- *Info B Q14* : la justification repose sur « s est le seul des deux qui soit libre », que l'exemple de l'énoncé (unif([('X','Y')]), « ou Y→X ») dément. Le code est juste, la justification non.
- *Maths A Q10, Q12* : connexité topologique et χ_AB = χ_BA, hors programme et tous deux remplaçables en deux lignes.

**11. Lectures de figures fausses.**
- *SI Q29* : le déploiement s'achève à ≈ 7,7 s (relevé vectoriel), pas « à la limite des 8 s » — c'est l'axe qui s'arrête à 8 s, pas la courbe. Marge d'environ 4 %.
- *Chimie Q33-34* : COT résiduel à 20 s = 0,26 C₀ à 400 °C (pas 0,45) ; à 475 et 500 °C la courbe n'atteint zéro que vers 18 s et 13 s.
- *Physique MPI Q17* : la flèche « sens du parcours » est tracée `arc (105:75:...)`, donc horaire, alors que le texte, la légende et le vecteur T disent parcours direct. Inverser en `arc (75:105:...)`.

**12. Citations fabriquées — à supprimer sans discussion.**
- *Physique MPI Q7* : une phrase entre guillemets attribuée à l'énoncé (« au premier ordre non nul, en négligeant les corrections au-delà ») qui n'y figure pas, et qui gomme précisément la difficulté (l'énoncé demande le premier ordre en |v₁|/v₀ alors que Δa est du second ordre).
- *Chimie Q47 et Q59* : « l'acétonide, labile en milieu acide (pH ⩽ 1 d'après la banque de données) » — l'acétonide ne figure pas dans la banque du sujet, qui ne liste que −CHO, −Ac, −Bn, −TMS, −TBS, −PMB.
- *Chimie Q59* : déprotection d'un PMB qui a déjà été retiré en 9→10, et ouverture d'un acétonide que la cible conserve.

**13. Scories éditoriales, sur les douze documents.** 311 occurrences de « Le rapport ne commente pas cette question » / « Le rapport n'est pas fourni », en contradiction frontale avec l'encadré liminaire de chaque corrigé (« aucun rapport de jury n'a été fourni ») et affirmant une connaissance d'un rapport 2026 qui ne paraîtra pas avant l'automne. À supprimer, pas à reformuler. Les « Cartes stratégiques » liminaires sont à revoir aussi : celle de Maths A désigne « les gisements de points sûrs » et cartographie les questions rentables, ce qui est exactement le comportement que l'énoncé 2026 et trois rapports consécutifs dénoncent sous le nom de « grappillage ».

## 3. Attentes du jury mal respectées

**Le hors-programme doit être démontré.** « Rappelons que tout résultat hors programme ne peut être utilisé sans démonstration préalable » (2024). Violé six fois, dont trois sur des outils pivots (Maths A Q13, Maths PC Q4, Info C Q9). C'est le manquement le plus grave et le plus répété.

**Répondre à ce qui est demandé, où c'est demandé, en totalité.** « Il fallait répondre à l'intégralité de la question pour obtenir l'intégralité des points » ; « il convient de respecter les demandes de l'énoncé » (2023). Physique MP Q45 et Q34, Info C Q3, Physique B PC Q19 et Q33, Chimie Q37 et Q38 (sans réponse du tout).

**Lire l'énoncé attentivement, y compris ses invariants et ses exemples.** « Très souvent les candidat·e·s ont lu rapidement le sujet et n'ont pas fait attention à tous les invariants liés aux structures de données » (2025). Info A III.6, Info B Q14 — et, transposé à la chimie, l'ensemble du problème 2 de Chimie A.

**Les tracés portent des axes nommés, des échelles, des points remarquables et les tangentes.** « Il faut nommer les axes, donner une échelle » (2023) ; « les points remarquables doivent être situés avec précision » (Physique B 2025). Physique MP : Q55 sans axe des ordonnées, Q39 et Q52 sans valeur repère. Physique B PC : Q14 sans aucune tangente alors que la Q13.4 vient de les calculer, Q15.3 sans figure du tout, axes non gradués en Q21/Q29/Q35. Physique MPI : Q9 sans échelle sur un puits dont la profondeur vaut −½mv₀².

**Les récurrences sont de vraies récurrences ; les analyses de code renvoient aux numéros de ligne.** « L'analyse d'une fonction récursive doit toujours se faire par une récurrence pour laquelle le candidat doit fournir un invariant » (2024) ; « il est essentiel de faire référence dans l'analyse aux numéros de lignes » (2024). Info A : aucun des dix blocs de code n'est numéroté, aucune analyse ne renvoie à une ligne, et II.3(b) comme II.4 sont expédiés sans cas de base ni hérédité. Maths B Q5d : forme close annoncée (« se simplifie en »), vérifiée sur n = 2 et 3, jamais démontrée.

**Détailler les produits vectoriels.** « Le produit vectoriel [...] est surprenamment mal maîtrisé » (2025). SI Q25-Q27 : les deux moments sont livrés sans une ligne de calcul — et c'est cet escamotage qui produit l'erreur bloquante de la Q27.

**En chimie : dessiner.** « La justification de l'emploi d'un solvant ou d'une molécule ne peut se faire sans représentation chimique » ; « un soin particulier est attendu dans l'écriture des mécanismes » (2025). Le corrigé de Chimie A annonce d'emblée qu'il ne dessinera rien, alors que cinq questions demandent de représenter une structure et deux d'écrire un mécanisme ; les flèches sont décrites en français. C'est très probablement la cause des contresens de structure.

**Vocabulaire chimique.** « Les réactions en chimie organique portent des noms spécifiques qu'il convient de maîtriser » (2025). « Oxydation ménagée » pour une réduction, « oléfination de Wittig » pour une déshydratation, « carbocation vinylique conjugué (allylique par rapport à…) » — oxymore qui confond deux catégories que le programme distingue.

**Concision, et ne pas surinterpréter.** « Une bonne copie peut être une copie concise » ; « il est conseillé de ne pas surinterpréter le sujet et ne pas tenter de résoudre plus que ce qui est demandé » (Physique A PC 2025). Physique A PC : ~1000 lignes LaTeX pour 43 questions, blocs Stratégie/Rédaction/Commentaire même sur les questions de cours d'une ligne, cinq figures non demandées, et une Q9 explicitée en polynômes de Legendre alors que l'énoncé dit « qu'on ne cherchera pas à expliciter ».

**Points de détail signalés par les rapports et négligés** : abréviations non explicitées (PFD en SI Q7.a), notations hors énoncé non définies (r_max, d_max, P_syn, û_y, T̂, P, Ω, M₁ en Physique MPI — et r_max réutilisé avec deux valeurs incompatibles), absence de tout contrôle d'homogénéité (Physique MPI Q34, Q28, Q15).

## 4. Ce qui est solide et ne doit pas être touché

**La couverture.** Les douze corrigés traitent 100 % des questions, sous-questions (a)/(b)/(c)/(d) comprises, dans l'ordre et avec la numérotation de l'énoncé. C'est la réponse directe au reproche récurrent du jury (« la stratégie consistant à survoler le sujet [...] ne peut pas aboutir à une note correcte ») et, face au constat 2025 de Physique B PC (« la majorité des étudiants n'a traité qu'un peu moins de la moitié des questions »), c'est ce qui fait la valeur de la collection.

**L'exactitude numérique et calculatoire.** Vérifications refaites sans trouver de faute : toutes les AN de Physique MP sans calculatrice (c = 5,3 puis 6,0 km/s, ε = 39 nm, f_l = 9,5·10¹⁴ Hz, τ = 0,2 ns) ; les 35 questions de Physique MPI de bout en bout, y compris ρ₁ = 3π/(GP²(R₁/D)³) qui redonne 2,1·10³ kg·m⁻³ ; toute la chaîne électrostatique et cyclotronique de Physique A PC, avec la lecture de la figure 2 recoupée sur cinq pics étiquetés ; l'ensemble des calculs de Maths B (Tchebychev vérifié formellement pour n = 2..8, Catalan, Riemann décalées) ; les décomptes de complexité d'Info A ; la Q22 d'Info C reconstituée intégralement.

**Deux détections d'erreurs dans les énoncés eux-mêmes, conduites exactement comme le jury le demande.** Maths PC Q21 : la formule de l'énoncé est fausse d'un ln 2 — le corrigé le prouve (I(x) < 0 alors que −(1/N)ln P ⩾ 0, et g(0,0) = ln 2 ≠ 0), le signale sans le dissimuler, et poursuit avec la normalisation cohérente. Maths B Q12 : l'indication littérale fait évaluer Q_n hors de [−1,1] ; le recadrage proposé (P_n((x−c_i)/2)) est correct et honnêtement annoncé.

**Les passages exemplaires à conserver tels quels** : l'invariant de I.5(b) en Info A (c'est la norme que le reste du document aurait dû tenir) ; les preuves difficiles d'Info C (Q9 mise à part pour le hors-programme, puis Q19, Q21, Q23, Q24) et son contre-exemple à trois états en Q12 ; les parties I et II d'Info B ; tout le problème 1 de Chimie A (K° ≈ 1,5·10², DCO 492/504 = 97,6 %, DBO∞ = 200 mg·L⁻¹, Ea = 92 et 86 kJ·mol⁻¹) et surtout l'analyse RMN Q48-49, conforme point par point à ce que réclame le rapport 2025 ; toute la partie Physique de X-ESPCI SI (dispersion, L1/L4/L5, seuil 27μ_T(1−μ_T) ⩽ 1 sous forme fermée) ; les 34 questions de Maths A hors les trois emprunts et les deux passages fautifs ; la remarque de Physique MPI Q35 sur l'écart entre l'énoncé et la mesure réelle de DART, exacte et bienvenue.

**Le périmètre programme est propre là où on l'attendait le moins** : Physique MP (56 questions, zéro hors-programme relevé), Physique MPI (zéro), Physique/SI X-ESPCI (zéro), Physique A PC (à deux glissements mineurs près).

## 5. Suites données — corrections appliquées le 27 juillet 2026

Tous les défauts ci-dessus ont été corrigés dans les `.tex`, et les douze PDF recompilés
(193 pages, 74 figures, aucun débordement de page, `make ci` verte).

**Les trois bloquants.**
- *Chimie A PC* — Q35 à 38 et Q50 à 59 réécrites à partir des figures 7 à 14, désormais lues.
  Le paquet `chemfig` a été ajouté à ce document : les structures et le mécanisme
  d'aldolisation sont **dessinés**, ce que le rapport 2025 exige. Q37 : $N=8$ ; Q38 :
  $(18R,19R)$, $E$ ; Q51 : réduction de Luche ; Q54 : les deux cations vinylique et allylique
  tracés ; Q56 : isomérie $Z/E$, pas de carbone asymétrique ; Q57–59 : séquences reconstruites
  (Red-Al, MnO₂, aldolisation ; MsCl/DBU ; TBAF puis DMP).
- *Informatique B* — Q16 reformulée en **récursion linéaire** (propagation des chemins
  étiquetés, comparaison des ensembles par `EXCEPT`/`NOT EXISTS`), avec invariant d'itération
  et preuve de terminaison. La requête a été **exécutée sur SQLite 3.45.1** : elle passe et
  répond correctement sur quatre graphes de test, là où l'ancienne était rejetée
  (« multiple references to recursive table »).
- *Physique/SI* — Q26/Q27 refaites en isolant le solide 2 **seul** en O₂, avec le produit
  vectoriel $\overrightarrow{O_2O_3}\wedge m_3\vec a(G_3)$ écrit en toutes lettres : on
  aboutit au gabarit (54) complet, terme $-E\alpha_3$ compris, avec $E=K_3$. Q19 : les
  liaisons équivalentes redessinées en **pivot** d'axe $(J_iI_i)$.

**Les six hors-programme** ont tous été traités : démonstration ajoutée (unicité de la racine
carrée hermitienne positive en Maths A ; théorèmes des parenthèses et du chemin blanc en
Info C), ou bascule sur la voie au programme (argument élémentaire pour $\partial S\neq\emptyset$
et pour $\mathrm{Sp}(A^*A)=\mathrm{Sp}(AA^*)$ ; rédaction en $\varepsilon$ à la place de
liminf/limsup en Maths PC et Maths B ; argument d'homogénéité à la place du laplacien
sphérique en Physique A ; `downto`/`incr`/`decr` remplacés en Info A).

**Les défauts ponctuels** : signe de Physique MP Q56, contradiction Q52, Q45 rendue à la
question qu'elle traite, ordre de grandeur de $D$ en Q34 ; sens de l'arc et bilan de quantité
de mouvement en Physique MPI, arrondi de Q2/Q3 recalé, notations définies et collision
$r_{\max}$ levée ; largeur à mi-hauteur en Physique A Q20 ; cas dégénéré de Physique B Q13.4,
$\nu=+1$ en Q19, hermiticité en Q32, motif de période 4 en Q21 ; auto-contradictions de
Maths A Q6 et Q16 ; signe de la similitude et valeur frontière en Maths B ; spécification de
`Found` en Info C Q11 ; justification de Q14 en Info B ; lecture de la figure 6 en SI Q29 et
des courbes COT en Chimie Q33-34.

**Le systématique** : les 311 scories supprimées, et un avertissement liminaire unique et
exact posé sur les douze documents (le rapport 2026 paraît à l'automne ; ces documents sont
des *copies IA*, pas des corrigés du jury). Les « cartes stratégiques » de Maths A et Info A,
qui cartographiaient les questions rentables, ont été remplacées par une note de lecture qui
dit l'inverse. Les figures de Physique MP Q39/Q52/Q55 portent désormais axes nommés, échelles
et instants remarquables ; celle de Q52 a été retracée en vraie modulation de fréquence (la
phase précédente contenait un terme parasite qui inversait la densité des oscillations).

**Non corrigé, et assumé** : la numérotation des lignes de code d'Informatique A. Le rapport
2024 demande que les analyses renvoient aux numéros de ligne ; le faire imposerait de
remplacer `verbatim` par `listings` dans le préambule imposé de tous les corrigés. Les deux
analyses réellement lacunaires (II.3(b) et II.4) ont en revanche été rédigées en récurrences
complètes, avec cas de base et hérédité.
