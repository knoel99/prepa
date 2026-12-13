# X-ENS PSI — Anglais 2020 · Revue du corrigé

## Identification du sujet

La lecture intégrale de `data/sources/annales/x-ens_psi_anglais_2020/sujet.txt` donne une notice de huit lignes. Le champ `lien_source` identifie `2020_MPPC_sujet_Ang.pdf`. Le registre local `src/bellecopie/corpus/banques_donnees/mp_pc_psi_francais_langues_2020.py` rattache cette même adresse à l’épreuve d’anglais MP-PC-PSI de 2020.

Le texte intégral et le fac-similé se trouvent dans `data/sources/annales/x-ens_mp-pc-psi_anglais_2020/`. La garde du PDF confirme les trois filières, l’épreuve nº 6 et le code XEULCR. Les neuf pages ont été examinées. Les consignes figurent en page 1, les articles de Kilgour, Deming et Schmidt aux pages 3 à 7, le graphique en page 8 et l’éditorial de Papazian en page 9.

La revue porte sur les deux versions rédigées pour la PSI. Aucune copie initiale à noter ni aucun rapport de jury n’ont servi de source. La règle de `docs/CORRIGES.md` sur les épreuves mixtes de langue s’applique ici. Les repères éditoriaux Q1 et Q2 correspondent aux productions A et B. La page de garde ne numérote pas de questions.

## Difficultés de la source et traitement

| Localisation | Gravité pour la correction | Constat et traitement |
|---|---|---|
| Notice PSI | Bloquante sans le dossier commun | La notice résume le thème. Le sujet commun identifié par la même référence fournit les consignes et les cinq pièces. |
| A, document 4 | Majeure pour la synthèse | L’extraction texte ne livre que l’en-tête. Les huit couples de valeurs, la légende et la note sont lisibles dans le PDF local. Le guide restitue les valeurs et calcule les écarts en points. |
| B, numérotation | Mineure | Le document 5 annoncé en page 1 porte le repère « B – Document 1 » en page 9. Les deux mentions désignent le même éditorial. Il intervient uniquement dans la seconde production. |

## Vérification du fond

- **A, documents 1 et 3.** Les témoignages d’étudiants de McGill éclairent les motifs de persévérance au Canada. Les baisses relevées par Schmidt concernent les États-Unis, avec des références temporelles distinctes en histoire et en anglais. Le cas des académies militaires étaye une hypothèse sur les choix d’orientation. La rédaction garde le modal *may* et distingue l’évolution des inscriptions de celle des débouchés.
- **A, document 2.** La prime de 37 % est celle des diplômés d’informatique et d’ingénierie par rapport aux diplômés d’histoire et de sciences sociales de 23 à 25 ans travaillant à temps plein en 2017. Le rattrapage vers 40 ans concerne des moyennes. Les 111 870 dollars cités dans l’article se rapportent à l’ensemble des hommes diplômés.
- **A, document 4.** Les répondants sont les employeurs dans les deux séries. L’écart de 43,2 points entre 100 % et 56,8 % pour l’esprit critique et la résolution de problèmes se compare aux 2,5 points entre 68,8 % et 66,3 % pour le numérique. La relation entre formation et compétences est attribuée à Deming. Le graphique ne classe aucune filière.
- **B.** La remarque sur la vente de chaussures est attribuée aux détracteurs des humanités. La réponse discute l’argument commercial de Papazian, son parallèle avec la Renaissance et sa proposition de projets locaux. Le guichet municipal relève d’une hypothèse introduite par *Imagine*. L’interprétation de *King Lear* (acte I, scène 1) appartient à la réponse personnelle. Aucun propos fictif n’est attribué à l’éditorialiste.

## Décomptes et bilan

Le compteur `benchmark.grader.compter_mots` est appliqué séparément aux deux productions anglaises avec les noms des auteurs. Les titres anglais sont inclus dans les nombres annoncés. Les lignes françaises de présentation, les problématiques éditoriales et les séparateurs sont hors décompte. La question posée dans l’introduction anglaise de A est comprise dans le texte.

| Production | Limites du sujet | Avec titre | Hors titre |
|---|---:|---:|---:|
| A — Synthèse | 600 à 675 mots | 650 | 644 |
| B — Opinion | 500 à 600 mots | 577 | 572 |

Les deux textes anglais sont identiques dans le brut et le guidé. Les deux fourchettes sont respectées avec ou sans les titres. Les douze solutions du guidé, étapes de préparation comprises, sont chacune précédées d’au moins une indication. Aucune difficulté de lecture du graphique ne subsiste et les deux productions sont traitées intégralement.
