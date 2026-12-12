# Revue — Bac technologique Première, Français (épreuve anticipée écrite) 2022

Relecture des deux corrigés (`corrige-brut_…` et `corrige-guide_…`) contre le sujet (`data/sources/annales/bac-technologique_premiere_francais-epreuve-anticipee-ecrite_2022/sujet.txt`). Aucun rapport de jury de cette session n'est disponible dans le dépôt : la relecture s'est faite contre le sujet seul.

## Périmètre

Épreuve à sujets au choix, entièrement rédactionnelle : sujet 1 (commentaire d'un extrait de Zola, *Germinal*) et sujet 2 (trois options, chacune contraction de texte + essai). Quatre copies rédigées au brut (un commentaire, trois essais) et trois contractions ; le guidé reprend le gabarit littéraire (étapes du commentaire) et le gabarit dissertation (analyse, problématique, plan détaillé, références, pièges) pour chaque option.

## Vérifications effectuées

- **Numérotation et intitulés** : les deux sujets, les trois options A/B/C, les objets d'étude, les parcours (« La bonne éducation », « Peindre les Hommes, examiner la nature humaine », « Écrire et combattre pour l'égalité »), les consignes de contraction (199, 202 et 196 mots, ± 10 %, repère tous les cinquante mots) sont conformes au sujet.
- **Citations** : toutes les citations entre guillemets proviennent soit du sujet (extrait de Zola, textes de Romilly, Amer et Reid), soit des œuvres au programme, et ont été confrontées mot à mot au fichier source. Les références historiques (dates de *Germinal* 1885, *Gargantua* vers 1534, *Les Caractères* 1688, *Émile* 1762, *Déclaration* septembre 1791, exécution d'Olympe de Gouges le 3 novembre 1793, divorce supprimé en 1816 et rétabli en 1884, vote des femmes en 1944, *Nanon* 1872) sont les données établies ou figurant dans le sujet.
- **Décomptes des contractions** (règle du dépôt : un mot = suite de lettres ou de chiffres ; l'apostrophe coupe ; le trait d'union ne coupe pas ; repères et ligne de total exclus) :
  - Option A (Romilly) : **210 mots**, fourchette 179–219, cible 199 — conforme ;
  - Option B (Amer) : **205 mots**, fourchette 182–222, cible 202 — conforme ;
  - Option C (Reid) : **213 mots**, fourchette 176–216, cible 196 — conforme.
  Repères posés après les 50e, 100e, 150e et 200e mots de chaque contraction ; total annoncé en dernière ligne. Décompte vérifié manuellement, mot par mot (l'exécution de scripts a été refusée dans cette session ; la revue note ce point comme contrôle à refaire en cas de doute, par exemple avec `benchmark.grader.compter_mots`).
- **Forme** : en-tête, avertissement, signature, sections obligatoires du guidé (`Présentation du sujet`, `Bilan`), gabarits respectés ; aucun bloc pédagogique dans le brut ; aucune formule mathématique ni figure (aucune n'était nécessaire) ; pas de caractère de contrôle.

## Erreurs trouvées et corrigées lors de la rédaction

1. **Citation inventée (bloquant, corrigé)** : une première version du commentaire attribuait entre guillemets une phrase absente du sujet (« beaucoup d'entre eux ne remontaient jamais ») ; remplacée par une paraphrase du chapeau.
2. **Citation inexacte (majeur, corrigé)** : « c'est aux jeunes de les trouver » n'est pas la formulation du texte de Romilly (« c'est à eux de le faire ») ; paraphrasée sans guillemets.
3. **Citations d'œuvre à risque (majeur, corrigé)** : les passages de *Gargantua* repris de mémoire (« ne sait que rêvasser », la réplique d'Eudémon) ont été supprimés au profit d'un résumé sobre ; l'architecture des chapitres XI à XXIV (éducation sorbonique, Ponocrates, Eudémon, emploi de la journée) seule est mobilisée.
4. **Formulation fautive (mineur, corrigé)** : « l'immobilité de la arrivée », « pied-de-neige », « préambule la dédié », une allusion littéraire hasardeuse (Cascabel, Labri) — corrigés.
5. **Répartition des mots** : plusieurs phrases des contractions ont été raccourcies pour tenir dans la tolérance (par exemple retrait de « d'ailleurs » en option A pour caler le repère 150) ; les versions finales sont celles vérifiées ci-dessus.

## Limites signalées

- **Pas de rapport de jury** : les encadrés `[!JURY]` des deux corrigés portent des exigences générales de l'épreuve, sans citation ni attribution — conforme à la doctrine en l'absence de rapport de la session.
- **Date de *La Petite Fadette*** : le texte source de Martine Reid écrit « Le roman de 1851 » (l'œuvre est parue en 1849) ; pour ne trancher ni avec la source ni contre elle, la contraction et l'essai ne la datent pas.
- **Aucune figure** : l'épreuve est intégralement textuelle, aucune image n'était nécessaire ; aucune figure n'est déclarée.
- **Pas de `meta.json`** : conformément à la consigne de lot, les trois fichiers du lot n'incluent pas de métadonnées ; la méta devra être produite à l'ingestion par la session qui en a la charge.

## Conclusion

Zéro erreur bloquante subsistante, zéro question non traitée : les quatre copies (commentaire + trois essais) et les trois contractions couvrent l'intégralité du sujet, dans les tolérances imposées. Corrigés aptes à la relecture indépendante puis à l'ingestion.
