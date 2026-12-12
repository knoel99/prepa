# X-ENS MP-PC-PSI — Chinois 2018 · Revue du corrigé

## Sources et limites

Le fichier `data/sources/annales/x-ens_mp-pc-psi_chinois_2018/sujet.txt` a été lu en entier. Il contient six sauts de page, seuls caractères de la transcription. Les six pages du `sujet.pdf` du même dossier ont été lues localement, y compris le graphique de la page 4 et la fin du glossaire de l’éditorial en page 6. Les deux compositions sont rédigées directement à partir de ce dossier.

La garde propre au chinois manque dans le cahier et le rapport écrit reste indisponible dans le dossier local. Les quatre heures, le titre obligatoire de la synthèse et les fourchettes de 600 à 675 et de 500 à 600 « mots » sont documentés par l’entrée Chinois de `src/bellecopie/corpus/banques_donnees/mp_pc_psi_francais_langues_2018.py`, qui référence la notice de session. Les pages de garde des sujets d’anglais, d’allemand et d’espagnol de la même session corroborent ces consignes communes.

## Vérifications de fond

| Périmètre | Risque de contresens | Traitement retenu |
| --- | --- | --- |
| A, document 1 | Transformer un projet en service déjà généralisé. | Le vélo et le commerce illustrent les usages décrits. La possibilité de faciliter le paiement dans les bus et les métros est liée à la réduction envisagée du temps de scan. |
| A, document 2 | Confondre le souhait de 王霞 et l’issue de la livraison. | La copie précise les 18 yuans à verser et attribue à 王霞 la demande d’une nouvelle visite après le travail de sa fille. Le récit s’arrête à cette demande et à sa réaction. |
| A, document 3 | Donner une portée statistique au témoignage du voleur. | Les portefeuilles sans espèces et le report vers le vol de téléphones restent attribués au témoin de Jinan. |
| A, document 4 | Confondre l’unité des effectifs ou la population sur laquelle porte un taux. | L’axe des barres est gradué en 万人, soit en dizaines de milliers de personnes. Les deux taux sont rapportés aux internautes et aux internautes sur téléphone, respectivement. |
| B, document 5 | Limiter l’éditorial au confort du paiement ou attribuer au dossier des mesures de régulation. | La réponse traite le cumul des traces de paiement, la concurrence entre les plateformes et la défiance de 董云峰 envers leur surveillance. La pharmacie est un cas hypothétique. Les garanties proposées relèvent de l’argumentation de la copie. |

### Lecture du graphique

La lecture chiffrée repose sur la page 4 du PDF local, où figurent les dates, les deux axes, les légendes et les valeurs imprimées. La méthode consiste à relever, pour chaque date, les étiquettes des barres d’effectifs en 万人 et celles des courbes de taux, puis à convertir les effectifs avant de rapprocher les séries. Pour le paiement sur téléphone, les deux barres donnent 46 920 puis 50 185 dizaines de milliers d’utilisateurs, soit 469,20 puis 501,85 millions. Les courbes donnent 67,5 % puis 69,4 % pour le paiement en ligne parmi les internautes, et 64,9 % puis 68,0 % pour le paiement sur téléphone parmi les internautes sur téléphone.

## Vérifications de forme et de longueur

Les deux corrigés présentent une synthèse titrée en chinois des documents 1 à 4 et un texte d’opinion en chinois en réponse au document 5. Le brut présente les compositions en paragraphes continus entre la présentation et le bilan. Le guidé reprend leur texte intégral et donne une indication avant chaque solution.

Les fourchettes générales sont exprimées en « mots ». Faute de règle de décompte propre au chinois attestée pour cette session dans les pièces locales, un sinogramme vaut ici une unité. Le titre, la problématique éditoriale, la ponctuation et les séparateurs Markdown sont exclus. Le corps de la synthèse compte **607 sinogrammes** et celui du texte d’opinion **529 sinogrammes**. Les totaux avec ponctuation du corps sont respectivement de 661 et 581 caractères.
