# Revue — psyen_concours_sujet-474901_2026

Relecture du corrigé rédigé pour le sujet 474901 (PsyEN concours, session 2026) : sources, choix de gabarit, vérifications de forme, erreurs et limites.

## Sources lues

- `data/sources/annales/psyen_concours_sujet-474901_2026/sujet.txt`, lu en entier (62 lignes, 3 pages extraites) : en-tête ministériel, extrait de Martine Alcorta (« Les caractéristiques psychologiques des élèves : la face cachée de l’école », *Le Journal des psychologues*, 2008/7), question unique explicite « 1- Vous commenterez cet extrait et vous dégagerez une problématique relative aux apprentissages scolaires et à leur compréhension à la lumière des recherches en psychologie », puis amorce d’un second extrait en page 3.
- `data/sources/annales/psyen_concours_sujet-474901_2026/sujet.pdf` : fichier binaire, non lisible avec les outils de lecture de fichiers disponibles dans cette session ; le `.txt` fait donc foi.
- `docs/CORRIGES.md` (doctrine), `data/generated/corriges/_ref/exemple_brut.md` et `exemple_guide.md` (forme), `docs/prompts/corriges-lot.md` (brief de lot).
- Sujets PsyEN voisins lus pour les conventions (`psyen_concours_sujet-474835_2026`, `474889`, `474892`, `474898` — ce dernier a un texte source identique à 474901).

## Limite majeure de la source

La page 3 du `sujet.txt` s’interrompt en pleine phrase (« … elles sont largement influencées par l’origine sociale des élèves, même si elles peuvent plus ou moins ») au début d’un second extrait consacré à l’égalité des chances et aux inégalités de réussite scolaire. **Aucune question n’accompagne ce second extrait de façon lisible dans la source**, et les pages suivantes ne sont pas extraites (le PDF est binaire). Conséquence retenue : le corrigé traite la seule question explicite du sujet (question 1) ; le second extrait n’est pas traité, seul son amorce visible est signalée dans la présentation, et **rien n’a été inventé** (pas de question reconstruite, pas de contenu attribué à la suite du sujet). Cette limite est rappelée dans la section « Présentation du sujet » et le « Bilan » des deux corrigés.

## Choix de gabarit

La question du sujet est numérotée (« 1- ») et l’épreuve n’est ni une dissertation, ni une question contemporaine, ni une synthèse, ni une contraction : c’est le **gabarit à questions** qui s’applique (`### Q1` puis `#### Solution`), et non le gabarit rédactionnel de la section « Épreuves rédactionnelles » de `docs/CORRIGES.md`. À l’intérieur de la solution, la règle des épreuves littéraires du gabarit à questions est appliquée : une proposition complète (le commentaire rédigé), précédée d’une ligne annonçant la problématique (`**Problématique** : …`), sans titre `##` ni numérotation apparente dans le corps (séparateurs `* * *`), sans méta-commentaire.

## Erreurs trouvées et corrections retenues

| Question | Problème repéré | Gravité | Correction retenue |
|---|---|---|---|
| Source (hors Q) | Second extrait de la page 3 tronqué, sans question lisible ; risque de le traiter comme une question ou d’inventer sa suite | Majeure | Non traité ; limite signalée dans la présentation et le bilan des deux corrigés, et dans cette revue |
| Q1 | Risque de choisir le gabarit rédactionnel (dissertation) | Mineure | Gabarit à questions retenu : la question est numérotée « 1- » dans le sujet ; commentaire complet en solution, ligne `**Problématique**` en tête |
| Q1 | Risque de références imprécises ou de citations inventées | Majeure (évitée) | Uniquement des références vérifiables (liste ci-dessous) ; les seuls passages entre guillemets sont des citations exactes de l’extrait du sujet |
| Q1 | Risque de méta-commentaire dans le brut | Mineure | Aucun commentaire méta dans la solution ; présentation et bilan rejetés hors du corps de la copie |

## Vérifications de forme

- En-têtes exacts : `# PsyEN Concours — Sujet 474901 2026 · Corrigé` (brut) et `… · Corrigé guidé` (guide), suivis de la ligne d’avertissement en italique puis de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; une seule question traitée : `### Q1` + `#### Solution`.
- Guide : quatre blocs `> [!INDICATION]` gradués avant la `#### Solution` (aucune indication ne donne la problématique ni le plan) ; blocs `> [!METHODE]`, `> [!PIEGE]`, `> [!JURY]` (exigences générales de rédaction, sans guillemets ni attribution de rapport) ; rappels de cours dédiés après la solution.
- Tailles constatées à l’écriture : brut 12 985 octets, guide 20 663 octets, soit un rapport d’environ **1,59** (≥ 1,2 requis).
- LaTeX : aucune formule mathématique dans cette épreuve (aucun bloc `$$`), donc aucun risque de `\begin{align}`, `\newcommand`, TikZ ; aucune matrice.
- Aucun caractère de contrôle, aucun emoji, français soigné, apostrophes typographiques.
- Fichiers écrits : exactement trois, dans `data/generated/corriges/_lot/psyen_concours_sujet-474901_2026/` (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) ; pas de `meta.json` (hors périmètre demandé).

## Références utilisées (vérifiables)

Bandura (1977), « Self-efficacy: Toward a unifying theory of behavioral change », *Psychological Review* ; Bandura (1986), *Social Foundations of Thought and Action* (cité par le sujet lui-même) ; Dweck (1986), « Motivational processes affecting learning », *American Psychologist* ; Ames (1992), « Classrooms: Goals, structures, and student motivation », *Journal of Educational Psychology* ; Elliot et McGregor (2001), « The 3 × 2 achievement goal framework », *Journal of Personality and Social Psychology* ; Weiner (1985), « An attributional theory of achievement motivation and emotion », *Psychological Review* ; Fredricks, Blumenfeld et Paris (2004), « School engagement », *Review of Educational Research* ; Black et Wiliam (1998), « Assessment and classroom learning », *Assessment in Education* ; Vygotski (1934), *Pensée et langage* ; Rosenthal et Jacobson (1968), *Pygmalion in the Classroom* ; Hattie (2009), *Visible Learning* ; Bourdieu et Passeron (1970), *La Reproduction* ; Boudon (1973), *L’Inégalité des chances* ; Bernstein (1975), *Class, Codes and Control* (cité tel quel dans un autre sujet du corpus) ; enquêtes de victimation et de climat scolaire perçu de la DEPP.

## Incertitudes restantes

- Le contenu des pages du sujet non extraites dans le `sujet.txt` (fin du second extrait et éventuelle question associée) est inconnu dans cette session ; si une source lisible complémentaire est fournie, il faudra compléter le corrigé.
- Aucun rapport de jury de la session 2026 n’étant disponible, aucun bloc `> [!JURY]` ne cite de rapport ; le bloc utilisé formule des exigences générales de rédaction sans attribution.
