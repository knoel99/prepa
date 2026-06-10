# Programmes officiels

Programmes officiels de mathématiques (Bulletin officiel / Éduscol), fournis au modèle
comme cadre de référence du corrigé.

## Fichiers installés (programme 2013)

- `programme_mpsi_maths.{pdf,txt}` — MPSI (sup), © Ministère 2013, 99 pages
- `programme_mp_maths.{pdf,txt}` — MP (spé), © Ministère 2013, 31 pages

Le pipeline reçoit la version **`.txt`** : le MPSI seul fait 99 pages, donc l'envoi en
PDF de l'ensemble (programmes + sujet + rapport) dépasserait le plafond de 100 pages de
l'API. Un programme est de la prose sans figure : le `.txt` est envoyé en bloc texte,
hors plafond et bien moins cher. Le `.pdf` est conservé comme original de référence.

## Versions

Le 2013 fait foi pour les sessions **2020–2022** (la réforme 2021 ne touche le MP qu'à
partir de 2022-2023). Pour les sujets **2023+**, remplacer par le programme **2021**
(MPSI 2021 + MP/MPI 2021), puis régénérer le `.txt`.

## Sources

- MPSI 2013 : <https://www.bibmath.net/ressources/mathsup/programme-MPSI.pdf>
- MP 2013 : <https://www.louboutin.org/LeSite20182019/mathematiques/Ressources/programmeMP.pdf>
- MP 2021 (pour 2023+) : <https://www.bibmath.net/ressources/mathspe/programme-MP.pdf>

Ces fichiers ne sont pas versionnés (voir `.gitignore`).
