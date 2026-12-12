# Revue — CCINP PSI Physique-chimie 2015 (corrigés IA brut et guidé)

Relecture des fichiers `corrige-brut_ccinp_psi_physique-chimie_2015.md` et `corrige-guide_ccinp_psi_physique-chimie_2015.md` produits à partir de `data/sources/annales/ccinp_psi_physique-chimie_2015/sujet.txt` (extraction texte sans OCR, 11 pages, figures 1 à 10 en images).

## Contrôles effectués

- **Structure et forme** : en-tête `# CCINP PSI — Physique-chimie 2015 · Corrigé` (brut) / `· Corrigé guidé` (guide), ligne d'avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; épreuve à questions traitée en `### Q<n>` + `#### Solution` ; pas de `meta.json` produit (hors périmètre demandé).
- **Numérotation** : les 38 questions de l'énoncé (1–31 en physique, 32–38 en chimie) sont toutes traitées, dans l'ordre, sans saut — Q1 à Q38 chacune avec une `#### Solution`.
- **LaTeX** : pas de `\begin{align}`, pas de `\newcommand`, pas de TikZ ; pas de matrice (pmatrix non nécessaire) ; blocs `$$…$$` par paires et **une seule relation par bloc** (pas de relations séparées par virgule ou `\quad` sur une même ligne) ; pas de caractère de contrôle ; pas d'emoji.
- **Guide** : `> [!INDICATION]` avant chaque solution (1 à 3 indications graduées par question, aucune ne livre le résultat) ; blocs `> [!METHODE]` / `> [!PIEGE]` ajoutés seulement quand ils apportent quelque chose ; rappels de cours en tête de partie ; taille du guidé ≈ 36,8 ko contre ≈ 20,3 ko pour le brut (ratio ≈ 1,8, conforme à la cible 1,2–2×).
- **Cohérence brut / guidé** : mêmes résultats numériques et mêmes conclusions dans les deux fichiers.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q38 (guidé, indication) | coquille de saisie (caractères parasites « 候选 » dans une phrase) | mineure | corrigée en « Quelles demi-équations obtient-on ici ? » |
| Q7b | la comparaison $p_v(500\ \text{m}) \approx 3{,}8$ kPa vs $P_{sat}(500\ \text{m}) \approx 3{,}5$ kPa repose sur une interpolation linéaire du tableau de $P_{sat}$ (table en °C, lue à 26,7 °C) | mineure (ordre de grandeur) | maintenue, mais formulée comme une égalité à l'interpolation près ; limite rappelée ci-dessous |
| Q30b | le texte extrait demande « évaluer D » (OCR) pour $R_a = 1$ cm, $R_b = 35$ cm, $\gamma_{m\acute{e}t} = 6{,}0$ S/m | mineure (libellé) | lu comme la résistance $R_c$ de la coquille métallique (seule grandeur définie en Q30a/b) ; calculée : $R_c \approx 2{,}6\ \Omega$ |
| Q38b | libellé partiellement illisible dans l'extraction ; seule la fin est nette (« … augmenter ou diminuer la tension délivrée par le générateur ? ») | mineure (libellé) | question interprétée comme « faut-il augmenter ou diminuer la tension ? » ; réponse : diminuer |
| Q24–Q26 | énoncé ouvert (« les candidats feront preuve d'initiative ») | — | modèle proposé explicitement (cylindre d'air chauffé à volume constant), équation écrite, ordre de grandeur $10^6$ K donné comme tel |

Aucune erreur majeure (contre-sens physique, formule fausse, question traitée hors sujet) relevée. Aucune question non traitée.

## Limites de la source (figures illisibles) — points signalés, rien d'inventé

- **Figures 1 à 10 = images sans texte** dans l'extraction. Questions concernées :
  - **Q13** : la formule du champ entre armatures est absente du texte extrait ; la forme $E(r) = Q/(4\pi\varepsilon_0 r^2)\,\vec{u_r}$ est justifiée par symétrie + théorème de Gauss (méthode sûre, résultat standard) ;
  - **Q15** : le dessin des lignes de courant est décrit en texte (lignes radiales, sens selon le signe de $Q$) ;
  - **Q33** : le schéma de l'électrolyseur est décrit en bloc texte (polarités, sens du courant et des électrons) ;
  - **Q38a** : la figure 10 (courbes intensité–potentiel, points A–B, C–D, E–F) n'est pas lisible ; l'attribution des branches est donnée par la méthode (signe de $I$, potentiels standard, pH = 5) avec l'ordre exact des points A–F non garanti — c'est la limite principale du corrigé.
- **Valeur de $\lambda$** : le texte extrait donne $\lambda = 0{,}0007$ K·m⁻¹ (valeur usuelle du gradient thermique troposphérique : plutôt ~6,5 K/km). La valeur **telle qu'extraite** est utilisée dans tous les calculs (Q5, Q7) ; avec 6,5 K/km, Q7b conduirait au même ordre de grandeur de la base de condensation. Point signalé, non « corrigé » (on n'invente pas une donnée).
- **Q7a/Q7b** : interpolation linéaire du tableau de $P_{sat}$ entre 25 °C et 30 °C ; la conclusion « condensation vers ~500 m » est un ordre de grandeur (les deux pressions partielles/saturées à 500 m sont égales à ~10 % près, dans la barre d'interpolation).
- **Préambule** : altitude de la base du nuage (~2 km) et champ critique (~20 kV/m) lus dans le texte ; la hauteur exacte de l'ionosphère (80 km) est utilisée pour Q16–Q17.

## Conclusion

Les deux corrigés couvrent l'intégralité du sujet (38/38 questions) avec des résultats numériques cohérents entre brut et guidé. Les seules réserves portent sur les questions adossées aux figures non OCRisées (Q13, Q15, Q33, Q38a) et sur les lectures de données sujettes à caution ($\lambda$, interpolation de $P_{sat}$), toutes signalées ci-dessus et dans les sections « Limite de la source » des deux fichiers.
