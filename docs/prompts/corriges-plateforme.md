# Prompt — session cloud « plateforme : corrigé brut + corrigé guidé »

> Lancement : `claude --cloud "Exécute docs/prompts/corriges-plateforme.md (branche corriges-deux-types)."`

Tu travailles sur le dépôt `knoel99/prepa` (site de sujets et corrigés de concours). Ta mission : adapter la plateforme
(API Django, ingestion, R2, front Next.js) pour qu'elle accueille **deux corrigés par épreuve**,
un **brut** et un **guidé**, selon la section « Plateforme » de `docs/CORRIGES.md`. D'autres
sessions produisent les fichiers en parallèle : tu ne touches pas à `data/`. Tu travailles sans
surveillance : ne pose pas de question, tranche et documente tes choix dans la PR.

## Mise en place

```bash
git fetch origin && git checkout corriges-deux-types
```

Lis `CLAUDE.md`, `apps/web/AGENTS.md`, `docs/CORRIGES.md`, `docs/PIPELINE.md` et
`docs/LOCAL-DOCS-R2.md`, puis le code concerné : `apps/api/catalog/` (models, serializers, views,
`management/commands/ingest_catalog.py`, `sync_docs_to_r2.py`, `seed_demo.py`, fixtures de démo,
tests), `src/bellecopie/config.py`, `src/bellecopie/generation/meta.py`,
`apps/web/src/components/EpreuveTabs.tsx`, `DocumentPanneau.tsx`, `CopieViewer.tsx`,
`apps/web/src/lib/onglets.ts`, `apps/web/src/lib/types.ts` et la page `/epreuves/[slug]`.

## À faire

**API et données**
1. `GeneratedCopy.nature` ∈ {`copie`, `corrige_brut`, `corrige_guide`} (choices, défaut `copie`),
   unicité `(epreuve, provider, nature)`. Migration avec reprise des lignes existantes : tout passe
   en `copie` et `avec_rapport_jury` est conservé comme indicateur de provenance.
2. Exposer `nature` dans les sérialiseurs. Adapter les annotations de liste (`views._annoter` :
   présence d'un corrigé brut et d'un corrigé guidé) **sans introduire de N+1**.
3. `config.CORRIGES_DIR` (`data/generated/corriges/`) dans `src/bellecopie/config.py`.
4. `ingest_catalog` lit en plus `corrige_*.meta.json` de `CORRIGES_DIR` (option `--corriges-dir`)
   et upsert deux lignes (`corrige_brut`, `corrige_guide`), avec `analyse` = `revue_<slug>.md`.
   Le slug est recalculé par `bellecopie.corpus.index.slug` depuis `epreuve`. L'opération est
   idempotente et gère `--dry-run`.
5. `sync_docs_to_r2 --canonique` : clés `corriges/<slug>/brut.md` et `corriges/<slug>/guide.md`.
6. `seed_demo` : ajouter à la démo versionnée un corrigé brut et un corrigé guidé courts pour une
   épreuve (avec indications, solution, `[!METHODE]`, `[!PIEGE]`), pour que l'e2e local montre la
   fonctionnalité.

**Front** (respecter `apps/web/AGENTS.md`)
7. L'onglet **Corrigé** propose une bascule segmentée **Brut | Guidé**
   (`?doc=corrige&mode=brut|guide`, `brut` par défaut ; un mode absent bascule sur l'autre). Repli :
   une ancienne copie `avec_rapport_jury` sans corrigé brut joue le rôle de brut. L'onglet
   **Copie IA** reste la copie d'origine (`nature=copie`).
8. Rendu des alertes `> [!INDICATION]`, `> [!METHODE]`, `> [!PIEGE]` et `> [!JURY]` dans la vue
   Lecture : plugin remark/rehype ou transformation dans `DocumentPanneau`, sans casser KaTeX.
   - En mode guidé : chaque indication est **repliée** (`<details>`, « Indication 1 »,
     « Indication 2 »… numérotées par question) ; chaque section `#### Solution` est repliée
     jusqu'au titre suivant (« Voir la solution ») ; un bouton « Tout déplier / Tout replier ».
   - `[!METHODE]`, `[!PIEGE]` et `[!JURY]` sont des encadrés toujours visibles, chacun avec son
     style, dans le thème clair comme dans le sombre.
   - La vue Source reste le Markdown brut, et `CopierBouton` copie le Markdown du mode affiché.
   - Mobile d'abord, accessible (rôles ARIA, clavier), et rendu côté serveur maintenu (SSR +
     `revalidate`).
9. Mettre à jour `lib/onglets` (disponibilité des onglets) et les types.

**Tests et docs**
10. Tests Django : migration, ingestion d'un corrigé en fixture (deux lignes, idempotence), API
    (`nature` exposé, annotations). Tests front s'il en existe pour les onglets. Puis `make ci`
    au vert (ruff, pytest, tests Django, build web).
11. Docs : `CLAUDE.md` (section « Site de consultation » et paragraphe « Deux termes » : le corrigé
    brut et le corrigé guidé y deviennent des natures publiées, à distinguer du qualificatif
    historique tiré du rapport de jury), `docs/PIPELINE.md` (ingestion des corrigés) et
    `docs/LOCAL-DOCS-R2.md` (nouvelles clés).

## Livraison

Commits en français, petits et thématiques. Pousse `corriges-deux-types`, puis ouvre **une PR
vers `master`** avec `gh pr create` : résumé, captures d'écran si tu peux en faire, choix
techniques, et comment tester en local (`make dev`). Termine le corps de la PR par
`🤖 Generated with [Claude Code](https://claude.com/claude-code)`. **Ne fusionne pas.**
