# Revue — BCE ECS · Mathématiques 2 S (ESCP-HEC) 2022

**Périmètre.** Lecture de `docs/CORRIGES.md` (doctrine) et des exemples de forme `_ref/exemple_brut.md` et `_ref/exemple_guide.md`. Lecture en entier de `data/sources/annales/bce_ecs_mathematiques-2-s-escp-hec_2022/sujet.txt` : 142 octets, uniquement l'en-tête d'impression — « Code sujet : 283 », pagination 1/6 à 6/6, « IMPRIMERIE NATIONALE – 22 1125 – D'après documents fournis ». Le PDF `sujet.pdf` (2 947 103 octets) est un fichier binaire non lisible avec les outils de lecture de fichiers de la session (lecture refusée) ; sa transcription texte ne garde que en-têtes et pieds de page, le corps des six pages étant en image.

**Limite de source (bloquante).** Aucune question de l'énoncé n'est lisible : ni titres de parties, ni questions numérotées, ni données numériques, ni figures textuelles. Le registre du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2022.py`) confirme l'épreuve (BCE, ECS, « Mathématiques 2 S (ESCP-HEC) », 2022) et l'URL officielle du sujet : `https://www.concours-bce.com/sites/default/files/2022-05/283.pdf`.

**Décision retenue (règle « n'invente rien »).** Aucun énoncé de question, aucune donnée et aucune solution n'a été reconstruit de mémoire. Les deux corrigés publiés se limitent donc à la présentation du sujet, à l'état de la source et au bilan ; la règle « une section `### Q<n>` puis `#### Solution` par question » ne pourra s'appliquer qu'une fois l'énoncé transcrit. Le code sujet 283 ayant déjà servi d'autres années (2019 : problème sur la fonction logistique), rédiger un corrigé « reconnu » aurait produit un contenu faux pour 2022.

**Pour produire le corrigé complet.** Transcrire par OCR les six pages du PDF (`283.pdf`, concours-bce.com) ou fournir un `sujet.txt` complet, puis rédiger le brut et le guidé dans la numérotation exacte du sujet.

**Contrôles de forme appliqués.** En-têtes exacts (`# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2022 · Corrigé` pour le brut, `· Corrigé guidé` pour le guide), avertissement non officiel et signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide ; blocs `> [!INDICATION]` avant la solution dans le guide ; guide plus long que le brut (5 442 octets contre 2 375, soit environ 2,3 fois) ; aucun fichier `meta.json` produit ; aucune construction LaTeX interdite (environnement d'alignement, macro de définition, dessin vectoriel) ; aucune matrice ; aucun bloc d'équation en display (aucune formule utilisée), donc les règles « blocs par paires » et « une relation par ligne de bloc » sont sans objet ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.

erreurs_majeures: 1 (source illisible : corps des 6 pages non transcrit)  
erreurs_mineures: 0  
questions_non_traitees_source: toutes (énoncé illisible, nombre de questions inconnu)
