# Fiche d'épreuve (`/epreuves/[slug]`)

La fiche se lit comme une annonce.

## Sub-features
- Fil d'Ariane Annales › Famille › Concours › Filière, chaque niveau lié à `/epreuves` filtré, et JSON-LD `BreadcrumbList` complet (ces niveaux puis la fiche) sur les pages indexables.
- Titre (matière), ligne de critères (concours, filière, session, documents disponibles en pastilles).
- Encadré d'actions toujours visible (`role="group"` « Actions sur l'épreuve ») : PDF du sujet, du rapport ou du corrigé publié affiché s'il existe, Partager, liens GitHub. Plus de menu Outils. Le PDF d'une ancienne copie (sans corrigé publié) n'est que dans le menu Formats.
- Menu « Formats » du document affiché (`MenuOutils`, `DocumentPanneau.tsx`) : bascule Lecture | Markdown (`?vue=source`), PDF, Source LaTeX s'il y en a une, bouton copier.
- Au-dessus d'un corrigé publié : « Révisé par <modèle> le <date> · Historique sur GitHub » quand l'API donne l'historique. Plus de badge « Rédigé par IA, non vérifié ».
- Sommaire des titres du corrigé : colonne de marge à partir de 1280 px, tiroir ouvert par le bouton « Sommaire » en dessous (`SommaireCopie.tsx`).
- Navigation entre documents : `<nav>` « Documents de l'épreuve » de vrais liens (Sujet, Rapport, Corrigé IA, Prompt si l'épreuve a un sujet) avec `aria-current="page"` ; plus de rôles ARIA `tab`. Adresses inchangées (`?doc=`, `?mode=`).
- Corrigé IA : bascule `role="group"` « Type de corrigé » Brut | Guidé (`?doc=corrige&mode=brut|guide`). Mode guidé : indications et solutions repliées en `<details>`, bouton « Tout déplier ».
- « Épreuves similaires » en carrousel de cartes en bas de fiche : même banque et même filière, la même matière d'abord (autres sessions), calculées sur l'instantané.
- Liens GitHub (`apps/web/src/lib/github.ts`, rendus côté serveur, sans JavaScript) :
  - fiche qui a un corrigé ou une copie : « Signaler une erreur » (`issues/new?template=erreur.yml`), `document` = mode du corrigé publié affiché, sinon « Autre » ;
  - corrigé publié affiché, si l'API donne `historique_corrige.dossier` : « Proposer une correction » (`edit/master/<dossier>/<brut|guide>.md`) et « Historique sur GitHub » sous le badge ;
  - épreuve sans corrigé publié : « Proposer un corrigé » (`template=corrige.yml`) ;
  - toujours : « Contributions sur GitHub » (`issues?q=<slug>`).
- Le navigateur ne lit que `/api/catalog/documents/…` (GET, HEAD) : toute autre voie `/api` répond 404, toute autre méthode 405.

## How to get to it (user POV)
Depuis le catalogue, cliquer une carte ; ici `/epreuves/demo_mp_maths-a_2024`.

## Driving it with Playwright
`parcours.mjs fiche` vérifie la navigation des documents (liens, `aria-current`, aucun `role=tab`), le fil d'Ariane exact de la démo (Annales corrigées › Ingénieurs › Démo › MP), les critères, les cartes similaires (même banque et filière, sans la fiche), l'encadré d'actions (Partager, `href` exacts des liens GitHub en brut puis en guidé), KaTeX, les `<details>` du guidé et le tableau des modèles en tête du corrigé (vrai `<table>`, en-tête « Rôle », lien « voir le diff » ; Markdown GFM, `remark-gfm`). Sans JavaScript : lien de signalement dans le HTML, texte du corrigé et `<details>` dans le HTML serveur, sans KaTeX (formules en LaTeX), aucun script initial avec KaTeX, une fiche sans corrigé (prise dans l'instantané) avec « Proposer un corrigé » et son JSON-LD `BreadcrumbList` à cinq niveaux, la fiche à copie seule posée dans l'instance, le 405 d'un POST sur les documents et le 404 de `/api/catalog/epreuves/`, `instantane/` et du détail. Enfin, il pose `data/corriges/demo_mp_maths-a_2024/meta.json` le temps du parcours et vérifie le lien d'édition directe et « Historique sur GitHub ».

## Gotchas
- La démo n'a ni sujet ni rapport : Sujet, Rapport et Prompt sont absents, ce qui est normal. Son onglet par défaut est le corrigé, indexable (voir `referencement.md`).
- Le HTML serveur contient le texte de la copie, formules en LaTeX ; KaTeX est ajouté par le navigateur : attendre `.katex` avant de compter les formules.
- La fiche est mise en cache 60 s par Next (`revalidate`) : le lien d'édition n'apparaît qu'après expiration. Le parcours relit la fiche toutes les 5 s, jusqu'à 80 s.
- Le store local de l'instance est `<dépôt>/data` : le parcours ne pose `meta.json` que s'il n'existe pas déjà, et ne retire que ce qu'il a posé.
- La fiche à copie seule vit dans la base SQLite de l'instance, effacée par `nettoyer.sh` ; son fichier de variante n'est posé que s'il n'existe pas, et retiré à la fin.
