# ENS de Lyon Séries LA/LV/SH (A/L) — Composition française (écrit) 2019 · Revue

## État de la copie

La dissertation et son plan commenté traitent l’unique consigne de la page LCU 971. Il s’agit d’une rédaction originale relue dans ses deux versions. Aucune copie antérieure de cette épreuve n’a été fournie pour comparaison.

**Réserve majeure sur le corpus.** La consigne demande expressément de se référer « en particulier aux œuvres au programme ». La page ne les énumère pas. Je n’ai trouvé dans le dépôt ni la liste annuelle de composition française A/L pour 2019 ni le texte complet du rapport qui permettrait de la recouper. Les analyses sont rédigées et les passages localisés, mais la priorité effectivement donnée aux œuvres prescrites reste à vérifier avant publication. Le tableau du guide indique l’emploi des textes dans ce devoir. Il ne vaut pas liste officielle.

## Lecture et identification de la source

- Le fichier `data/sources/annales/ens-de-lyon_series-la-lv-sh-a-l_composition-francaise-ecrit_2019/sujet.txt` a été lu en entier. Il contient un seul octet, le saut de page de valeur hexadécimale `0C`. Aucune lettre de l’énoncé n’y est transcrite.
- Le fichier `sujet.pdf` du même répertoire contient une page numérisée sans couche de texte. La lecture de la page entière puis l’agrandissement du bas de page ont permis de relever la citation, les deux coupures entre crochets, la référence à la page 12 de l’essai d’Isabelle Daunais et la consigne finale. L’empreinte SHA-256 du PDF correspond à la notice du sujet de Lyon dans `docs/couverture-nationale/collecte-masse/lot-E.tsv`.
- La page porte les repères LCU 971 et J. 19 1063, la mention de la Banque d’épreuves littéraires, la session 2019, une durée de six heures et l’interdiction de la calculatrice. Elle ne fixe aucun nombre de mots. Aucune annexe, figure ou portion de l’énoncé ne reste à déchiffrer.
- La notice du rapport de composition française et d’explication de texte dans le même registre reproduit seulement le début de la citation. Aucune appréciation n’a été attribuée au jury. L’énoncé et sa référence ont été contrôlés sur le fac-similé. Le dépôt ne permet pas de collationner l’ensemble des citations littéraires avec les éditions du concours.

## Relecture du raisonnement

| Passage | Risque et importance | Traitement retenu |
|---|---|---|
| Introduction et analyse du sujet | Contresens majeur sur le sujet grammatical de la deuxième phrase | La citation conserve l’antécédent de « les » et la relation causale dans « c’est parce qu’il les a d’abord tournés vers le passé ». Le roman regarde en arrière. Ses héros peuvent ignorer ce qu’il donne à voir. |
| Premier mouvement | Réduire la disparition à un événement historique ou faire des géants un fait historique | Cervantès met en jeu la mémoire des livres. Balzac fait éprouver les conséquences du décès officiellement enregistré. Chez Stendhal, la distinction entre les perspectives de carrière et l’idéal de Julien explique pourquoi le modèle militaire continue d’agir. |
| Deuxième mouvement, Mme de Lafayette et Montesquieu | Confondre l’autorité morale, l’efficacité de la contrainte et la vérité d’une croyance | Le destinataire réel de la lettre égarée est le vidame de Chartres. La jalousie éprouvée à tort éclaire le refus de la princesse. Pour Roxane, la contrainte persiste en l’absence d’assentiment. La copie ne prête aucune réponse à Usbek après l’ultime lettre. |
| Deuxième mouvement, Diderot et Baudelaire | Confondre l’incertitude et la liberté ou éluder le superlatif initial | L’ouverture de Diderot distingue le savoir du personnage, la liberté du conteur et l’attente du lecteur. Le changement de vers dans « Le Cygne » fournit un critère de comparaison entre les arts. |
| Dernier mouvement, Prévost et Proust | Inverser la chronologie des événements et l’ordre de leur découverte | Amiens précède Pacy dans la vie de Des Grieux. Le convoi est présenté en premier au lecteur. Le second séjour à Balbec sépare la connaissance de la mort et l’expérience du deuil. |
| Dernier mouvement, Flaubert | Faire passer une interprétation pour une intention avouée du personnage | Le passage de la reconnaissance de Sénécal aux voyages de Frédéric est distingué du bilan des deux amis au dernier chapitre. Le contraste entre leurs souvenirs et la mémoire du lecteur reste une hypothèse de lecture. |
| Fin du devoir | Omettre la portée de « notre existence » | Le titre définitif du récit de Balzac et l’accord au pluriel d’« inimitables » chez Mme de Lafayette conduisent à la question du jugement que porte le lecteur. La conclusion revient à Vergy. |

## Contrôles éditoriaux

La règle particulière des épreuves rédactionnelles de `docs/CORRIGES.md` s’applique. Dans le brut, l’introduction présente le sujet et la conclusion en fait le bilan. Quatre lignes de séparation isolent les cinq mouvements de la copie. Aucun intertitre, numéro de question ou encadré pédagogique n’interrompt le devoir.

Le guide contient les huit rubriques du gabarit dissertation, trois parties et neuf sous-parties en puces. Quinze indications précèdent les six solutions, à raison de deux ou trois par étape. Quatre rappels de cours et quatre encadrés de pièges complètent le plan. La problématique, l’introduction et la conclusion sont identiques dans les deux versions. Le temps de travail proposé totalise six heures.

Les contrôles communs, de densité, de figures et de structure rédactionnelle de `scripts/verifier_corriges.py` ont été appliqués en mémoire, sans erreur ni alerte. Le guide représente environ 1,97 fois le brut en caractères. Les trois fichiers Markdown sont en UTF-8, sans formule ni caractère de contrôle autre que les retours à la ligne. Aucun fichier de métadonnées n’a été créé.
