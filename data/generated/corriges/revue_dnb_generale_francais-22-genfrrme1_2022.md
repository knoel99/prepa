# Revue — DNB Générale — Français — 22-GENFRRME1 2022

Relecture des corrigés brut et guidé produits pour l'épreuve de Rédaction du DNB série générale, session 2022 (code 22-GENFRRME1). Sujet source : `data/sources/annales/dnb_generale_francais-22-genfrrme1_2022/sujet.txt`, lu en entier (2 pages : présentation de l'épreuve, puis les deux sujets au choix). Doctrine : `docs/CORRIGES.md` (gabarit rédactionnel, section « Épreuves rédactionnelles » et « Dissertations à sujets au choix »).

## Classement des options de l'épreuve

L'énoncé propose deux sujets au choix : un **sujet d'imagination** (récit du Moucheron) et un **sujet de réflexion** (mini-dissertation). Conformément à la doctrine, les deux sujets sont corrigés séparément, une copie modèle par option, séparés par `## Sujet 1 — …` et `## Sujet 2 — …` dans le brut, avec le même découpage dans le guidé. La matière « Français » appartient au genre « aucun » de la table de détection (`bellecopie.redaction.genre_epreuve`, gabarit à questions) ; la consigne de lot la classe toutefois explicitement comme épreuve rédactionnelle (gabarit dissertation, sans `### Q`), et c'est ce gabarit qui a été appliqué. Pas de meta.json dans ce lot : la détection par matière peut donc diverger au contrôle, à harmoniser à l'ingestion si besoin.

## Erreurs trouvées et corrigées

| Emplacement | Nature | Gravité | Correction apportée |
|---|---|---|---|
| Brut, sujet 1 | coquilles de rédaction (« geste distraire », « avec la adresse », « s'est roule », « qui mi-sous ta carapace ») | mineure | reformulées (« geste distrait », « avec l'adresse », « s'est roulé », « qui te blottis sous ta carapace et prêches la prudence ») |
| Brut, sujet 2, introduction | mot inventé (« nous décondissent ») | mineure | remplacé par « nous dérangent » |
| Brut, sujet 2, conclusion | accord (« qui grave en nous ») | mineure | accord corrigé |
| Guidé, sujet 2, plan | participe mal accordé (« le corbeau flatte et dépouillé ») | mineure | reformulé (« se laisse flatter et se fait dépouiller ») |
| Guidé | caractère de contrôle (trait d'union conditionnel U+00AD dans « argumentatifs ») | bloquante pour l'export | supprimé ; contrôle `grep` des caractères de contrôle passé sur les trois fichiers |

Aucune erreur de fond trouvée après relecture : contresens sur la fable source, références fausses ou inventées, hors-sujet — aucun.

## Vérifications faites

- **Numérotation et repères officiels** : les deux sujets portent les intitulés exacts de l'énoncé (« Sujet d'imagination », « Sujet de réflexion ») ; la session 2022 du DNB n'a qu'une partie Rédaction dans ce fichier (la partie Grammaire et compétences linguistiques n'est pas dans la source).
- **Citations** : seuls les fragments donnés par l'énoncé (« sonne la victoire », « va partout l'annoncer ») sont repris entre guillemets, mot pour mot. La morale de « Le Corbeau et le Renard » est paraphrasée, non citée. Aucune autre citation de La Fontaine ni d'aucune œuvre.
- **Références** : La Fontaine, « Le Lion et le Moucheron », *Fables*, livre III (recueil de 1668) ; « Le Corbeau et le Renard », livre I (1668) ; Sophocle, *Antigone* (vers 440 av. J.-C.) ; Anouilh, *Antigone* (1944) ; Hugo, *Les Misérables* (1862) ; Picasso, *Guernica* (1937) ; Géricault, *Le Radeau de la Méduse* (1819). Auteur, titre et date vérifiés de mémoire d'usages courants ; aucune référence douteuse n'a été citée.
- **Forme** : en-têtes, avertissement et signature conformes à la consigne de lot ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; brut sans titres internes ni numérotation apparente dans chaque copie, séparateurs `* * *` ; guidé ≥ 1,2 fois la taille du brut ; zéro formule mathématique, donc aucune contrainte KaTeX active ; pas de figure (aucune image dans la source) ; UTF-8 sans caractère de contrôle.
- **Consignes de l'épreuve** : le sujet d'imagination répond aux obligations de la consigne (caractère, sentiments, réflexions du Moucheron, réactions des autres animaux, première personne autorisée) ; le sujet de réflexion suit la consigne (développement organisé, exemples d'œuvres littéraires et artistiques).

## Limites et points à connaître avant publication

- **Aucun rapport de jury DNB 2022 disponible** : les blocs `[!JURY]` sont évités en attributions et formulations générales (sans guillemets ni renvoi de session). Un unique bloc `[!JURY]` du guidé énonce une exigence générale de correction de la rédaction, sans citer de rapport.
- **La fable ne donne pas le fin du Moucheron** rapporté par l'énoncé : le dénouement ironique (l'araignée) s'appuie sur la fable de La Fontaine, dont le lecteur de l'année le connaît ; la copie le traite comme un choix d'écriture signalé, pas comme une exigence de la consigne.
- **Pas de compte de mots exigé** par l'énoncé (ce n'est ni une synthèse ni une contraction) : pas de ligne `*(N mots)*` au brut.
- **Le sujet d'imagination n'a pas de « Problématique » naturelle** : pour garder les sections du gabarit, la section éponyme du guidé porte le parti pris narratif ; ce glissement est assumé et signalé ici.
- La source ne contient ni figure ni consigne de longueur ; aucune donnée inventée pour compenser.
