# Revue — Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2022

Relecture du corrigé brut et du corrigé guidé contre le sujet (`data/sources/annales/bac-technologique_stl_mathematiques-polynesie-biotechnologies_2022/sujet.txt`), lu en entier. Aucun rapport de jury de cette épreuve n'est disponible : aucun bloc `[!JURY]` ne cite ni n'attribue de phrase à un rapport ; les attentes formulées sont générales, sans guillemets.

## Contrôles effectués

- **Numérotation** : les 16 questions du sujet (Q1 à Q16) sont traitées dans l'ordre, avec les cinq étapes de la partie I et la question de synthèse de la partie II ; les deux corrigés comptent 16 `#### Solution`. Les choix laissés au candidat (C1 : deux questions parmi Q1\*, Q4\*, Q15\* ; C3 : trois parmi Q5\*\*, Q9\*\*, Q11\*\*, Q13\*\* ; C4 : trois parmi Q3\*\*\*, Q6\*\*\*, Q12\*\*\*, Q14\*\*\* ; Q2, Q7, Q8, Q10 et Q16 obligatoires) sont rappelés en présentation : le corrigé traite toutes les questions, donc toutes les combinaisons.
- **Q2** : la loi de croissance exponentielle est écrite $N = N_0 e^{\mu t}$, puis linéarisée en $\ln N = \ln N_0 + \mu t$ ; la méthode de la pente est donnée. La valeur $\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}$ est une lecture du graphique du document 1b, non exploitable en texte ; elle est cohérente avec la croissance d'*E. coli* en LB à 37 °C (temps de doublement d'environ 21 min).
- **Q7** : calcul revérifié : $5{,}00 \times 0{,}387 / 0{,}313 = 6{,}182$, soit $6{,}18\ \text{g}\cdot\text{L}^{-1}$, valeur inférieure à la limite de linéarité de 10 g/L.
- **Q8** : $6{,}18 \times 0{,}030 = 0{,}1854$, soit environ 185 mg ; conversion des 30 mL en 0,030 L vérifiée.
- **Q9** : rapport $185/10 = 18{,}5$, cohérent avec les valeurs précédentes.
- **Q11** : les CMI sont relues dans le tableau du document 4 : 6,25 µmol·L⁻¹ (*C. difficile*), 12,5 µmol·L⁻¹ (*E. faecalis*), 25 µmol·L⁻¹ (*S. aureus*), non atteinte au-delà de 100 µmol·L⁻¹ (*P. aeruginosa*, *S. enterica*). Le critère d'activité (CMI inférieure ou égale à 25 µmol·L⁻¹) est appliqué tel quel.
- **Q12** : la conclusion « spectre étroit » est cohérente avec la liste des souches sensibles (trois Gram +) et insensibles (deux Gram −).
- **Q14** : les justifications (pepsine/estomac, pH 2,0 ; pancréatine/intestin grêle, pH 7,3 ; 37 °C ; 2 h) s'appuient sur le texte du document 6 et sur la physiologie digestive.
- **Forme** : titre, avertissement et signature identiques dans les deux fichiers ; sections `## Présentation du sujet` et `## Bilan` présentes dans les deux ; `### Q<n>` puis `#### Solution` ; 31 indications `[!INDICATION]` dans le guidé, au moins une avant chaque solution ; pas de `\begin{align}`, de `\newcommand`, de TikZ, de matrice ni de figure HTML ; une seule relation par bloc `$$…$$` ; encodage UTF-8, pas de caractère de contrôle.

## Limites liées à la source

Le sujet extrait en texte ne contient pas le contenu des documents-images. Les lectures suivantes sont des lectures graphiques ou des déductions, avec la méthode donnée dans le corrigé et la limite rappelée en présentation comme en bilan :

| Question | Document | Limite |
|---|---|---|
| Q2 | Document 1b (courbe de croissance) | La pente de la phase exponentielle n'est pas lisible dans le texte ; $\mu_{\text{expo}} \approx 2{,}0\ \text{h}^{-1}$ est la valeur attendue pour *E. coli* en LB à 37 °C, à confirmer sur le graphique original. La comparaison avec *R. gnavus* (1,0 h⁻¹) reste valable tant que la lecture donne $\mu > 1{,}0\ \text{h}^{-1}$. |
| Q4, Q6 | Document 2 (carte du plasmide) | La position exacte du site SmaI à l'intérieur du gène GFP est déduite de la logique de la question (inactivation insertionnelle) ; la carte est une image, mais la liste des éléments du plasmide est donnée en texte. |
| Q13 | Document 5 (viabilité cellulaire) | La conclusion « viabilité supérieure à 80 % aux concentrations actives » est la lecture attendue du graphique ; les courbes ne sont pas lisibles dans le texte et la valeur exacte doit être vérifiée sur le document original. |
| Q14 | Document 6a (conditions du tube digestif) | Le tableau des conditions physiologiques est une image ; les paramètres (pH, température, durée) sont justifiés à partir du texte du document 6 et des connaissances physiologiques. |

## Erreurs constatées

- **Bloquantes** : aucune.
- **Majeures** : aucune.
- **Mineures** : les quatre lectures signalées ci-dessus ; le titre d'en-tête retient « Mathématiques » (libellé du slug) alors que la page de garde du sujet porte « Sciences et Technologies de Laboratoire — Biochimie, Biologie et Biotechnologies » ; l'en-tête imposé pour ce lot est conservé tel quel.

## Corrections apportées

Aucune copie IA source n'était disponible pour cette épreuve : le corrigé a été rédigé directement à partir du sujet. Les calculs de Q7 à Q9 et les lectures de Q11 ont été revérifiés ; les formules à plusieurs égalités ont été découpées en blocs d'une seule relation, conformément à la consigne de forme. Conformément à la consigne de ce lot, aucun fichier `corrige_<slug>.meta.json` n'est produit : seuls les trois Markdown demandés sont livrés.
