# Titres seuls — CCINP MP sciences industrielles 2026

Clé : `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md`.
Protection levée pour cette clé seulement. Les cinq autres clés de
`corrections-ponctuelles.json` n'ont pas été lues pour écriture.

Source : objet R2 actuel (correction manuelle `split("\\t")` conservée).
Pas de régénération LaTeX, pas de #94, pas de `sync_docs_to_r2`.
Transformation : `_titres_questions` du commit `fedd2a3` uniquement.
Pas de `\\boxed`, pas de `\\mathrm{d}`, pas de nombres SI, pas de recollement de H1.
Le pipeline complet `appliquer` produit un autre texte ; il n'a pas été envoyé.

| | MD5 |
| --- | --- |
| avant | `6e83a39e68a95f492cf0b9ef3bfa91b0` |
| après (relu = ETag) | `62e438a97fda91c0100ee7d5b2e00e04` |

46 titres, de `**Question Q1**` à `**Question Q46**`, deviennent `### Question Q1` … `### Question Q46`.
`Content-Type` : `text/markdown`. PDF et `annales/` intacts.
Le diff `n=0` n'a aucun autre hunk : chaque suppression est `**Question Qn**`, chaque ajout est `### Question Qn`.

```diff
--- avant.md
+++ apres.md
@@ -74 +74 @@
-**Question Q1**
+### Question Q1
@@ -96 +96 @@
-**Question Q2**
+### Question Q2
@@ -124 +124 @@
-**Question Q3**
+### Question Q3
@@ -147 +147 @@
-**Question Q4**
+### Question Q4
@@ -169 +169 @@
-**Question Q5**
+### Question Q5
@@ -190 +190 @@
-**Question Q6**
+### Question Q6
@@ -204 +204 @@
-**Question Q7**
+### Question Q7
@@ -234 +234 @@
-**Question Q8**
+### Question Q8
@@ -254 +254 @@
-**Question Q9**
+### Question Q9
@@ -294 +294 @@
-**Question Q10**
+### Question Q10
@@ -313 +313 @@
-**Question Q11**
+### Question Q11
@@ -348 +348 @@
-**Question Q12**
+### Question Q12
@@ -383 +383 @@
-**Question Q13**
+### Question Q13
@@ -409 +409 @@
-**Question Q14**
+### Question Q14
@@ -440 +440 @@
-**Question Q15**
+### Question Q15
@@ -467 +467 @@
-**Question Q16**
+### Question Q16
@@ -499 +499 @@
-**Question Q17**
+### Question Q17
@@ -525 +525 @@
-**Question Q18**
+### Question Q18
@@ -555 +555 @@
-**Question Q19**
+### Question Q19
@@ -604 +604 @@
-**Question Q20**
+### Question Q20
@@ -657 +657 @@
-**Question Q21**
+### Question Q21
@@ -692 +692 @@
-**Question Q22**
+### Question Q22
@@ -723 +723 @@
-**Question Q23**
+### Question Q23
@@ -764 +764 @@
-**Question Q24**
+### Question Q24
@@ -791 +791 @@
-**Question Q25**
+### Question Q25
@@ -818 +818 @@
-**Question Q26**
+### Question Q26
@@ -845 +845 @@
-**Question Q27**
+### Question Q27
@@ -865 +865 @@
-**Question Q28**
+### Question Q28
@@ -906 +906 @@
-**Question Q29**
+### Question Q29
@@ -933 +933 @@
-**Question Q30**
+### Question Q30
@@ -963 +963 @@
-**Question Q31**
+### Question Q31
@@ -1021 +1021 @@
-**Question Q32**
+### Question Q32
@@ -1057 +1057 @@
-**Question Q33**
+### Question Q33
@@ -1131 +1131 @@
-**Question Q34**
+### Question Q34
@@ -1176 +1176 @@
-**Question Q35**
+### Question Q35
@@ -1207 +1207 @@
-**Question Q36**
+### Question Q36
@@ -1287 +1287 @@
-**Question Q37**
+### Question Q37
@@ -1310 +1310 @@
-**Question Q38**
+### Question Q38
@@ -1337 +1337 @@
-**Question Q39**
+### Question Q39
@@ -1358 +1358 @@
-**Question Q40**
+### Question Q40
@@ -1378 +1378 @@
-**Question Q41**
+### Question Q41
@@ -1423 +1423 @@
-**Question Q42**
+### Question Q42
@@ -1459 +1459 @@
-**Question Q43**
+### Question Q43
@@ -1479 +1479 @@
-**Question Q44**
+### Question Q44
@@ -1501 +1501 @@
-**Question Q45**
+### Question Q45
@@ -1537 +1537 @@
-**Question Q46**
+### Question Q46
```
