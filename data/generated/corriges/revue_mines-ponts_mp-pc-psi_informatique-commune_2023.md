# Revue — Mines-Ponts MP-PC-PSI · Informatique commune 2023

**Périmètre.** Les deux corrigés traitent Q1 à Q26 à partir du texte fourni. Aucun rapport de jury ni aucune copie antérieure distincte n’ont été fournis. Aucun barème ni commentaire de jury n’est attribué à la session.

**Figures et données absentes.** L’illustration de justification de la figure 1 et les rendus graphiques des exemples ne sont pas nécessaires pour résoudre les questions. Le croquis de Q2 est déduit des coordonnées, sans reconstituer une image manquante. Aucune largeur numérique n’est avancée pour les exemples de Q19–Q20 : les descriptions complètes des glyphes utilisés n’apparaissent pas dans l’extrait de base. **Aucune question n’est bloquée par ces limites.**

| Point contrôlé | Traitement retenu |
|---|---|
| Q4, casse du caractère | La demande explicite est `A` majuscule. L’appel ultérieur avec `"a"` désignerait un autre caractère. |
| Q6, type du résultat | L’annotation `->[float]` ne correspond pas à l’exemple. Le résultat est une liste de points, chaque point étant une liste de deux coordonnées. |
| Q14–Q17, domaine des tracés | L’assertion de Q14 exclut le parcours d’est en ouest ; elle ne corrige pas la pente excessive de Q15. Q17 choisit l’axe dominant et traite séparément le point unique. |
| Q18–Q20, unités discrètes | `taille` et la largeur en pixels comptent les rangées ou colonnes extrêmes incluses. Q20 renvoie une abscisse absolue ; le résultat pour le mot vide est une convention explicitée. |
| Q22–Q24, coût et état | La faisabilité inclut les espaces obligatoires, conformément au code de `cout`. La récurrence donnée porte sur le suffixe commençant en `i` malgré la formulation « jusqu’à l’indice i ». La complexité cubique du bas en haut tient compte des additions de `sum`. |
| Q25, valeur de retour du code fourni | `M[-1]` vaut 0 : l’optimum global se trouve en `M[0]`. Cette coquille ne modifie pas `t`. |
| Q26, blancs | Les longueurs et les marges sont déterminées par le calcul, non par la largeur visuelle des blancs dans l’extraction. Toute ligne de plusieurs mots est justifiée ; une ligne d’un seul mot est laissée à gauche sans remplissage final. |

**Compteurs.** Les incohérences de l’énoncé signalées ci-dessus ne sont pas comptées comme erreurs des corrigés livrés.

```text
erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0
```
