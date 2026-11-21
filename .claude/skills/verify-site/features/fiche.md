# Fiche d'épreuve (`/epreuves/[slug]`)

## Sub-features
- Les onglets Sujet, Rapport et Corrigé IA ont le rôle `tab`. Le menu Outils regroupe le prompt, les discussions, le signalement, le partage et les liens vers les épreuves voisines.
- Corrigé IA : bascule `role="group"` « Type de corrigé » Brut | Guidé (`?doc=corrige&mode=brut|guide`).
- Mode guidé : indications et solutions repliées en `<details>`, bouton « Tout déplier ».

## How to get to it (user POV)
Depuis le catalogue, cliquer une épreuve ; ici `/epreuves/demo_mp_maths-a_2024`.

## Driving it with Playwright
`parcours.mjs fiche` ouvre Outils et vérifie les entrées Discussions, Partager et, si l’épreuve a un sujet, Préparer un prompt. Il clique sur « Corrigé IA » puis « Guidé », attend le rendu KaTeX et compte les `<details>`.

## Gotchas
- La démo n'a ni sujet ni rapport (`has_sujet=false`) : Sujet, Rapport et Prompt sont absents, ce qui est normal. Le parcours lit `has_sujet` dans l'API pour savoir quoi attendre.
- Le HTML serveur ne contient pas la copie rendue. Il faut attendre `.katex` avant de compter quoi que ce soit dans le corrigé.
