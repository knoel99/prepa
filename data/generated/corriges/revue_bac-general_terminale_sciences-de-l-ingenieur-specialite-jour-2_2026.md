# Revue du corrigé — Bac général Terminale — Sciences de l’ingénieur (spécialité) — jour 2 2026

## Périmètre

Relecture de la rédaction originale des deux corrigés à partir du sujet 26-SCIPCJ2ME1. La lecture de `sujet.txt` a couvert les 18 pages numérotées et les deux documents réponses. Les figures manquantes dans l’extraction ont été consultées dans le `sujet.pdf` du même dossier. Les 32 questions sont traitées dans chaque version, dont 18 en sciences de l’ingénieur, 6 dans l’exercice A et 8 dans l’exercice B de sciences physiques.

## Figures et limites de lecture

| Question | Limite de l’extraction texte | Réponse vérifiée |
| --- | --- | --- |
| Q1.3 | Le texte de la figure 5 reprend les noms des vecteurs et des axes sans leurs orientations. | Le PDF confirme que la réaction normale est perpendiculaire à la pente et que les deux résistances sont opposées à l’avancement. |
| Q1.7 | La figure 7 et le graphique du DR1 perdent les blocs et les ports. | Le PDF confirme la succession des liaisons alimentation, modulateur, moteur droit, transmission, roue droite. Les couples effort–flux et leurs unités sont restitués dans un tableau. |
| Q1.9 | La courbe et le repère de la figure 8 sont absents. | Le PDF indique 0,607393 A à 2,664 s, près de la valeur de régime établi. La solution compare environ 0,61 A simulé à 0,67 A calculé, soit un écart relatif d’environ 9 %. |
| Q1.10 | Seuls le titre et les intitulés d’axes de la figure 9 sont extraits. | Les six paliers lus dans le PDF donnent une aire de 3 100 W·min, soit 51,7 W·h. Les durées et puissances sont reportées dans les solutions. |
| Q1.13 | Le câblage du pont diviseur n’est pas transcrit. | La figure 12 confirme la prise de mesure aux bornes de $R_2$ et l’hypothèse de courant d’entrée nul. |
| Q1.14 et Q1.15 | La courbe de la figure 13 est absente. Le DR2 signale la colonne vide à 25 %. | Le PDF permet de lire environ 30,9 V, d’où 3,60 V après division et un code d’environ 737. La résolution de la courbe laisse une incertitude sur le dernier chiffre du code. |
| Exercice B, Q1 à Q3 | L’ellipse et les flèches de parcours de la figure 2 sont absentes. | Le périastre $J_1$ est à gauche et l’apoastre $J_2$ à droite. Les axes sont rendus par un schéma textuel. Les solutions décrivent le tracé des secteurs d’aires égales et celui des tangentes, descendante en $J_1$ et montante en $J_2$. |

## Écarts d’énoncé et conventions retenues

- **Q1.3 à Q1.5.** La résultante projetée conduit à environ 80,5 N pour les deux roues. La valeur de 80 N fixée ensuite par l’énoncé est reprise pour obtenir 168 W au total et 9,6 N·m en sortie de chaque réducteur.
- **Q1.11 et Q1.12.** La batterie stocke nominalement 180 W·h, dont 144 W·h utilisables avec la profondeur de décharge imposée. Le quotient d’environ 2,79 est un nombre équivalent de parcours en énergie. Le profil de puissance donne deux parcours complets et, si on le répète à l’identique, un arrêt vers 2 h 46 min. Le guidé détaille le calcul de cette durée.
- **Q1.15.** Le quantum retenu est $5/1024$ V. L’arrondi du rapport tension sur quantum à l’entier le plus proche est cohérent avec les codes fournis dans le DR2. Une lecture voisine de 30,91 V donne un code de 738. Cette valeur est compatible avec la précision de la figure 13, qui autorise environ 30,9 V.
- **Q1.16.** À 50 %, le texte demande le passage au jaune. Le squelette du DR2 allume le blanc au code 859 par son test déjà écrit. Le corrigé complète les blancs selon ce squelette et indique la variante qui affecte le code 859 au jaune. Le buzzer et le message dans la branche rouge proviennent des instructions déjà renseignées sur le DR2.
- **Q1.17.** La donnée transmise sur 10 bits est interprétée comme le code du CAN. Le DR2 fournit 980 pour 75 % de charge. Le comptage de la figure 14 donne 20 octets d’en-tête et 2 octets de données, d’où une longueur de 22 octets.
- **Exercice B, Q7 et Q8.** L’introduction donne des altitudes de 5 000 km et 500 km. La fin de l’exercice nomme ces mêmes valeurs $R_1$ et $R_2$, et Q7 demande expressément le calcul avec le rayon $R_1$. Les deux corrigés retiennent ce rayon pour la période d’environ 6,21 h. Le calcul correspondant à l’altitude demanderait en plus le rayon de Ganymède. La méthode de Q8 utilise dans tous les cas la distance au centre.

## Contrôles

Les applications numériques ont été recalculées à partir du sujet. L’algorithme de Q1.16 a été vérifié en mémoire sur les 1 024 codes du CAN, avec contrôle des sorties et des temporisations aux valeurs frontières. La numérotation et le balisage ont été vérifiés pour les deux corrigés. Le guidé représente environ 2,1 fois la longueur du brut en caractères.
