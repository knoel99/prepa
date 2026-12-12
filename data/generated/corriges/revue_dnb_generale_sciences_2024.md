# Revue — DNB Générale, Sciences 2024 (dnb_generale_sciences_2024)

Relecture des corrigés brut et guidé contre le sujet source
(`data/sources/annales/dnb_generale_sciences_2024/sujet.txt`, sujet 24GENSCMEAG1).
Cette épreuve n'a pas de copie IA source : le corrigé a été rédigé directement depuis le
sujet officiel ; la revue porte donc sur la conformité au sujet et sur les limites de la
source, pas sur la relecture d'une copie.

## Ce qui est certain (source texte complète)

| Question | Réponse publiée | Source |
|---|---|---|
| PC Q1 | Irritations peau/yeux (confort non assuré) ; durée de vie des équipements métalliques réduite | Texte d'introduction du sujet |
| PC Q2a | Couleur rouge → pH entre 8,4 et 14 → caractère basique | Tableau de zones de coloration (texte) |
| PC Q2b | Carbone (C), hydrogène (H), oxygène (O) | Formule C19H14O5S + énoncé (S = soufre) |
| PC Q3 | Molécule H2 ; atome Fe ; ion H+ (Fe2+ acceptable) | Équation Fe + 2 H+ → Fe2+ + H2 |
| PC Q4 | P1 et P3 (Fe2+ → précipité vert ; H2 → détonation ; P2 = Fe3+ absent, P4 = O2 absent) | Banque de tests (texte) + équation |
| PC Q5a | Ec augmente au cours du temps, de 0 au maximum à l'entrée dans l'eau | Énoncé + Ec = ½mv² |
| PC Q5b | Énergie de position (potentielle de pesanteur) convertie en Ec | Physique de cycle 4 |
| Techno Q2 | Rotation ; 2 s entre deux prises de vue (y compris à la position 6) | Document 2 (texte) |
| Techno Q4 (cycle 1) | Binaire 1 1 0 0 0 1 1 0 → 128+64+4+2 = **198** | Annexe réponse 2 (texte) + poids du bit |
| Techno Q4 (règle) | Alerte si la valeur décimale varie de plus de 50 | Document 4 (texte) |
| Techno Q5 (valeurs) | 0°, répéter 18 fois, 10°, 2 s, retour à l'état initial | Document 2 (texte) |

Vérifications refaites pendant la relecture : conversion binaire de 198 (poids 128, 64,
4, 2) ; conversion 14 m/s × 3,6 = 50,4 ≈ 50 km/h, inférieure à 80 km/h ; intensité totale
2 × 0,7 + 2 × 0,5 = 2,4 A ; 12 h = 43 200 s ; Q = 2,4 × 43 200 = 103 680 C = 28,8 Ah ;
chute libre de 10 m : t = √(2h/g) ≈ 1,43 s, v = √(2gh) ≈ 14 m/s. Le brut et le guidé sont
cohérents entre eux (mêmes valeurs, mêmes réponses).

## Limites de la source (figures absentes du texte)

Le sujet a été fourni en texte sans les figures ; cinq questions s'appuient sur des
documents en image. Rien n'a été inventé à partir de ces figures : la méthode est donnée
et la réponse déductible indiquée, la limite est répétée dans le corrigé concerné.

1. **PC Q5c et Q5d (lectures graphiques), gravité : limite à lever avant publication.**
   Les graphiques Ec(t) et v(t) du plongeon ne sont pas dans la source. Les valeurs
   publiées (ti ≈ 1,4 s ; vi ≈ 14 m/s soit ≈ 50 km/h < 80 km/h → norme respectée) sont
   déduites de la physique d'une chute libre de 10 m et présentées comme telles ; elles
   sont cohérentes avec l'allure attendue des courbes mais ne remplacent pas la lecture
   du sujet original. À confronter au PDF officiel.
2. **Techno Q4 (pixel P, cycle 2), gravité : limite bloquante pour la conclusion.**
   La valeur binaire du pixel P au cycle 2 se lit sur l'image B du document 4, absente de
   la source. Le corrigé publie la valeur certaine du cycle 1 (198) et la règle de
   décision complète (|d2 − 198| > 50 → alerte), sans trancher oui/non. À fermer sur le
   sujet original avant publication.
3. **Techno Q1 (associations fonctions/solutions), gravité : mineure.** Les libellés des
   fonctions techniques figurent sur le document 1 (image). Les six associations
   publiées (appareils photo 1 et 2 pour la surveillance, volets, ventilation, isolation,
   panneau photovoltaïque et batterie ; structure acier en intrus probable) suivent les
   solutions listées dans l'annexe réponse 1 et les fonctions usuelles d'un tel système.
   Vérifier les numéros exacts sur le document 1.
4. **Techno Q3 (capacité), gravité : mineure.** La formule Q = I × t (document 3) et le
   nombre de moteurs ne sont pas dans le texte. Le calcul retient deux moteurs (un par
   appareil photo), I = 2,4 A, Q ≈ 1,0 × 10^5 C (28,8 Ah). Vérifier le nombre de moteurs
   et l'unité attendue de Q sur le document 3.
5. **Techno Q5 (programme), gravité : mineure.** Le programme à compléter est sur
   l'annexe réponse 2 (image). Le corrigé publie les cinq valeurs attendues (0°, 18, 10°,
   2 s, retour à l'état initial) et leur enchaînement en pseudocode, tirés du document 2.
   Vérifier la nature exacte des cinq cases (blocs, instructions) sur l'annexe.

## Défauts relevés et décisions

- Aucune erreur factuelle détectée dans les réponses fondées sur le texte du sujet.
- Q2a : le tableau du sujet distingue la zone orange (6,6–8,4) ; la réponse « basique »
  suppose le pH dans la zone rouge (8,4–14), ce que le texte du sujet garantit
  (couleur rouge observée). Confirmé.
- PC Q3 : deux ions sont présents (H+ et Fe2+) ; le corrigé en donne un en réponse
  principale et signale l'autre comme acceptable, pour éviter qu'un candidat qui répond
  Fe2+ croie avoir faux.
- Techno Q2 : reformulation ajoutée (« quelle que soit leur position ») pour couper
  l'interprétation erronée « le temps augmente avec la position ».
- Aucun contenu fabriqué à partir des figures manquantes ; chaque valeur non lisible est
  explicitement signalée comme limite dans le brut et dans le guidé.

## Synthèse

- Erreurs majeures : 0.
- Erreurs mineures : 0.
- Limites liées à la source (figures absentes) : 5, dont 2 à lever avant publication
  (lecture des graphiques du plongeon, valeur du pixel P au cycle 2), 3 de vérification
  secondaire (fonctions techniques, formule et moteurs du document 3, programme).
- Recommandation : récupérer le PDF officiel du sujet 24GENSCMEAG1 et fermer les cinq
  limites ci-dessus avant toute publication des deux corrigés.
