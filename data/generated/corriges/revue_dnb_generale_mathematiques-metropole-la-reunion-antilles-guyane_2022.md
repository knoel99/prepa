# Revue de relecture — DNB Générale, Mathématiques, Métropole — La Réunion Antilles — Guyane 2022

Relecture des corrigés brut et guidé contre le sujet (`data/sources/annales/dnb_generale_mathematiques-metropole-la-reunion-antilles-guyane_2022/sujet.txt`, lu en entier). Le sujet est extrait en texte sans OCR : le schéma de l'exercice 1, les figures du QCM et le script Scratch de l'exercice 4 sont des images non reproduites.

## Vérifications générales

- **Couverture** : les 5 exercices et les 22 questions du sujet (Ex1 : Q1, Q2, Q3, Q4.a, Q4.b ; Ex2 : QCM 1 à 5 ; Ex3 : Q1.a, Q1.b, Q2.a, Q2.b, Q2.c, Q3 ; Ex4 : Q1 à Q5 ; Ex5 : Q1 à Q5) sont traitées, dans la numérotation exacte du sujet, dans les deux corrigés.
- **Calculs** : toutes les valeurs numériques ont été recalculées à la relecture.
  - Ex1 : AC = 20/5 × 1 = 4 pas ; DE = √(5² + 1²) = √26 ≈ 5,099 pas ; CE = 4√26 ≈ 20,396 pas × 0,65 m = 13,26 m → 13,3 m au décimètre, conforme à l'énoncé (« montrer que CE vaut 13,3 m ») — ce recoupement valide la lecture de la configuration (triangle EBD rectangle en B) malgré le schéma absent du texte.
  - Ex1 Q4 : v = 13,3/5 = 2,66 m/s ; 2,66 × 3,6 = 9,576 km/h < 10 km/h, affirmation vraie.
  - Ex2 Q3 : f(3) = 3 × 9 − 7 = 20 (réponse B) ; f(2) = 5, ce qui écarte A ; f de degré 2, ce qui écarte C.
  - Ex2 Q4 : série ordonnée à 13 valeurs, médiane = 7ᵉ = 4,91 m (réponse B) ; 7 est le rang (distracteur A) et 5,15 la 7ᵉ valeur non triée (distracteur C).
  - Ex3 : 252 = 2² × 3² × 7 (proposition 3) ; 156 = 2² × 3 × 13 ; PGCD(252 ; 156) = 12 par Euclide (vérifié aussi par les décompositions : 2² × 3) ; 36 ∤ 156 (reste 12) ; 21 cartes « feu » et 13 « terre » par paquet ; P = 156/408 = 13/34 ≈ 0,38.
  - Ex4 : aire du carré = x² ; (x − 3)(x + 7) = x² + 4x − 21 ; x = 8 → (8 − 3)(8 + 7) = 75 ; x² + 4x − 21 = x² ⇔ 4x = 21 ⇔ x = 5,25, compatible avec x > 3 (vérifié : 2,25 × 12,25 = 27,5625 = 5,25²).
  - Ex5 : 24 × 3 600 = 86 400 gouttes ; 86 400/20 = 4 320 mL/jour ; × 7 = 30 240 mL = 30,24 L ; V = π × 2² × 1,5 = 6π ≈ 18,8496 L → 18,85 L au centilitre ; 30,24 > 18,85 → débordement ; (165 − 148)/165 × 100 ≈ 10,3 % → ≈ 10 % à l'unité.
- **Conformité doctrinale** : gabarit à questions (`### Q<n>` + `#### Solution`), sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; aucun bloc d'encadré dans le brut ; indications graduées sans révéler le résultat dans le guidé ; une relation par ligne de bloc `$$…$$`, aucun `\begin{align}` ni `\newcommand` ; résultats finaux en `\boxed{…}` ou en gras ; signature `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard` sous la mention non officielle, dans les deux fichiers.

## Limites de la source et choix faits

- **Exercice 1, Q1 (majeur, lié à la source)** : la démonstration du parallélisme s'appuie sur les angles droits marqués au schéma ((AC) ⊥ (AB) en A, (BD) ⊥ (AB) en B), absents de l'extraction texte. La justification rédigée (deux droites perpendiculaires à une même droite sont parallèles) est celle attendue par le sujet ; le recoupement avec le « 13,3 m » imposé par l'énoncé en Q3 (qui exige le triangle EBD rectangle en B) confirme la configuration. À confronter au schéma imprimé.
- **Exercice 2, QCM Q1 et Q2 (majeur, lié à la source)** : les figures ne sont pas reproduites dans le texte. Les réponses ne sont donc **pas affirmées** : les deux corrigés donnent le critère de choix (translation : même forme, taille et orientation ; homothétie : taille modifiée ; symétrie axiale : effet miroir — et pour Q2, la lecture de l'antécédent par pointillés horizontaux depuis y = 2) et signalent que la réponse se lit sur la figure imprimée. Aucune lettre de réponse n'est inventée pour ces deux questions.
- **Exercice 2, QCM Q5 (mineur, lié à la source)** : le rapport k = 3 se lit sur les longueurs des triangles, non reproduites. La réponse C (9) est établie par la propriété « rapport d'aires = k² », dont 9 = 3² est la seule compatible avec un rapport de longueurs entier parmi les propositions (3, 6, 9) ; la justification du corrigé mentionne explicitement la lecture de la figure.
- **Exercice 4, Q3 (majeur, lié à la source)** : le script Scratch est une image. Les corrigés donnent le contenu mathématique des trois cases (x − 3, x + 7, produit) — seul déterminable sans le script — et précisent que la mise en forme exacte des blocs Scratch doit être recopiée d'après le sujet imprimé. La limite est signalée dans le corps des deux corrigés, pas seulement ici.
- **Aucune faute relevée dans la copie source** : cette lot ne comporte pas de copie IA préalable ; les corrigés ont été rédigés directement du sujet, la présente revue porte sur la relecture des deux fichiers.
- **Rapport de jury** : aucun rapport n'existe pour une épreuve de DNB dans le corpus ; aucun bloc `[!JURY]` n'a été inséré (aucune citation inventée), les attentes de rédaction sont formulées en blocs `[!METHODE]` et `[!PIEGE]`.

## Erreurs corrigées lors de la relecture

- Aucune erreur de calcul détectée après re-calcul intégral ; deux formulations du guidé (Q1.b exercice 3 et Q5 exercice 5) ont été resserrées pour que l'indication ne livre pas le résultat final.
- Unités et arrondis contrôlés question par question contre les demandes de l'énoncé : décimètre (Ex1 Q3), km/h (Ex1 Q4.b), litres (Ex5 Q2 et Q3), centilitre (Ex5 Q3), unité de pourcentage (Ex5 Q5).

## Conclusion

Zéro erreur bloquante. Deux questions du QCM (Q1 et Q2) restent sans réponse affirmée, faute de figures dans la source texte : c'est la seule lacune, assumée et signalée dans les corrigés conformément à la consigne « n'invente rien ». Les corrigés sont prêts pour relecture humaine avant publication.
