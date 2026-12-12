# Revue — Mines-Ponts MP — Informatique 2019

## Périmètre

Les 37 numéros figurent dans chacune des deux versions. Source disponible : texte extrait de l'énoncé A2019 – INFO MP. Aucun rapport de jury ni fac-similé exploitable des tracés vectoriels n'accompagne cet extrait.

## Limites et restitutions conditionnelles

| Questions | Donnée disponible et limite |
|---|---|
| Q1–Q5 | Les étiquettes permettent d'identifier le changement de parité, pas de lire les doubles cercles. Les expressions rationnelles et l'instance Caml distinguent explicitement la finalité de l'initial et celle de l'autre état. |
| Q9–Q10 | Les fibres des morphismes sont déterminées. Les tableaux en noms propres dépendent des flèches initiales perdues ; les formules en $i_2,i_4$ évitent de supposer un départ à gauche. |
| Q12 | Les arcs imposent la forme $(u,\bar u,\bar u)$. Il manque les marques permettant de certifier sur quel état échoue le contrôle de finalité. La non-existence n'est pas attribuée à une transition inventée. |
| Q18, Q30 | Le produit accessible à cinq sommets, les deux classes du quotient et les applications sont donnés. Le sommet de départ du losange et les marques finales sont paramétrés ; aucune convention de placement ne les remplace. |
| Q33–Q35 | La position des étiquettes suggère un circuit de $b$ à gauche et une boucle en $S$ à droite ; les traits, pointes et cercles ne sont pas restitués. La construction par clôture des fusions est indépendante de cette lecture. La table nominative intermédiaire, l'argument par les puissances de $b$ et la fusion restante de $R,S$ sont explicités sous la lecture indiquée. Une vérification sur la figure 6 originale est nécessaire pour certifier le dessin, en particulier les arcs $a$, l'initial et les finals. |

Q11 ne nécessite ni initial nommé ni double cercle : l'obstruction porte sur l'égalité des deux destinations dans la source et leur différence dans la cible.

## Points de contrôle

- Q7 : ordre de **découverte**, et non de fin de visite ; coût d'initialisation du tableau inclus.
- Q17 : une revisite contrôle l'image déjà imposée ; elle n'est pas ignorée.
- Q21 : l'équivalence des finalités pour les projections n'est utilisée que sur les couples accessibles.
- Q27 : la borne dépend du nombre de valeurs distinctes, pas d'une hypothèse cachée sur leur maximum.
- Q36–Q37 : la spécification écrite de Q36 est traitée dans le sens direct. Q37 utilise volontairement le sens inverse et ne confond pas les deux matrices. Il n'est pas nécessaire de postuler une coquille de l'énoncé.
- Q37 : la preuve de minimalité donne une borne inférieure valable pour tout automate du langage, pas seulement une absence de fusion évidente.

## Compteurs

Le compteur de source recense, par précaution, les questions dont la restitution graphique, nominative ou de finalité reste au moins partiellement conditionnelle (Q1–Q5, Q9–Q10, Q12, Q18, Q30, Q33–Q35). Il ne s'agit pas de numéros omis.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 13
