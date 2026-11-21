# Fiche d'épreuve (`/epreuves/[slug]`)

## Sub-features
- Les onglets Sujet, Rapport et Corrigé IA ont le rôle `tab`. Le menu Outils regroupe le prompt, les liens de contribution GitHub, le partage et les liens vers les épreuves voisines. Plus de discussions, de compte ni de compteur de vues.
- Corrigé IA : bascule `role="group"` « Type de corrigé » Brut | Guidé (`?doc=corrige&mode=brut|guide`).
- Mode guidé : indications et solutions repliées en `<details>`, bouton « Tout déplier ».
- Liens GitHub (`apps/web/src/lib/github.ts`, rendus côté serveur, sans JavaScript) :
  - fiche qui a un corrigé ou une copie, depuis chaque onglet : « Signaler une erreur » (`issues/new?template=erreur.yml`), `document` = mode du corrigé publié affiché, sinon « Autre » (ancienne copie, sujet, rapport) ;
  - corrigé publié affiché, si l'API donne `historique_corrige.dossier` : « Proposer une correction » (`edit/master/<dossier>/<brut|guide>.md`) et, sous le badge, « Historique sur GitHub » (`commits/master/<dossier>`) avec la date de révision ;
  - épreuve sans corrigé publié (même avec une ancienne copie) : « Proposer un corrigé » (`template=corrige.yml`) ;
  - toujours : « Contributions sur GitHub » (`issues?q=<slug>`).
- Le navigateur ne fait que lire `/api/catalog` : le proxy répond 405 à toute autre méthode que GET et HEAD (par exemple le POST de la voie de vue de Django).

## How to get to it (user POV)
Depuis le catalogue, cliquer une épreuve ; ici `/epreuves/demo_mp_maths-a_2024`.

## Driving it with Playwright
`parcours.mjs fiche` ouvre Outils et vérifie Partager, Préparer un prompt si l'épreuve a un sujet, l'absence de Discussions, et les `href` exacts des liens GitHub (Corrigé brut par défaut, puis Corrigé guidé après la bascule). Il attend le rendu KaTeX, compte les `<details>` et vérifie qu'aucun `[data-bloc]` ni lien « Commenter » ne subsiste. Sans JavaScript, il vérifie que le lien de signalement est dans le HTML et que celui-ci n'embarque pas le rendu KaTeX ; il lit chaque `<script src>` du HTML de la fiche (`?doc=sujet`) et vérifie qu'aucun ne contient KaTeX (« KaTeX parse error ») : KaTeX, unified et `htmlCopie` ne partent qu'avec l'import différé de `CopieViewer`. Il ouvre une fiche sans corrigé ni copie (lue dans l'API) pour « Proposer un corrigé », sans lien de signalement. Il pose dans l'instance une fiche à copie seule (`x-ens_pc_verification-copie_2025`, ancienne copie d'un corrigé), sous la forme de la prod : une ligne en base et sa variante enregistrée (`cles_copies`, fichier `data/copies/x-ens/pc/verification-copie/2025/opus.md`). Il y vérifie l'onglet Corrigé IA, la variante affichée, le badge, « Signaler une erreur » (document « Autre ») et « Proposer un corrigé ». Il vérifie qu'un POST sur `/api/catalog/epreuves/<slug>/vue/` reçoit 405 du proxy. Enfin, il pose le temps du parcours `data/corriges/demo_mp_maths-a_2024/meta.json` (révision publiée fictive, dossier `2024/demo/demo_mp_maths-a_2024`, date 2026-11-21) et vérifie le lien d'édition directe et « Historique sur GitHub » ; le fichier est retiré à la fin.

## Gotchas
- La démo n'a ni sujet ni rapport (`has_sujet=false`) : Sujet, Rapport et Prompt sont absents, ce qui est normal. Le parcours lit `has_sujet` dans l'API pour savoir quoi attendre.
- Le HTML serveur ne contient pas la copie rendue. Il faut attendre `.katex` avant de compter quoi que ce soit dans le corrigé.
- La fiche est mise en cache 60 s par Next (`revalidate`) : le lien d'édition n'apparaît qu'après expiration. Le parcours relit la fiche toutes les 5 s, jusqu'à 80 s.
- Le store local de l'instance est `<dépôt>/data` : le parcours ne pose `meta.json` que s'il n'existe pas déjà, et ne retire que ce qu'il a posé.
- La fiche à copie seule vit dans la base SQLite de l'instance, effacée par `nettoyer.sh` ; son fichier de variante n'est posé que s'il n'existe pas, et retiré à la fin. Une copie en base sans variante enregistrée n'a plus d'onglet (aucune fiche de la prod n'a cette forme).
