# Revue — psyen_concours_sujet-474898_2026

Relecture des deux corrigés rédigés pour le sujet PsyEN Concours 474898 2026 (session 2026) : vérifications de forme, de couverture du sujet, et limites de la source. Aucun méta.json produit (hors périmètre demandé).

## Fichiers produits

- `corrige-brut_psyen_concours_sujet-474898_2026.md` (13 282 octets)
- `corrige-guide_psyen_concours_sujet-474898_2026.md` (28 109 octets, soit 2,12 × le brut ; règle : au moins 1,2 ×)
- `revue_psyen_concours_sujet-474898_2026.md` (le présent fichier)

## Périmètre

Le sujet a été lu en entier (extraction texte `data/sources/annales/psyen_concours_sujet-474898_2026/sujet.txt`, 62 lignes) : en-tête ministériel de la page de garde, extrait de Martine Alcorta (« Les caractéristiques psychologiques des élèves : la face cachée de l'école », Le Journal des Psychologues, 2008/7), la question 1 (« Vous commenterez cet extrait et vous dégagerez une problématique relative aux apprentissages scolaires et à leur compréhension à la lumière des recherches en psychologie. »), puis l'amorce d'un second texte en page 2, tronquée en pleine phrase (« Le système éducatif français repose sur une valeur fondamentale, celle de l'égalité des chances. Pourtant, les inégalités de réussite scolaire existent bel et bien et elles sont largement influencées par l'origine sociale des élèves, même si elles peuvent plus ou moins »), et une page 3 ne portant que « Tournez la page S.V.P. ».

## Vérifications de forme

- En-têtes exacts : `# PsyEN Concours — Sujet 474898 2026 · Corrigé` (brut) et `# PsyEN Concours — Sujet 474898 2026 · Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Épreuve à questions : `### Q1` et `### Q2`, chacune suivie de `#### Solution`, dans les deux fichiers ; numérotation conforme au sujet (la question 1 est la seule numérotée dans la source ; la Q2 du corrigé correspond à l'amorce tronquée de la page 2, présentée comme telle). Le gabarit rédactionnel (dissertation/synthèse) de `docs/CORRIGES.md` ne s'applique pas : il s'agit d'une épreuve à questions numérotées.
- Guide : 3 indications `> [!INDICATION]` graduées avant la solution de Q1, 2 avant celle de Q2, blocs `[!METHODE]` et `[!PIEGE]`, et des `#### Rappel de cours` après chaque question. Aucun `[!JURY]` (aucune citation de rapport de jury, rien d'inventé).
- Brut : aucun bloc d'encadré pédagogique (`[!INDICATION]`, `[!METHODE]`, `[!PIEGE]`, `[!JURY]`).
- LaTeX : aucune formule mathématique utilisée dans les deux corrigés (sujet de sciences humaines) ; donc aucun bloc `$$`, aucun `\begin{align}`, aucun `\newcommand`, aucun tikz, aucune matrice. Aucun caractère de contrôle ; encodage UTF-8 ; pas d'emoji. (Une coquille relevée en relecture — des caractères parasites dans le rappel de cours du guide — a été corrigée avant publication.)
- Guide ≥ 1,2 × le brut en octets (28 109 / 13 282 = 2,12).

## Couverture du sujet

- **Q1 (commentaire de l'extrait d'Alcorta + problématique)** : thèse de l'extrait restituée en deux temps (poids des facteurs motivationnels et des représentations de soi et du contexte sur l'apprentissage ; cadre scolaire non intangible, « micro-cadres » actionnables : évaluation, difficulté des tâches, climat de classe, pédagogie) ; commentaire développé en trois mouvements (des traits aux représentations psychosociales — Bandura 1986, sentiment d'efficacité personnelle et ses sources, Dweck, Weiner, Rotter, Deci et Ryan, Harter ; conatif/cognitif et engagement en amont — Eysenck et Calvo 1992, Seligman 1975 ; leviers collectifs — Black et Wiliam 1998, Vygotski/Bruner, Rosenthal et Jacobson 1968, Deutsch, Bronfenbrenner 1979) ; conclusion sur le rôle du PsyEN ; problématique explicite répondant à la consigne, dans le brut comme dans le guide.
- **Q2 (amorce tronquée)** : la troncature est constatée dans les deux corrigés (extraction coupée en pleine phrase, page 3 quasi vide) ; la méthode déductible (tension égalité formelle des chances / inégalités réelles liées à l'origine sociale ; médiateurs psychosociaux et micro-cadres scolaires) et une problématique déductible sont données ; aucune réponse complète n'est produite, rien n'est inventé.

## Erreurs et limites signalées

- **Troncature majeure de la source (non réparable dans les corrigés)** : l'extraction texte s'interrompt en pleine phrase en page 2 (« …même si elles peuvent plus ou moins ») et la page 3 ne porte que « Tournez la page S.V.P. ». Le libellé complet de la question 2 (numéro, consigne, fin de l'énoncé) et les éventuelles questions suivantes ne sont pas lisibles ; la page de codes de copie et la durée de l'épreuve sont absentes. Conformément à la règle, les corrigés donnent pour cette partie la méthode et la réponse déductible de l'amorce, et signalent la limite ; aucun contenu n'a été inventé pour la partie absente. Si le PDF source est relu avec OCR, compléter la Q2 et les questions suivantes.
- **Classement de l'amorce de la page 2** : le texte de la page 2 n'est pas numéroté dans l'extraction ; il est présenté comme l'amorce de la question suivante (Q2) sans certitude absolue sur ce repérage — aucune hypothèse forte n'est faite sur la consigne manquante.
- **Citations** : seules les formulations du sujet lui-même sont reproduites entre guillemets (« micro-cadres », « élément d'étayage », « face cachée de l'école », amorce de la page 2, question 1) ; le reste est paraphrasé. Aucune citation de rapport de jury n'est attribuée.
- **Références théoriques** : citées avec auteur et date (Bandura 1986 ; Dweck ; Weiner 1985 ; Rotter 1966 ; Deci et Ryan 1985, 2000 ; Harter 1982, 2012 ; Seligman 1975 ; Eysenck et Calvo 1992 ; Vygotski 1934 ; Bruner 1983 ; Rosenthal et Jacobson 1968 ; Black et Wiliam 1998 ; Deutsch 1949 ; Bronfenbrenner 1979 ; Bourdieu et Passeron 1970), sans citation textuelle inventée et sans précision au-delà de ce qui est vérifiable.
- **Figures** : le sujet ne comporte aucune figure.
- **Gabarit retenu** : épreuve à questions (`### Q<n>` + `#### Solution`), et non le gabarit rédactionnel (dissertation/synthèse) de `docs/CORRIGES.md`.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures / limites : 2 (troncature de la source en page 2, traitée par méthode + amorce et signalée ; amorce de la page 2 assimilée à la question 2 avec cette incertitude signalée). Une coquille de caractères parasites dans le guide a été corrigée en relecture.
- Questions non traitées faute de source lisible : la suite de la question 2 et les questions suivantes éventuelles (non dénombrables dans l'extraction) ; la question 1 est couverte intégralement dans le brut et dans le guide.
