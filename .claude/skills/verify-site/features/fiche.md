# Fiche d'épreuve (`/epreuves/[slug]`)

## Sub-features
- Onglets `role="tab"` : Sujet, Rapport et Corrigé IA. Le menu Outils contient le prompt, les discussions et le signalement.
- Corrigé IA : bascule `role="group"` « Type de corrigé » Brut | Guidé (`?doc=corrige&mode=brut|guide`).
- Mode guidé : indications et solutions repliées en `<details>`, bouton « Tout déplier ».

## How to get to it (user POV)
Depuis le catalogue, cliquer une épreuve ; ici `/epreuves/demo_mp_maths-a_2024`.

## Driving it with Playwright
`parcours.mjs fiche` : liste les onglets, clique « Corrigé IA » puis « Guidé », attend le rendu KaTeX (la copie est rendue côté client) et compte les `<details>`. Il ouvre aussi « Préparer un prompt » depuis Outils si l'épreuve a un sujet.

## Gotchas
- La démo n'a ni sujet ni rapport (`has_sujet=false`) : Sujet, Rapport et Prompt sont absents, ce qui est normal. Le parcours lit `has_sujet` dans l'API pour savoir quoi attendre.
- Le HTML serveur ne contient pas la copie rendue. Il faut attendre `.katex` avant de compter quoi que ce soit dans le corrigé.
