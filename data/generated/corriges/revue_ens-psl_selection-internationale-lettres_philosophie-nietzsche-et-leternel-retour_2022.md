# Revue du corrigé — ENS-PSL Sélection internationale Lettres, Philosophie, Nietzsche et l’éternel retour, 2022

Relecture du corrigé IA (brut et guidé) pour le sujet
`data/sources/annales/ens-psl_selection-internationale-lettres_philosophie-nietzsche-et-leternel-retour_2022/sujet.txt`.
Périmètre : forme des deux fichiers, fidélité au sujet, citations, contraintes LaTeX, taille du guidé par rapport au brut. Aucun `meta.json` produit (hors périmètre demandé pour ce lot).

## Source et limites de lisibilité

- Le sujet a été extrait en texte clair intégral : l’aphorisme du *Gai Savoir* (édition de 1887, cité § 381) est complet, les quatre questions (1, 2, 3, 4 a-d) sont lisibles. **Aucune figure illisible** : aucune réponse n’a donc été déduite d’une image, aucune valeur n’a été inventée, et aucune limite de ce type n’a à être signalée dans les corrigés.

## Vérifications de forme effectuées

- En-têtes exacts : `# ENS-PSL Sélection internationale Lettres — Philosophie — Nietzsche et l’éternel retour 2022 · Corrigé` (brut) et `… · Corrigé guidé` (guide), suivis de la ligne d’avertissement en italique et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Épreuve à questions : `### Q1` à `### Q4` dans l’ordre du sujet, chacune suivie d’un unique `#### Solution` ; les sous-questions a-d de la Q4 sont traitées à l’intérieur de la solution de Q4, sous les labels **a.** à **d.**, sans renumérotation.
- Guide : au moins un bloc `> [!INDICATION]` avant chaque `#### Solution` (Q1, Q2, Q3 : trois indications graduées ; Q4 : deux indications), blocs `> [!METHODE]` et `> [!PIEGE]` ajoutés quand ils apportent quelque chose, et rappels de cours (« Rappel de cours » dans la présentation, « Compléments de cours » avant le bilan).
- Taille : brut = 13 047 octets, guide = 23 031 octets, soit un rapport d’environ 1,76 (supérieur au minimum de 1,2).
- LaTeX : aucune formule mathématique dans ce corrigé de philosophie, donc aucune paire `$$` ; aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Zéro bloc d’encadré pédagogique (`[!INDICATION]` etc.) dans le brut, conformément à la doctrine.

## Vérifications de contenu

- Numérotation : les quatre questions du sujet sont traitées, dans l’ordre, aucune sautée.
- Citations entre guillemets : limitées au texte du sujet lui-même, reproduit mot pour mot (« Tu es un dieu et jamais je n’entendis rien de plus divin ! », « veux-tu ceci encore une fois et encore d’innombrables fois ? », « cette araignée et ce clair de lune entre les arbres », « ce sceau ultime et éternel », « le poids le plus lourd » comme titre consacré de l’aphorisme). Tout le reste est paraphrasé sans guillemets (par exemple pour le Prologue de Zarathoustra ou la « révolte des esclaves dans la morale »), afin de ne citer aucune traduction mot pour mot hors du texte fourni.
- Références bibliographiques : titres et dates usuels de Nietzsche (*La Naissance de la tragédie* 1872, *Humain, trop humain* 1878, *Aurore* 1881, *Le Gai Savoir* 1882/1887, *Ainsi parlait Zarathoustra* 1883-1885, *Par-delà bien et mal* 1886, *La Généalogie de la morale* 1887, *Le Crépuscule des idoles* 1888, *Ecce Homo*), aucun auteur incertain cité.

## Erreurs trouvées et corrections apportées

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Q1 | Risque de contrevérité éditoriale sur la numérotation de l’aphorisme du démon dans les éditions successives du *Gai Savoir* | mineure | On s’en est tenu à la référence du sujet (§ 381, édition de 1887) sans affirmer de renumérotation interne. |
| Q2 | Confusion possible entre l’expérience de pensée publiée et l’hypothèse cosmologique de l’éternel retour | majeure (hors-sujet si confondue) | Distinction explicite rétablie dans le brut et le guide, l’hypothèse cosmologique étant signalée comme propre aux notes posthumes et hors du texte du sujet. |
| Q3 | « Sceau » d’abord lu comme ornement ; « approbation » et « sceau » pris pour deux actes | mineure | Solution réécrite : un seul acte (sceller = certifier), « ultime » = sans au-delà, « éternel » = valable pour la répétition indéfinie. |
| Q4c | Surhomme présenté comme un individu ou une espèce | majeure (contre-sens) | Corrigé : le surhomme est une tâche, un « sens de la terre », créateur de valeurs, non une race. |
| Q4a | Nihilisme défini par le sens commun (« rien n’a de sens ») | mineure | Corrigé : processus de dévaluation des valeurs suprêmes, nihilisme passif/actif distingués. |

## Bilan de la revue

- Erreurs majeures corrigées : 2 (Q2, Q4c) ; erreurs mineures corrigées : 3 (Q1, Q3, Q4a) ; questions non traitées : 0.
- Les deux corrigés sont conformes à la doctrine (gabarit à questions, en-têtes, sections, indications graduées dans le guide, taille du guidé ≥ 1,2 × le brut) et au contrat de fichiers demandé : exactement trois fichiers dans le répertoire du lot, pas de `meta.json`.
