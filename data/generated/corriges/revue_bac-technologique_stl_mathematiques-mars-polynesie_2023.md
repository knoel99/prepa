# Revue — Bac technologique STL Mathématiques (mars) — Polynésie 2023

Relecture du corrigé rédigé par IA (brut et guidé) pour l'épreuve d'enseignement de spécialité « Physique-chimie et mathématiques » du baccalauréat technologique STL, session 2023, Polynésie (mars), épreuve 23-TLPCMAPO1.

- **Couverture** : les **34 questions** du sujet (quatre exercices : Q1–Q8, Q9–Q18, Q19–Q23, Q24–Q34) sont traitées, dans la numérotation exacte du sujet, dans le brut comme dans le guidé. Chaque question du guidé comporte au moins une indication (`> [!INDICATION]`) avant sa `#### Solution` (46 indications au total), et chaque exercice du guidé est introduit par un rappel de cours, complété par une section « Compléments de cours ». Le brut ne contient aucun encadré pédagogique.

- **Source texte incomplète, rétablie d'après le PDF de la même épreuve** (`sujet.pdf`, présent dans le dossier d'annales) :
  - l'équation $(E)$ de l'exercice 1 apparaît dans `sujet.txt` sous la forme « $y' = 27{,}7y + 9{,}81$ », sans signe « − ». Le PDF donne $y' = -27{,}7y + 9{,}81$ ; ce signe est de plus imposé par la projection de la deuxième loi de Newton (question 4) et confirmé par la solution imposée à la question 6, que l'on vérifie : $v'(t) = 9{,}81\,e^{-27{,}7t}$ et $-27{,}7\,v + 9{,}81 = 9{,}81\,e^{-27{,}7t}$ ;
  - l'expression de $f$ à l'exercice 3 apparaît sous la forme corrompue « $f(x) = x\,e^{0{,}02x} - 10\,000$ » réduite à « $x e^{ , } - 10\,000$ ». L'exposant $0{,}02x$ est établi par le programme Python (`n * exp(0.02 * n) - 10000`) et par la dérivée imposée à la question 2, $(0{,}02x+1)e^{0{,}02x}$ ;
  - les figures (figure 1, caractéristique $U(I)$, courbe $P(U)$, molécule A, courbe $I(t)$, schéma de la pile) sont absentes du texte. Elles ont été lues sur le PDF ; aucune donnée n'a été inventée.

- **Vérifications de fond effectuées** :
  - Q7 : $\frac{9{,}81}{27{,}7} \approx 0{,}354$ m·s⁻¹ ; Q8 : avec $\eta = 100$ mPa·s, $\frac{6\pi\eta r}{m} \approx 34{,}7$ s⁻¹ et $v_{\text{lim}} \approx 0{,}28$ m·s⁻¹, proche du plateau graphique ;
  - Q16 : $1{,}61 \times 0{,}496 = 0{,}7986 \approx 0{,}80$ W ; les produits voisins valent 0,77 W et 0,69 W, le maximum est bien isolé ;
  - Q18 : $S = 73{,}72$ cm² $= 7{,}372\times 10^{-3}$ m² ; $P_{\text{reçue}} = 6{,}63$ W ; $\eta = 0{,}80/6{,}63 \approx 12{,}0\ \%$, dans la plage polycristalline (11–18 %) ;
  - Q22 : $e^{20} \approx 4{,}85\times 10^{8}$, donc $f(1000) \approx 4{,}85\times 10^{11} > 0$ : contre-exemple exact ;
  - Q27–Q28 : $n(\mathrm{Zn}) = 50{,}2/65{,}4 \approx 0{,}768$ mol, $n(\mathrm{Cu^{2+}}) = 2{,}0\times 10^{-4}$ mol ; $Q_D = 4{,}0\times 10^{-4} \times 96\,320 \approx 38{,}5$ C ;
  - Q32–Q33 : $90\ \mathrm{mA} \times 28\ \mathrm{h} = 2\,520$ mAh (plage 2 000–3 000 mAh) ; $10\,000/0{,}600 \approx 1{,}67\times 10^4$ s $\approx 4{,}63$ h ;
  - Q34 : $E = 9{,}23 \times 0{,}600 \times 12 = 66{,}5$ J ; $v = \sqrt{2E/m} \approx 13{,}4$ m·s⁻¹ $\approx 48$ km·h⁻¹, à comparer à la vitesse moyenne réelle $9{,}0/12 = 0{,}75$ m·s⁻¹.

- **Lectures graphiques et leur précision** : figure 1 — plateau entre 0,25 et 0,29 m·s⁻¹, retenu 0,27 m·s⁻¹ ; caractéristique $U(I)$ — de 2,17 V à faible intensité à 0,11 V pour $I = 0{,}536$ A ; courbe $P(U)$ — maximum vers $U \approx 1{,}6$ V ; courbe $I(t)$ — décroissance de 125 mA à 50 mA sur 28 h, chute brutale entre 27 h et 28 h, intensité moyenne retenue 90 mA. Ces valeurs sont données comme lectures, avec la précision d'un graphique.

- **Molécule A (Q11, Q13, Q14)** : la représentation de Cram du PDF montre le silicium lié à $\mathrm{HO{-}CH_2{-}}$ (plan), à $\mathrm{-O{-}CH_2{-}C({=}O){-}CH_3}$ (plan), à un groupe éthyle en **coin** (vers l'avant) et à un groupe méthyle en **pointillé** (vers l'arrière). D'où le classement CIP $1 > 2 > 3 > 4$ (O-éther > $\mathrm{CH_2OH}$ > éthyle > méthyle) et la configuration $S$ (groupe 4 à l'arrière, parcours $1 \to 2 \to 3$ antihoraire). Cette réponse dépend de la lecture du dessin : si les deux groupes du bas étaient inversés (méthyle en coin, éthyle en pointillé), la configuration serait $R$. Le corrigé l'indique implicitement en rappelant la position du groupe 4. Les groupes caractéristiques retenus (hydroxyle → alcool, carbonyle → cétone) se lisent sans ambiguïté sur la formule.

- **Forme** : en-tête conforme (`# Bac technologique STL — Mathématiques (mars) — Polynésie 2023 · Corrigé` / `· Corrigé guidé`), avertissement en italique, signature `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard` ; sections « Présentation du sujet » et « Bilan » présentes dans le brut et le guidé ; questions en `### Q<n>` suivies de `#### Solution` ; encadrés `[!INDICATION]` réservés au guidé, avec `[!METHODE]` et `[!PIEGE]` ponctuels ; blocs Python en `python` ; pas de `\begin{align}`, de `\newcommand`, de TikZ ni de `\quad` ; délimiteurs `$$` appariés (51 blocs par version, tous sur une seule ligne et refermés) ; une seule relation par bloc ; aucun caractère de contrôle ; exactement trois fichiers, pas de `meta.json`. Taille du guidé : 740 lignes contre 431 pour le brut, soit environ 1,7 fois le brut (≥ 1,2 requis).

- **Compteurs** : erreurs majeures : 0 ; erreurs mineures : 0 ; questions non traitées : 0.
