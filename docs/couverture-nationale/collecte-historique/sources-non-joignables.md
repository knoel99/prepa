# Sources non joignables depuis les sessions cloud (collecte historique)

Mis à jour à chaque consolidation. Ces sources n'ont **pas** été consultées : leurs documents ne
sont ni `trouve` ni `absent`, ils restent à chercher à la main, dans un navigateur supervisé
(`docs/prompts/recuperation-manuelle.md`). Aucune protection n'a été contournée.

Les lignes déjà repérées mais non téléchargées (`bloque`, `incomplet`, `douteux`) sont dans
`a-recuperer-manuellement.tsv`, triées par page officielle.

| Source | Réponse depuis le cloud | Ce qu'elle contient pour 2000–2014 et avant | Lots |
|---|---|---|---|
| `web.archive.org` (archive web) | connexion coupée ; l'API de disponibilité `archive.org/wayback/available` répond et donne des captures | pages officielles disparues : BCE, ECRICOME, SESAME, ACCÈS, Passerelle, TAGE, IEP Grenoble, Centrale-Supélec, PT, CCP, e3a, Mines-Ponts (2000–2013) | D, E, F, H |
| `www.education.gouv.fr` | 403 (défi anti-robot) | sujets du bac et du brevet, concours enseignants (anciennes pages) | A, F |
| `eduscol.education.gouv.fr` | 403 (défi anti-robot) | Concours général, toutes disciplines et rapports 2000–2014 | C |
| `gallica.bnf.fr` | 403 | périodiques et bulletins anciens (vague H4), statuts universitaires et synodaux (H5) | H4, H5 |
| `ena.fr` | injoignable | annales ENA (avant INSP) | F |
| `interieur.gouv.fr` | injoignable | concours de la police et de l'administration territoriale | F |
| `agregation-chimie.fr`, `capes-math.org` | injoignables | sujets et rapports anciens d'agrégation de chimie, du CAPES de mathématiques | F |
| `sti.eduscol.education.fr` | `Crawl-delay` de 10 s (respecté) : 330 liens relevés, non ouverts dans le temps de la session | sujets STI et ZIP d'annales 2000–2014 | A |
| `www.ccinp.fr` | 502 (le site actuel `concours-commun-inp.fr` a servi) | anciennes annales CCP | D |

## Reproductions APMEP

Le lot A a classé `douteux` 1 578 sujets APMEP 2000–2014 (brevet, bac, maths) : ce sont des
ressaisies, pas la reproduction intégrale du sujet officiel. Ils sont dans la liste manuelle
pour que l'on cherche l'original officiel ; à défaut, ils restent des sources de travail, pas
des sujets publiables comme officiels.

## Conséquence pour le plan

La vague H4 (origines–1949) reposait sur Gallica, qui refuse les sessions cloud : elle passe en
récupération manuelle ou attend une autre voie d'accès autorisée. Les vagues H2 et H3 dépendent
moins de ces hôtes (APMEP, écoles, associations) et restent faisables en session.
