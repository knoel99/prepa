# Revue du corrigé

**Périmètre.** Les 30 questions sont traitées dans les deux versions à partir du texte extrait fourni. Aucun rapport de jury ni aucune copie de correction antérieure n’ont été fournis. Les indications de méthode ne sont pas attribuées au jury.

**Figures et limites de la source.** La figure 1 est illustrative. Le sens du rayon incident de la figure 2 est fixé par le texte ; les colonnes et les clés de la figure 3 sont décrites en toutes lettres. Pour la figure 4, les traits ne sont pas restitués dans l’extraction : Q18 explicite la convention de lecture des repères, avec colonnes de gauche à droite, lignes de haut en bas, axe $x$ vers la droite et axe $y$ vers le haut. Aucune mesure sur le dessin n’est nécessaire. **Aucune question n’est bloquée par une figure manquante.**

**Points de relecture et conventions.**

- **Q7–Q8.** Le terme dominant de l’équation donnée suppose un directeur normalisé. Les racines sont examinées dans l’ordre, avec admission du contact à distance nulle. Les comparaisons traduisent la géométrie du sujet, sans tolérance numérique arbitraire.
- **Q9–Q12.** « Au-dessus » est pris au sens strict. Inclure l’horizon dans le test booléen changerait le cas d’égalité, mais pas la contribution de Lambert, qui y est nulle. Le trajet d’ombre est limité à la distance source-point.
- **Q15 et Q17.** Les scènes sans source sont conservées au comptage. Le récepteur et l’occultant sont distincts, mais aucun ordre numérique n’est imposé entre leurs identifiants.
- **Q20 et Q25.** En cas d’impacts exactement ex æquo sur plusieurs objets, le code conserve le premier indice rencontré ; le sujet ne donne pas de règle de départage. L’auto-intersection après réflexion est écartée en ignorant la seule sphère de départ du nouveau segment.
- **Q26–Q28.** `rmax` borne le nombre de points enregistrés selon Q25. Au-delà d’un trajet non vide, la contribution est noire, non de couleur `fond`. Le cas limite `rmax == 0` n’a pas de règle de couleur explicite dans le texte ; la convention « aucun point retenu donne `fond` » est annoncée. Les ordres de pire cas distinguent une borne générale du scénario où la profondeur et les parcours de visibilité sont effectivement maximaux.
- **Q29–Q30.** Les listes d’occultants sont indépendantes et contiennent des indices, pas des identifiants. L’accès est dans l’ordre récepteur-source malgré l’ordre source-récepteur des arguments de `visible_opt`.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
