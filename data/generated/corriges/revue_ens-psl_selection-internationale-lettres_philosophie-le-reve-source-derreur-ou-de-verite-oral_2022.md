# Revue — ens-psl_selection-internationale-lettres_philosophie-le-reve-source-derreur-ou-de-verite-oral_2022

Relecture des deux corrigés produits pour l'oral de philosophie de la sélection internationale ENS-PSL, filière Lettres, session 2022 (épreuve du 8 février 2022).

## Contrat de fichiers

- Répertoire : `data/generated/corriges/_lot/ens-psl_selection-internationale-lettres_philosophie-le-reve-source-derreur-ou-de-verite-oral_2022/`.
- Exactement trois fichiers écrits : `corrige-brut_ens-psl_selection-internationale-lettres_philosophie-le-reve-source-derreur-ou-de-verite-oral_2022.md`, `corrige-guide_ens-psl_selection-internationale-lettres_philosophie-le-reve-source-derreur-ou-de-verite-oral_2022.md`, `revue_ens-psl_selection-internationale-lettres_philosophie-le-reve-source-derreur-ou-de-verite-oral_2022.md`. **Aucun `meta.json`** (non demandé pour ce lot).
- En-têtes conformes : `# ENS-PSL Sélection internationale Lettres — Philosophie — le rêve, source d’erreur ou de vérité (oral) 2022 · Corrigé` (brut) et `· Corrigé guidé` (guide), suivis de la ligne `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`, puis de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.

## Structure

- Gabarit « à questions » retenu, conformément à la table de détection de `docs/CORRIGES.md` (philosophie → gabarit à questions, inchangé), comme pour les oraux de philosophie déjà publiés (`bel_bl_philosophie-oral-tronc-commun-12-juin_2024`, `ens-de-lyon_series-a-l_philosophie-oral_2026`).
- Le `sujet.txt` (lu en entier, 953 octets) liste **quatre candidats**, chacun avec un exposé oral de 15 minutes suivi d'un entretien de 15 minutes avec le jury : les quatre titres sont traités dans l'ordre exact du sujet, `### Q1` à `### Q4`, chacun suivi d'une ligne `**Problématique**` puis d'une `#### Solution`. Aucune entrée du sujet n'est omise.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Guide : deux `> [!INDICATION]` graduées avant chacune des quatre `#### Solution` (elles orientent sans livrer la problématique ni le plan) ; blocs `> [!METHODE]` et `> [!PIEGE]` à chaque question ; un seul bloc `> [!JURY]` (Q3), formulé sans guillemets ni attribution, donc sans fausse citation de rapport ; une ligne « En entretien, le jury peut revenir sur… » par question ; un bloc « Rappel de cours » après chaque question. Taille : brut = 13 046 octets, guide = 26 247 octets, soit un rapport d'environ 2,01 (règle : au moins 1,2).
- Brut sans aucun encadré pédagogique (`[!INDICATION]`, `[!METHODE]`, `[!PIEGE]`, `[!JURY]` absents du brut).

## Erreurs trouvées à la relecture et corrections

1. **Date erronée (Q1, brut et guidé)** : *De la divination* de Cicéron était daté « 45 av. J.-C. » ; l'ouvrage a été écrit en 44 av. J.-C. Corrigé en « 44 av. J.-C. » à tous les endroits (solution Q1 du brut ; solution, rappel de cours et bilan du guidé ; bilan du brut).
2. **Référence lâche (Q2, guidé)** : la solution du guidé mentionnait le *Gestell* (« arraisonnement ») sans œuvre citée ; remplacé par la référence précise « La Question de la technique » (Heidegger, 1953), comme dans le brut.
3. **Accent manquant (bilan du guidé)** : « La technique est-elle une metaphysique ? » → « métaphysique ».
4. **Vérification des titres et dates** : aucun texte d'auteur n'est placé entre guillemets dans les deux corrigés (tous les propos sont paraphrasés), conformément à la règle « aucune citation inventée ». Les guillemets ne servent qu'aux intitulés des sujets et aux titres d'articles (« La différance », « La Question de la technique »).

