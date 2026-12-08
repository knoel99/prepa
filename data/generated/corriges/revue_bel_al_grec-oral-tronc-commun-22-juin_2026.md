# Revue — BEL AL — Grec (oral tronc commun 22 juin) 2026

Relecture des deux corrigés rédigés par IA (brut et guidé) pour l'oral de grec du tronc commun du 22 juin 2026 (session 2026), sujet lu en entier dans `data/sources/annales/bel_al_grec-oral-tronc-commun-22-juin_2026/sujet.txt`.

## Périmètre et limites de la source

- Le `sujet.txt` se réduit à l'annonce « Grec. Traduction et commentaire et Textes antiques 22 juin » suivie de la **liste de huit auteurs** : Plutarque, Aelius Aristide, Euripide, Pseudo-Lucien, Platon, Isocrate, Achille Tatius, Homère. Le `sujet.pdf` est un fichier binaire non lisible avec les outils de lecture de fichiers ; la transcription `.txt` fait foi. La source contient des caractères de saut de page (`\f`) : **aucun caractère de contrôle n'a été reproduit** dans les trois fichiers produits.
- **Aucun billet, passage, titre d'œuvre précis ou texte grec de sujet n'est publié** : il était donc impossible de proposer une traduction ou un commentaire de passage, et rien n'a été inventé. Le corrigé porte sur ce qui est déductible du sujet : déroulement des deux formats, méthode de la traduction et du commentaire, orientation par auteur.
- Les éléments chiffrés du format « Textes antiques » (1 h 30 de préparation, 30 min de passage, traduction ~10 min sur 6 points, commentaire ~20 min sur 14 points, double tirage entre trois billets, ouvrages fournis, corpus 2026 « Amour et amitié » : Odyssée III-VII, Hippolyte, Lysis, Leucippé et Clitophon) et les exemples de fautes de traduction (ἀνθρώποισι, θάττον, σόν) proviennent du **rapport de jury 2026** présent dans le corpus (`data/sources/annales/bel_al_grec-oral-textes-antiques-exemple-du-jury-chariton-et-euripide_2026/sujet.txt`) ; ils sont signalés « rapport 2026 ». Les deux citations entre guillemets du guidé ([!JURY]) en sont extraites mot pour mot.
- Les orientations par auteur (Q7-Q14) s'appuient sur des connaissances générales sûres (genres, œuvres principales, caractéristiques de style) ; aucune citation d'œuvre, aucun passage cité, aucune référence de billet n'a été fabriquée.

## Couverture et vérifications

- **Couverture** : les 14 questions (Q1-Q14) sont traitées, dans l'ordre, dans le brut comme dans le guidé ; chaque `### Q<n>` est suivi de `#### Solution` ; dans le guidé, chaque question comporte **au moins une indication `> [!INDICATION]` avant sa solution** (1 à 3 indications graduées, aucune ne donne le résultat). Aucun bloc d'indication dans le brut. Sections « Présentation du sujet » et « Bilan » présentes dans les deux fichiers.
- **Vérifications de fond** :
  - la liste des huit auteurs est recopiée exactement, dans l'ordre du sujet (Plutarque, Aelius Aristide, Euripide, Pseudo-Lucien, Platon, Isocrate, Achille Tatius, Homère) ;
  - les durées et le barème du format Textes antiques sont conformes au rapport 2026 du corpus (1 h 30 / 30 min, 6/20 et 14/20, 7-8 lignes hors corpus pour la traduction, une page bilingue dans le corpus pour le commentaire, double tirage entre trois billets) ;
  - le corpus 2026 « Amour et amitié » est conforme au rapport 2026 (Homère, Odyssée III-VII ; Euripide, Hippolyte ; Platon, Lysis ; Achille Tatius, Le Roman de Leucippé et Clitophon) ;
  - les citations entre guillemets du guidé (« il est inacceptable d'omettre délibérément un passage ou de demander au jury une aide supplémentaire au cours de l'exercice », « la reprise est une étape cruciale qui peut faire regagner un nombre considérable de points », « physiologie du plaisir féminin ») sont des extraits exacts du rapport 2026 ; aucune autre citation de jury n'est attribuée au jury.
- **Forme** : en-têtes conformes (`# BEL AL — Grec (oral tronc commun 22 juin) 2026 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; questions en `### Q<n>` suivies de `#### Solution` ; indications, rappels de cours et encadrés `[!METHODE]` / `[!PIEGE]` / `[!JURY]` réservés au guidé ; pas de `\begin{align}` nu, de `\newcommand` ni de TikZ ; aucune matrice (donc pas de `pmatrix` nécessaire) ; aucun bloc `$$` utilisé, donc aucun risque de `$$` non appariés ; aucun caractère de contrôle dans les trois fichiers ; pas de méta.json produit (hors périmètre demandé).
- **Tailles** : brut ≈ 14,2 Ko (14 158 octets), guidé ≈ 26,4 Ko (26 361 octets), soit un rapport d'environ **1,86** (exigence : au moins 1,2).
- **Compteurs** : erreurs majeures : 0 ; erreurs mineures : 0 ; questions non traitées : 0.

## Incertitudes

- Les modalités exactes (durées de préparation et de passage) du format traditionnel « traduction et commentaire » du tronc commun ne figurent pas dans les sources lues ; seules celles du format Textes antiques (rapport 2026) sont données avec chiffres, et le corrigé ne les extrapole pas.
- Le sujet publié ne disant pas quels auteurs servaient la traduction et lesquels le commentaire le 22 juin, le corrigé traite la liste comme un ensemble alimentant les deux parties, sans répartir les auteurs entre billets.
