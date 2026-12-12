# Revue — DNB Professionnelle, Sciences 2024 (dnb_professionnelle_sciences_2024)

Relecture des corrigés brut et guidé contre le sujet source
(`data/sources/annales/dnb_professionnelle_sciences_2024/sujet.txt`, sujet 24PROSCMEAG1).
Cette épreuve n'a pas de copie IA source : le corrigé a été rédigé directement depuis le
sujet officiel ; la revue porte donc sur la conformité au sujet et sur les limites de la
source, pas sur la relecture d'une copie.

## Ce qui est certain (source texte complète)

| Question | Réponse publiée | Source |
|---|---|---|
| SVT Q1 | « Ce n'est pas une maladie grave » ; 80 % des cas sans aucun symptôme, 20 % de symptômes légers (fièvre modérée, mal de tête, fatigue) | Document 1 (texte) |
| SVT Q2 | 0,17 UI/mL < 0,50 UI/mL → valeur de référence « jamais contaminée » → madame Martin n'a jamais eu la toxoplasmose | Document 2 (texte) |
| SVT Q3 | Risques pour le fœtus : accouchement prématuré, anomalies du développement du cerveau et des yeux ; conséquence : prise de sang à refaire tous les mois jusqu'à l'accouchement | Documents 1 et 2 (texte) |
| SVT Q4 (environnement) | Parasite dans le sol → surface de l'herbe, légumes, fruits près du sol ; herbivores (bœuf, agneau) → sang et muscles ; chat via rongeur/herbe contaminés, parasite dans ses excréments | Document 3 (texte) |
| SVT Q5 | Rec 1 : lavage/épluchage (l'eau élimine le parasite en surface des végétaux) ; rec 3 : cuisson à cœur (détruit le parasite des muscles) ; rec 5 : litière du chat contaminée (excréments) | Document 3 (texte) + connaissances de cycle 4 |
| Techno Q1 | Confort (une seule commande), sécurité (verrouillage, alarme, volets, attente si présence), économies d'énergie (lumières éteintes, volets = isolation) | Texte du scénario « Je sors » + texte accompagnant la figure 4 |
| Techno Q2 | Tableau A : porte/alarme → sécurité ; lumières → économies d'énergie (confort) ; volets → sécurité + économies + confort | Texte de la Q1 (champs nommés : confort, sécurité, économies d'énergie) ; figure 2 en image |
| Techno Q3 | Tableau B : chaîne d'information = capteur de position, émetteur wifi, récepteur wifi, commande du moteur ; chaîne d'énergie = batterie, moteur | Figure 3 (composants et rôles en texte) |
| Techno Q4 | Test « Présence détectée ? » : OUI → afficher « Présence maison » ; NON → verrouiller la porte, éteindre les lumières, fermer les volets, activer l'alarme | Algorigramme de la figure 4 (texte, branches OUI/NON) + texte explicatif |

Vérifications refaites pendant la relecture : comparaison 0,17 < 0,50 UI/mL ; cohérence du
sens des branches de l'algorigramme avec le texte (« si une présence est détectée… le message
s'affiche et met le scénario en attente ; si la maison est vide le scénario s'applique
normalement ») — la branche OUI porte bien le message et la branche NON les quatre actions.
Le brut et le guidé sont cohérents entre eux (mêmes réponses, mêmes tableaux, mêmes limites).

## Limites de la source (figures absentes du texte)

Le sujet a été fourni en texte sans OCR ; trois éléments s'appuient sur des images. Rien
n'a été inventé à partir de ces images : la méthode est donnée, la réponse déductible du
texte est indiquée, et la limite est répétée dans le brut et dans le guidé.

1. **SVT Q4, deuxième volet (température de survie maximale du parasite), gravité : limite à lever avant publication.**
   Le graphique « Durée de survie du parasite selon la température » du document 3 est une
   image. La méthode publiée est la lecture de l'abscisse du point le plus haut de la courbe ;
   aucune température n'est avancée. À fermer sur le PDF officiel du sujet 24PROSCMEAG1.
2. **Techno Q2 (quatrième champ d'application de la domotique), gravité : mineure.**
   La figure 2 représente « les 4 champs d'application de la domotique » ; seuls trois sont
   nommés dans le texte extrait (sécurité, confort, économies d'énergie, cités dans la Q1).
   Le tableau A publié associe les fonctions à ces trois champs ; le quatrième champ, s'il
   intervient dans le corrigé attendu, se lit sur la figure 2. À vérifier sur le sujet original.
3. **Techno Q4 (blocs exacts du document réponse n°2), gravité : mineure.**
   Le programme à compléter (page 8/8) est une image. La logique publiée (test « Présence
   détectée ? », branche « alors » = message « Présence maison », branche « sinon » = les quatre
   actions dans l'ordre) est entièrement déductible de l'algorigramme de la figure 4, qui figure
   en texte ; les noms exacts des blocs et la forme de la boucle (répéter indéfiniment ou non)
   sont à vérifier sur le document réponse original.

Note : la figure 1 (scénario « Je sors ») et la figure 3 (composants du verrouillage) sont
entièrement décrites en texte dans le sujet (liste des actions, liste des composants avec
leurs rôles), et les documents réponse n°1 (tableaux A et B) listent leurs lignes en texte :
les réponses correspondantes (Q1, Q2, Q3) sont donc certaines.

## Défauts relevés et décisions

- Aucune erreur factuelle détectée dans les réponses fondées sur le texte du sujet.
- SVT Q3 : la question porte sur les risques ET sur les conséquences pour le suivi ; la
  réponse publiée distingue explicitement les deux (document 1 pour les risques sur le fœtus,
  document 2 pour la sérologie mensuelle), comme l'exige l'énoncé.
- Techno Q4 : le sens des branches OUI/NON a été vérifié contre le texte qui accompagne la
  figure 4 pour éviter l'inversion classique (message « Présence maison » côté OUI, actions
  côté NON).
- Techno Q2 : l'énoncé « une fonction peut avoir plusieurs champs d'application » est
  respecté : la fermeture des volets est associée à plusieurs champs.
- Aucun contenu fabriqué à partir des figures manquantes ; chaque élément non lisible est
  explicitement signalé comme limite dans le brut, dans le guidé et dans cette revue.

## Synthèse

- Erreurs majeures : 0.
- Erreurs mineures : 0.
- Limites liées à la source (figures absentes) : 3, dont 1 à lever avant publication
  (température de survie maximale du parasite, SVT Q4), 2 de vérification secondaire
  (quatrième champ d'application de la figure 2, blocs exacts du document réponse n°2).
- Recommandation : récupérer le PDF officiel du sujet 24PROSCMEAG1 et fermer les trois
  limites ci-dessus avant toute publication des deux corrigés.
