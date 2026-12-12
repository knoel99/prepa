# Revue — DNB Générale — Français — 21-GENFRRME1 2021

Relecture des corrigés brut et guidé produits pour l'épreuve de Rédaction du DNB série générale, session 2021 (code 21-GENFRRME1). Sujet source : `data/sources/annales/dnb_generale_francais-21-genfrrme1_2021/sujet.txt`, lu en entier (2 pages : présentation de l'épreuve, puis les deux sujets au choix). Doctrine : `docs/CORRIGES.md` (gabarit rédactionnel, sections « Épreuves rédactionnelles » et « Dissertations à sujets au choix »), forme calée sur le corrigé jumeau de la session 2022 (`dnb_generale_francais-22-genfrrme1_2022`).

## Classement des options de l'épreuve

L'énoncé propose deux sujets au choix : un **sujet d'imagination** (description de la promenade du Baron de Sigognac) et un **sujet de réflexion** (développement argumenté sur le surnaturel et l'étrange). Conformément à la doctrine, les deux sujets sont corrigés séparément, une copie modèle par option, séparés par `## Sujet 1 — …` et `## Sujet 2 — …` dans le brut, avec le même découpage dans le guidé, où les sections du gabarit dissertation sont décalées d'un niveau. Le sujet d'imagination est ici une **description** (et non un récit) : le gabarit s'applique mutatis mutandis, la « Problématique » du guidé portant le parti pris descriptif (le jardin comme miroir du baron), glissement assumé comme pour le lot 2022. Pas de meta.json dans ce lot (consigne de production) : la détection du gabarit à l'ingestion se fera sans lui.

## Erreurs trouvées et corrigées

| Emplacement | Nature | Gravité | Correction apportée |
|---|---|---|---|
| Brut, sujet 1, partie II | conjugaison (« grimait le long des troncs ») | mineure | corrigé en « grimpait » |
| Brut, sujet 1, partie III | tour maladroit (« des quartiers de la lande ») | mineure | reformulé en « du fond de la lande » |
| Guidé, sujet 2, partie III | accord fautif (« le critère du valeur ») | mineure | corrigé en « le critère de valeur » |

Aucune erreur de fond trouvée après relecture : contresens sur le sujet, références fausses ou inventées, hors-sujet — aucun.

## Vérifications faites

- **Numérotation et repères officiels** : les deux sujets portent les intitulés exacts de l'énoncé (« Sujet d'imagination », « Sujet de réflexion »), dans l'ordre officiel ; code 21-GENFRRME1, durée 1 h 30, 40 points, dictionnaire autorisé, calculatrice interdite, copie distincte : autant de consignes rappelées à l'identique dans les présentations.
- **Citations** : l'énoncé ne cite aucun extrait de Gautier ; la copie n'en cite donc aucun. Aucune citation entre guillemets d'aucune œuvre dans les trois fichiers (les titres sont en italique, les formulations de Gautier sont évitées, seuls des détails cohérents avec le roman sont décrits). Aucune fausse citation possible.
- **Références** : Théophile Gautier, *Le Capitaine Fracasse* (1863) ; J. K. Rowling, *Harry Potter* (1997) ; Hayao Miyazaki, *Le Voyage de Chihiro* (2001) ; Mary Shelley, *Frankenstein* (1818) ; Guy de Maupassant, *Le Horla* (1887) ; Jérôme Bosch, *Le Jardin des délices* (vers 1500) ; Henry Fuseli, *Le Cauchemar* (1781) ; Edgar Allan Poe, *Histoires extraordinaires*, traduction de Charles Baudelaire (1856). Auteur, titre et date vérifiés ; aucune référence douteuse n'a été citée (des œuvres dont la date n'était pas certaine ont été écartées).
- **Forme** : en-têtes, avertissement et signature conformes à la consigne de lot ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guidé ; brut sans titres internes dans chaque copie, séparateurs `* * *`, ligne `**Problématique**` pour le sujet de réflexion ; guidé avec `> [!INDICATION]` avant chaque `#### Solution` / `##### Solution`, rappels de cours en tête de chaque sujet, `#### Partie` décalées d'un niveau ; guidé plus de 1,2 fois la taille du brut ; zéro formule mathématique, donc aucune contrainte KaTeX active ; pas de figure (aucune image dans la source) ; UTF-8 sans caractère de contrôle (grep passé sur les trois fichiers).
- **Consignes de l'épreuve** : le sujet d'imagination répond aux obligations (une promenade, la tombée de la nuit, le sinistre jardin, l'atmosphère conservée, les éléments du paysage précisés) ; le sujet de réflexion suit la consigne (développement argumenté, œuvres étudiées, lectures personnelles, œuvres cinématographiques et artistiques — la peinture et le cinéma sont représentés) et répond à la question posée à la première personne.

## Limites et points à connaître avant publication

- **Le texte source de Gautier n'est pas dans le sujet fourni** : `sujet.txt` ne contient que la partie Rédaction ; l'extrait du *Capitaine Fracasse* étudié en première partie d'épreuve n'y figure pas. La copie du sujet 1 s'appuie donc sur le roman lui-même (château délabré des Sigognac au milieu d'une lande pauvre, gentilhomme ruiné, vieux serviteur, fenêtre éclairée), cohérent avec l'atmosphère demandée, sans pouvoir reprendre les termes mêmes de l'extrait. À la publication, confronter la description aux éléments de l'extrait officiel si la première partie de l'épreuve est disponible.
- **Aucun rapport de jury DNB 2021 disponible dans la source** : les blocs `[!JURY]` sont évités ou formulés en exigences générales de correction (sans guillemets ni renvoi de session). Aucune phrase de rapport inventée.
- **Pas de compte de mots exigé** par l'énoncé (ni synthèse ni contraction) : pas de ligne `*(N mots)*` au brut.
- **Le sujet 1 n'a pas de « Problématique » naturelle** (c'est une description) : la section éponyme du guidé porte le parti pris descriptif ; pas de ligne `**Problématique**` pour ce sujet au brut, comme pour le lot 2022.
- La source ne contient ni figure ni consigne de longueur ; aucune donnée inventée pour compenser.
