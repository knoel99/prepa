# Bac général Terminale — NSI (spécialité) — jour 1 2025 · Revue

## Périmètre

Relecture des deux corrigés à partir de `sujet.txt`, lu intégralement, et des pages 11, 13 et 14 de `sujet.pdf`, dans le même dossier de l’annale 25-NSIJ1ME1. Le sujet comprend 37 questions, réparties en trois exercices de 10, 10 et 17 questions.

## Limites de la source textuelle et ambiguïtés

| Repère | Constat | Traitement |
| --- | --- | --- |
| Exercice 3, Q1 à Q3 et Q5 à Q7 | Le texte conserve la légende de la figure 1, page 11, et une partie de la table de routage. La topologie et l’affectation des adresses aux interfaces figurent dans le schéma du PDF. | La lecture du schéma confirme les deux bornes du café 1 en `.10` et `.11`, l’interface du routeur 2 en `.1`, les deux liaisons vers les routeurs voisins et la sortie Internet via le routeur 1. |
| Exercice 3, Q6 | La consigne évoque une seule destination. La figure 1 montre deux égalités de coût minimal. | Les deux lignes possibles sont justifiées. Le siège `192.168.10.0` est à deux sauts via 1 ou 3. La liaison `172.16.0.0` est à un saut via 1 ou 3, qui y possèdent chacun une interface. |
| Exercice 3, Q8 | La fraction et les unités du coût OSPF sont altérées dans le texte extrait. | La page 13 du PDF confirme le quotient de $10^9$ par le débit en bits par seconde. |
| Exercice 3, Q9 | La figure 2, page 14, manque dans le texte. Les libellés des cafés 1 et 2 sont intervertis par rapport à la figure 1. | Les cinq liaisons entre routeurs et leurs types ont été relevés dans la figure 2. Les libellés des cafés sont sans effet sur les coûts des chemins entre les routeurs 1 et 4. |

## Choix de correction

- **Exercice 1, Q3 et Q4** — La liste des années utilise `DISTINCT`. La requête de la Q4 trie les guitares Gibson par année et renvoie le modèle figurant sur chaque ligne.
- **Exercice 2, Q8** — Le coût linéaire repose sur l’hypothèse d’opérations élémentaires de file en temps constant. On compte $m$ transferts vers l’auxiliaire et $m+1$ au retour.
- **Exercice 3, Q4** — Le préfixe `/29` répond à la capacité de huit adresses, réservées comprises. Appliqué aux adresses de la figure 1, il place notamment `192.168.20.1` et `192.168.20.10` dans des blocs différents. Le passage à un seul bloc de huit adresses demande donc une réattribution.
- **Exercice 3, Q17** — Les clés sont conservées dans la notation décimale de la table de routage. La ligne complétée convertit les deux adresses avant l’appel à `precede`.

## Vérifications

Les requêtes SQL ont été exécutées sur les extraits de l’énoncé reconstitués dans SQLite en mémoire, avec contrôle des clés étrangères. Les méthodes Python ont été vérifiées sur les cas de durée nulle et négative, l’insertion à priorité égale, les 17 blocs du planning et l’insertion ou la mise à jour dans l’arbre. Les chemins RIP et OSPF ont été recalculés à partir des liaisons du PDF.

Les deux corrigés comportent une solution pour chacune des 37 questions et reprennent les parties de l’énoncé. Le guidé offre 44 indications et mesure 2,53 fois le brut en caractères.