## Références vérifiées (auteur, titre, date)

Platon, *République*, livre VII (IVe siècle av. J.-C.) ; Descartes, *Méditations métaphysiques*, première méditation (1641) ; Hobbes, *Léviathan*, chapitre 2 (1651) ; Cicéron, *De la divination* (44 av. J.-C.) ; Artémidore d'Éphèse, *Oneirocritique* (IIe siècle apr. J.-C.) ; Freud, *L'Interprétation du rêve* (1899) ; Rousseau, *Les Rêveries du promeneur solitaire* (1776-1778) ; Heidegger, *Être et Temps* (1927), *Qu'est-ce que la métaphysique ?* (1929), *Kant et le problème de la métaphysique* (1929), « La Question de la technique » (1953), *Lettre sur l'humanisme* (1947) ; Derrida, « La différance » (1968, dans *Marges de la philosophie*, 1972) ; Levinas, *De l'existence à l'existant* (1947), *Autrement qu'être ou au-delà de l'essence* (1974) ; Canguilhem, *Le Normal et le pathologique* (1943, 2e éd. 1966), *La Connaissance de la vie* (1952) ; Comte, *Cours de philosophie positive* (1830-1842) ; Foucault, *Histoire de la folie* (1961), *Surveiller et punir* (1975) ; Nietzsche, *La Généalogie de la morale* (1887) ; Arendt, *La Condition de l'homme moderne* (1958), *De la révolution* (1963) ; Marx, *Le 18 Brumaire de Louis Bonaparte* (1852) ; Augustin, *La Cité de Dieu* (413-426).

Toutes ces références sont des œuvres réelles avec des dates standard ; aucune n'a été inventée. Les dates de première publication sont celles des éditions de référence usuelles.

## Format technique

- Aucun bloc mathématique `$$…$$` dans les deux corrigés : les règles de formule (une seule relation par bloc `$$…$$`, pas de `\begin{align}`, `\newcommand`, TikZ, matrices hors `pmatrix`) ne s'appliquent donc pas ici ; aucun caractère de contrôle ; UTF-8 propre, français soigné, sans emoji.
- Titres de questions : `### Q1` à `### Q4` avec l'intitulé exact du sujet (apostrophes typographiques conservées) ; chaque question suivie de `**Problématique**` puis de `#### Solution`, dans le brut et dans le guidé.

## Limites de la source

- `data/sources/annales/ens-psl_selection-internationale-lettres_philosophie-le-reve-source-derreur-ou-de-verite-oral_2022/sujet.txt` est un texte intégral (953 octets) : il ne contient **aucune image ni figure illisible**, donc aucun contenu n'a dû être traité « par méthode seule » et **rien n'a été inventé** pour compenser un document manquant.
- Le sujet ne donne que les intitulés des quatre exposés et le déroulement (exposé de 15 minutes, entretien de 15 minutes) : chaque solution est un traitement modèle (problématique, trois temps, références datées, conclusion), **un plan possible, non un corrigé type unique**. Aucun rapport de jury ni aucune copie IA source n'accompagnent cette épreuve dans les sources : le bloc `[!JURY]` du guidé se contente d'exigences générales de l'oral, formulées sans guillemets ni attribution.

## Bilan de la revue

- Erreurs majeures : 0. Erreurs mineures corrigées : 3 (points 1, 2 et 3 ci-dessus ; le point 4 est une vérification sans correction). Questions non traitées : 0 (les quatre candidats du sujet sont couverts, Q1 à Q4).
- Les deux corrigés restent des propositions de traitement, non des corrigés officiels : l'en-tête « non officiel » le rappelle.

erreurs_majeures: 0
erreurs_mineures: 3
questions_non_traitees_source: 0
