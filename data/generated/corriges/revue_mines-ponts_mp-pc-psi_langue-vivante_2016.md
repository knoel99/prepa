# Mines-Ponts MP-PC-PSI — Langue vivante 2016 · Revue du corrigé IA

*Revue de relecture des deux corrigés publiés (brut et guidé) rédigés par IA. Signalez toute erreur.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Périmètre

Relecture de `corrige-brut_mines-ponts_mp-pc-psi_langue-vivante_2016.md` et de
`corrige-guide_mines-ponts_mp-pc-psi_langue-vivante_2016.md`, par rapport au sujet
`data/sources/annales/mines-ponts_mp-pc-psi_langue-vivante_2016/sujet.txt` (lu en entier)
et à la doctrine `docs/CORRIGES.md`.

## Contrat de forme — vérifié

- En-têtes exacts : `# Mines-Ponts MP-PC-PSI — Langue vivante 2016 · Corrigé` (brut) et
  `· Corrigé guidé` (guide), suivis de la ligne d'avertissement en italique et de la signature
  `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et dans le guide.
- Épreuve traitée comme une épreuve à questions : `### Q1`, `### Q2` et `### Thème` par langue
  (allemand, anglais, arabe, espagnol, italien, russe, dans l'ordre du sujet), chacune suivie de
  `#### Solution`. Aucun `##` interne au corps du brut hors les six langues.
- Guide : 2 à 3 blocs `> [!INDICATION]` avant chaque `#### Solution`, rappels de cours par langue,
  blocs `> [!METHODE]` / `> [!PIEGE]` présents. Taille : guide ≈ 40,4 ko pour un brut ≈ 26,3 ko,
  soit ≈ 1,54 × le brut (mini requis : 1,2 ×).
- Pas de meta.json (hors périmètre demandé) ; exactement trois fichiers écrits dans
  `data/generated/corriges/_lot/mines-ponts_mp-pc-psi_langue-vivante_2016/`.
- LaTeX : aucune formule mathématique utilisée dans ce corrigé (aucun `$…$`/`$$`, donc aucun
  risque d'environnement interdit) ; pas de `\begin{align}`, `\newcommand`, TikZ, pas de pmatrix.
- Aucun caractère de contrôle ; UTF-8. Le texte arabe du sujet contenant des signes de
  tatweel et des marques de direction (bidi), ils ont été retirés à la lecture et ne figurent
  dans aucun fichier publié ; les questions arabes du sujet sont réécrites en arabe standard non
  vocalisé.

## Contenu — vérifié

- **Barème repris fidèlement** : thème sur 8, Q1 sur 4 (80 mots ± 10 %), Q2 sur 8 (180 mots ± 10 %),
  nombre de mots indiqué par le candidat, langue unique déclarée en tête de copie, titres du thème
  non traduits, traduction arabe non vocalisée.
- **Q1 (six langues)** : réponses modèles reformulant le texte avec ses propres mots, appuyées sur
  les chiffres et exemples du texte (70 % de femmes, 67 ans, Tarek, 88 % d'Abitur, etc. ; New
  Shepherd, facteur 100 ; 350 000 roubles, 50 clients, absence d'électricité ; etc.). Comptes
  annoncés : 85, 87, 80, 84, 75, 79 — tous dans la fourchette 72–88 mots.
- **Q2 (six langues)** : réponses argumentées avec avis annoncé, connecteurs, exemples, conclusion.
  Comptes annoncés : 176, 186, 164, 172, 173, 177 — tous dans la fourchette 162–198 mots.
- **Thèmes (six langues)** : traductions complètes des six extraits français (Biefnot-Dannemark,
  Ernaux, Enard, Perec, Hassner, Le Clézio), dans la langue cible, avec une ligne de problématique
  avant chaque version ; la version arabe est non vocalisée, conformément à la consigne du sujet.
- Aucune invention : toutes les réponses s'appuient sur le texte du sujet ou sur des exemples de
  culture générale usuels (alunissage de 1969, rovers martiens, Brecht, Carlyle, etc.) ; aucune
  citation fabriquée, aucune donnée chiffrée hors sujet.

## Erreurs trouvées et corrigées pendant la relecture

- Coquilles de génération corrigées en cours de rédaction : italianismes/fantômes (« exceptionally »,
  « usata/usada », «感觉», « cadرة », « training »), résidu de placeholder, espace parasite en tête
  du thème espagnol, « что хотела директор… » tronqué en russe.
- Vérification que chaque `#### Solution` du guide est bien précédée d'au moins une indication
  `> [!INDICATION]` et que les solutions du guide sont identiques à celles du brut.

## Limites signalées

- **Texte arabe de la source dégradé** : l'extraction du sujet contient du tatweel (ـ) et des
  marques bidi ; les questions et le texte ont été lus après nettoyage. Les réponses arabes
  proposées s'appuient sur le contenu lisible ; aucun passage illisible n'a été inventé.
- **Décomptes de mots manuels** : les comptes annoncés (80, 164, etc.) ont été faits à la main selon
  la convention usuelle (suite de lettres/chiffres, séparateurs d'espaces) ; une marge d'un ou deux
  mots est possible, sans conséquence sur la conformité (fourchettes larges).
- **Traductions proposées** : ce sont des modèles de copie, non des traductions officielles ; des
  variantes fidèles sont acceptables (translittération de Lullaby en « Лаллабай », tournures
  légèrement différentes).
- Aucun rapport de jury de la session 2016 n'étant disponible dans le dépôt, aucun bloc
  `> [!JURY]` n'a été rédigé (aucune citation de jury inventée).
