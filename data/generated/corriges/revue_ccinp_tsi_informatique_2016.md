# CCINP TSI — Informatique 2016 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

Relecture des deux corrigés publiés (`corrige-brut_ccinp_tsi_informatique_2016.md`, `corrige-guide_ccinp_tsi_informatique_2016.md`) à partir de la source `data/sources/annales/ccinp_tsi_informatique_2016/sujet.txt`.

## Périmètre de la relecture

- Sujet lu en entier (1 874 lignes) : présentation du système, préambule (signature/spécification), parties 1 à 4, questions Q1 à Q25, Document Réponse (19 pages) et dossier technique DT1–DT6.
- Toutes les questions du sujet sont traitées, dans l'ordre et la numérotation exactes (Q1–Q25), dans le brut comme dans le guidé : **aucune question sautée**.
- Forme contrôlée : en-têtes conformes (`# CCINP TSI — Informatique 2016 · Corrigé` / `· Corrigé guidé`, avertissement, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`), sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers, `### Q<n>` puis `#### Solution` pour chaque question, `> [!INDICATION]` avant chaque solution du guidé, aucun `[!INDICATION]` dans le brut, pas de `\begin{align}`, `\newcommand` ni TikZ, matrices en `pmatrix` si besoin (aucune matrice utilisée ici), `$$` par paires et **une seule relation par bloc `$$`**, aucun caractère de contrôle. Le guidé fait 56 331 octets pour un brut de 28 259 octets (rapport ≈ 2,0 ≥ 1,2).

## Limites de la source (extraction sans OCR)

Le fichier `sujet.txt` est une extraction texte de PDF : les pages purement graphiques n'y figurent pas. Conséquences, question par question :

| Élément | Nature | Gravité | Traitement retenu |
|---|---|---|---|
| Pages 10–11 du sujet (introduction de la partie 3, énoncé de Q11) | image absente du texte | majeure pour l'énoncé | Q11 traitée par le théorème de Shannon appliqué aux fréquences données dans le texte ($f_{max} = 50$ Hz → $f_{e,min} = 100$ Hz) ; la mention « énoncé sur page image » figure dans le corrigé |
| Pages 14–15 (énoncés de Q18 et Q19) | images absentes du texte | majeure pour l'énoncé | Q18/Q19 reconstruites à partir de la section 3.3 (filtre gaussien) et du Document Réponse (programmes Python/Scilab à compléter) : Q18 = obtention des coefficients du filtre gaussien (échantillonnage centré + normalisation), Q19 = application par convolution à $x_2$ ; méthode seule garantie, paramètres numériques non inventés |
| Figure 6 de DT4 (trame RFID octet par octet) | image absente du texte | mineure | Q2 : on ne retient que ce qui est vérifiable dans le texte — adresse `50` = identifiant `$50`, `03` = nombre d'octets suivants (3 : `25`, `26`, `01`), checksum `51` vérifié par le calcul XOR bit à bit, `AA`/`BB` exclus du calcul (remarque textuelle de DT4) ; le rôle détaillé des octets `25`/`26`/`01` n'est pas inventé |
| Figure 11 de DT6 (fichier des badges) | liste partielle extraite en texte | mineure | Q6 : les cinq premières valeurs sont lisibles dans le texte (`12020501, 12020508, 12020506, 12020502, 12020504`) et la trace est recalculée à partir de l'algorithme |
| Figures 1–5 (diagrammes SysML), figure 10 (séquence client/serveur) | images absentes du texte | mineure | Q5 appuyée sur la remarque textuelle de DT6 (« un serveur est toujours à l'écoute ; un client initie la communication ») ; Q1 appuyée sur le texte de la séquence de fonctionnement (étapes a)–i) |
| Document Réponse Q6 (ligne pré-remplie) | artefact d'extraction (colonnes fusionnées) | mineure | la ligne « i = 2, 1 boucle, liste partiellement triée » est incohérente avec l'algorithme exécuté pas à pas (pour i = 2, aucun déplacement) ; la trace complète, recalculée, est donnée dans le corrigé avec une note |

Aucune valeur illisible n'a été inventée ; pour chaque point ci-dessus, le corrigé donne la méthode et la réponse déductible du texte seul.

## Erreurs trouvées et corrections apportées pendant la relecture

| Question | Erreur / point de vigilance | Gravité | Correction apportée |
|---|---|---|---|
| Q5 | Inversion client/serveur dans une première version (industriel = serveur au motif que le fichier y réside) | majeure | Corrigé : l'ordinateur **bureautique = serveur** (il héberge le fichier des badges à jour reçu du SIVOM et reste à l'écoute), l'ordinateur **industriel = client** (il initie la communication la nuit pour télécharger la mise à jour) ; justification appuyée sur la remarque textuelle de DT6 et sur le fait que la donnée servie réside côté bureautique |
| Q6 | Trace copiée telle quelle depuis le DR (ligne pré-remplie incohérente) | mineure | Trace recalculée pas à pas : déplacements 0, 1, 2, 2 pour i = 2, 3, 4, 5 ; tableau final trié `12020501, 12020502, 12020504, 12020506, 12020508` ; note ajoutée sur la ligne pré-remplie du DR |
| Q13 | L'énoncé écrit $a_1 \sin(2\pi f_1 + \varphi_1)$ sans le facteur $t$ | mineure | $t$ rétabli dans l'expression de $x_1(t)$ (sous-entendu), signalé dans le corrigé |
| Q15 | Piège Scilab : `rand("normal")` rendrait $U_1, U_2$ normales, ce qui invalide Box-Muller | mineure | Variante Scilab écrite avec `rand("uniform")` ; piège documenté dans le guidé (`[!PIEGE]`) |
| Q25 | « Budget en recette de la valorisation » ambigu (marge 10 €/t ou revente 60 €/t) | mineure | Choix retenu : marge de valorisation (60 − 50) = 10 €/t, `recette = SUM(Masse)/1000*(60-50)` ; la variante « revente seule » (60 €/t) est signalée entre parenthèses dans le guidé |
| Q17 | Risque d'indices négatifs (`x[n-k]`) dans la boucle de convolution | mineure | Formulation correcte retenue : `y[n] += H[k]*x[n+N-1-k]` avec `ny = nx-N+1` ; piège documenté dans le guidé |
| Q2 | Vérification du checksum : calcul refait deux fois (hexadécimal et binaire) | — | Cohérent : `0x50⊕0x03⊕0x25⊕0x26⊕0x01 = 0x51` |
| Q21 | Oubli possible de la clé primaire des nouvelles entités | mineure | `IDDepot` et `IDDechetterie` déclarés clés primaires ; clés étrangères récapitulées (y compris celles déjà présentes sur le schéma, dont la coquille `Utilsateurs_IDUtilisateurs` du DR conservée telle quelle) |
| Q23 | Contrainte référentielle oubliée ou inversée | mineure | Contrainte explicitée : la commune `IDCommune = 15` doit exister dans COMMUNES avant l'insertion ; `Autorisation = 'oui'`, `Artisan = 'non'` |
| Q24 | Résultat non filtré (LAPIERRE, pourtant de SENS, a `Autorisation = 'non'`) | mineure | Résultat filtré : DUPOND Jean et PIERRE Daniel uniquement ; exclusions justifiées |
| Forme | Blocs `$$` à plusieurs relations sur une même ligne dans une première version | mineure | Corrigé : une seule relation par bloc `$$` (ex. Q17 : deux blocs séparés pour $n_y$ et pour $y[n]$) |
| Forme | Coquille « ;eturner » dans le guidé (Q17) | mineure | Corrigée en « ; retourner » |

## Points vérifiés sans erreur

- Q1 : condition complétée `NON detecterPresencePontPesage()` ; séquence b)–d) déroulée avec les codages imposés (barrière 3, feu 5 : vert = 0 après la pesée, rouge = 2 quand le pont est libéré) ; cas « orange » non traité conformément à la restriction.
- Q3 : commentaires des deux itérations conformes à la structure de la trame (checksum sur les octets 2 à `Nb_octet+2`, comparaison à l'indice `3+Nb_octet`, badge en big endian sur les octets 5 à `Nb_octet+2`).
- Q4 : correspondance d'indices 1-based (pseudo-langage) / 0-based (Python) vérifiée (`reponse[2]`, `reponse[2+Nb_octet]`, `range(4, Nb_octet+2)`).
- Q7–Q8 : variant $n-i$ ; somme $\sum_{i=2}^{n}(i-1) = n(n-1)/2$ → complexité quadratique au pire, linéaire au mieux.
- Q9–Q10 : dichotomie récursive (précautions : tableau trié, $1 \leq m \leq n \leq$ longueur) ; forme itérative correcte (invariant $[m,n]$, test final `tab[m]`) ; la version récursive est bien celle qui consomme le plus de pile ($O(\log n)$ contre $O(1)$).
- Q12 : $s(\tau) \approx 0{,}63 x_f$, $t_{r5\%} \approx 3\tau = 1{,}5$ s, $s(5\tau) \approx 0{,}993 x_f$.
- Q14–Q16 : `signal(t)`, `bruitGauss(sigma)` (Box-Muller), $N = f_e T = 2500$, `t[k] = k*te`, `x2[k] = signal(t[k]) + ampbruit*bruitGauss(sigma)` — cohérents avec l'énoncé ($x_2 = x_1 + b$, $\sigma = 0{,}3$, ampbruit = 500).
- Q20 : deux flux (données quotidiennes montantes en fin de journée ; liste des usagers autorisés descendante, mise à jour nocturne) avec fréquences.
- Q22 : résultat correct (PIERRE Daniel, LAPIERRE Michel). Q24 : résultat correct (DUPOND Jean, PIERRE Daniel). Q25 : `GROUP BY` par déchetterie, filtres `Type = 'vert'` et année 2015 via `TIMESTAMP`, alias demandés (`nbDepotVert`, `masseTotaleVert`, `recette`).

## Bilan de la revue

- **Erreurs majeures corrigées** : 1 (Q5, inversion client/serveur).
- **Erreurs mineures corrigées** : 8 (Q6, Q13, Q15, Q25, Q17, Q2, Q21, Q23, Q24 + 2 coquilles de forme).
- **Questions non traitées** : 0. Les 25 questions sont traitées dans le brut et dans le guidé.
- **Limites résiduelles** : énoncés des Q11, Q18, Q19 et figures des DT sur pages image non extraites — méthodes données, réponses déductibles du texte, aucune valeur inventée. La sémantique détaillée des octets `25`/`26`/`01` de la trame RFID (figure 6 de DT4) et les paramètres numériques exacts du filtre gaussien (Q18/Q19) n'étant pas lisibles dans la source texte, ils ne sont pas affirmés dans le corrigé.
