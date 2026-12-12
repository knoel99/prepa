# X-ENS PC — Arabe 2020 · Revue du corrigé

## Sources et périmètre

Le fichier `data/sources/annales/x-ens_pc_arabe_2020/sujet.txt`, lu en entier, est une notice. Son champ `lien_source` désigne `2020_MPPC_sujet_Arabe.pdf`. Le registre du dépôt, `src/bellecopie/corpus/banques_donnees/mp_pc_psi_francais_langues_2020.py`, associe la même référence à l’écrit commun MP, PC et PSI. La garde confirme la session, la filière PC et le code XEULCR.

Le texte intégral et les dix pages du PDF ont été lus dans `data/sources/annales/x-ens_mp-pc-psi_arabe_2020/`. Le 22 avril figurant sur la garde correspond au calendrier initial. La notice PC signale le report au 24 juin. La durée des deux parties réunies est de quatre heures.

La relecture porte sur les deux compositions originales et leur accompagnement. La règle de `docs/CORRIGES.md` relative aux épreuves mixtes de langues s’applique ici. Les repères Q1 et Q2 correspondent aux consignes A et B, dont les intitulés sont conservés. Les quatre premiers documents alimentent la synthèse. Seul le cinquième sert de point de départ au texte d’opinion.

## Vérification de la synthèse

| Source et pages imprimées | Point vérifié dans le brut et le guidé |
| --- | --- |
| Document 1 · محمد سعيدي, *إنسانيات*, 1998, p. 2–3 | Les réserves sur l’initiative individuelle sont attribuées aux tenants du changement. L’analyse de l’auteur porte sur l’adaptation des traditions et sur la place des préoccupations sociales dans la fête. |
| Document 2 · Rédaction de *القبس*, 25 avril 2019, p. 4–5 | Le soutien à la publication du roman de لينا الذكير se distingue du financement majoritaire du magasin de دينا شبيب par ses proches. L’offre faite à لولوة السديري reste disponible. L’avertissement d’أندي سيمون concerne la gestion des fonds. |
| Document 3 · إميل أمين, *الاتحاد*, 24 août 2016, p. 6–7 | La formulation du bilan a été précisée. Le message peut se substituer à la visite. L’appel intermédiaire conservait la voix du proche. La distinction entre télévision nationale et chaînes satellitaires ainsi que les craintes concernant les adolescents sont attribuées au chroniqueur. |
| Document 4 · *تشرين*, 12 mars 2019, p. 8 | L’extraction textuelle ne conserve que la référence de l’article. La page 9 du PDF, numérotée 8, montre les mots « وسائل التواصل الاجتماعي » au-dessus de la porte, les mains griffues dans l’ouverture, le personnage qui pousse le battant et les trois personnes sur le canapé. Ces indices justifient la lecture de la scène comme une intrusion. |

La signature stylisée du dessin ne permet pas une attribution individuelle certaine. Le corrigé cite le journal et exploite les éléments lisibles du dessin.

## Vérification du texte d’opinion

Le document 5, p. 9, est attribué à مانية عبيد sur *DW*. La référence imprimée porte la date du 15 juin 2006 et le début du texte évoque le 15 mai. Le texte d’opinion retient uniquement l’année. La comparaison des deux modèles familiaux relève de l’autrice. Les propos sur les conditions de travail, le manque de démocratie familiale, la pauvreté et l’intervention des proches relèvent du témoignage d’إيمان عوف.

Le point décisif pour l’argumentation est la portée des chiffres européens. L’éditorial cite 2,2 millions de mariages et un million de divorces en 2004. Le couple supposé marié en 1994 illustre la différence entre deux totaux annuels et le suivi des mêmes unions. La date de 1994 est introduite par une hypothèse. Les deux formations du soir, l’effet d’une augmentation proportionnelle et la disponibilité de la grand-mère appartiennent également au raisonnement du candidat.

## Contrôle des longueurs et de la forme

Le décompte porte sur les mots graphiques du texte arabe, nombres compris. Les particules attachées restent dans le même mot. La question d’ouverture arabe de A entre dans le calcul. Les problématiques en français et les mentions du décompte restent hors copie. L’expression régulière du compteur français dans `src/bellecopie/benchmark/grader.py` ne couvre pas l’alphabet arabe.

| Composition | Limites | Corps | Titre | Total avec titre |
| --- | --- | --- | --- | --- |
| A · Synthèse | 600 à 675 | 642 | 8 | 650 |
| B · Opinion | 500 à 600 | 569 | 4 | 573 |

Les deux décomptes respectent les limites avec ou sans les titres. Les compositions sont identiques dans les deux versions. Le guidé propose trois indications avant chaque solution et des rappels sur la mise en regard, les prépositions, le duel et l’hypothèse. Les deux consignes sont traitées intégralement.
