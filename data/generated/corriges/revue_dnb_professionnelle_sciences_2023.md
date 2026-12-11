# Revue — DNB Professionnelle · Sciences 2023

Relecture des deux corrigés (`corrige-brut` et `corrige-guide`) contre le sujet `data/sources/annales/dnb_professionnelle_sciences_2023/sujet.txt` et la doctrine `docs/CORRIGES.md`.

## Portée

- Sujet lu en entier : page de garde, physique-chimie (Q1 à Q6, documents 1 à 4), SVT (Q1 à Q5, documents 1 à 4).
- Les 11 questions du sujet sont traitées dans les deux corrigés, dans la numérotation exacte du sujet, avec les titres de parties (« Physique-chimie », « Sciences de la vie et de la Terre »).
- Aucun rapport de jury n'est disponible pour cette épreuve : aucun bloc `[!JURY]` n'invoque un rapport ; les deux blocs `[!JURY]` du guidé (Q4 et Q5 de SVT) énoncent des exigences générales de correction sans citation ni attribution.

## Erreurs bloquantes

Aucune.

## Erreurs majeures

Aucune. Les réponses de physique-chimie sont entièrement déductibles du sujet et vérifiées :

- Q2 : ordre C → B → A → D (cohérent avec le protocole) ;
- Q3 : ions chlorure et calcium présents, fer II et sulfate absents (croisement documents 1 et 2) ;
- Q4 : $E = 500 \times 4 = 2\,000$ W.h = 2 kWh (formule et données du sujet).

## Limites de la source (figures illisibles)

Le sujet a été extrait en texte ; deux documents SVT sont des images sans texte exploitable :

1. **Document 2 (carte de répartition 2004–2020)** — concerne Q2 de SVT. La description générale (introduction en 2004, extension depuis le Sud-Ouest) est déductible des documents 1 et 2 (texte), mais **l'année de présence dans les Landes ne l'est pas** : le corrigé donne la méthode de lecture et refuse explicitement d'inventer l'année, en renvoyant à la carte de l'énoncé papier. Limite signalée dans les deux corrigés (présentation, Q2, bilan) et dans la revue.
2. **Document 3 (image du piège et des captures après 48 h)** — concerne Q3 de SVT. Les deux valeurs chiffrées demandées ne sont pas dans le texte : le corrigé donne la méthode (valeur d'efficacité, valeur de non-spécificité) et la structure de la réponse attendue, sans inventer de nombres. Limite signalée aux mêmes endroits.

Aucune valeur chiffrée inventée nulle part dans les deux corrigés.

## Vérifications de forme

- En-tête, avertissement et signature conformes à la consigne du lot (`# DNB Professionnelle — Sciences 2023 · Corrigé` / `· Corrigé guidé`, ligne italique, `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse standard`).
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers.
- Épreuve à questions : `### Q<n>` puis `#### Solution` pour chacune des 11 questions ; aucun bloc d'encadré dans le brut.
- LaTeX : blocs `$$…$$` à une seule relation par ligne, pas de `\begin{align}`, `\newcommand` ni TikZ ; formules chimiques en indices simples ($H_2O$, $Cl^-$, $Fe^{2+}$, $Ca^{2+}$, $SO_4^{2-}$), compatibles KaTeX.
- Guide ≥ 1,2 × le brut ; indications graduées avant chaque solution ; rappels de cours en tête des deux parties ; blocs `[!METHODE]`/`[!PIEGE]` utilisés sans remplissage.
- UTF-8, français soigné, sans emoji, aucun caractère de contrôle.

## Corrections apportées

Aucune correction postérieure à la rédaction : les relectures internes n'ont relevé aucun écart au sujet ni à la doctrine.
