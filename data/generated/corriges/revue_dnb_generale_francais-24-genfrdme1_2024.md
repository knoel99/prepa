# Revue — DNB Générale — Français — 24-GENFRDME1 2024

Relecture des corrigés brut et guidé contre le sujet source (`data/sources/annales/dnb_generale_francais-24-genfrdme1_2024/sujet.txt`, extraction texte du PDF officiel 24GENFRDME1).

## Portée de la source

- **Important (périmètre)** — le sujet extrait ne couvre que la **dictée** (pages 1–2 sur 2, 10 points, 20 min). Les parties « grammaire et compétences linguistiques » et « compréhension et compétences d'interprétation » ainsi que la rédaction, qui portent le reste des points de l'épreuve de français, sont absentes de la source. Les deux corrigés traitent donc uniquement la dictée ; cette limite est énoncée dans les deux présentations et dans les deux bilans, elle n'est pas dissimulée.
- La dictée n'entre dans aucun des deux gabarits documentés (elle n'a ni question numérotée, ni sujet rédactionnel au sens de `docs/CORRIGES.md` § « Épreuves rédactionnelles ») : les corrigés emploient des sections thématiques (`## Dictée`, `## Les temps du récit…`) avec `#### Solution` dans le guidé, sans numéroter de questions fictives.

## Vérifications effectuées

- **Texte de la dictée** : les deux paragraphes des corrigés ont été confrontés mot à mot à la source (lignes 54–64 du `sujet.txt`), y compris la ponctuation et les deux titres inscrits au tableau (« Penanster », « Marc Dugain, La chambre des officiers, 1999 »). Conformité vérifiée.
- **Attribution** : le texte est bien celui de *La chambre des officiers* de Marc Dugain (1999) ; l'auteur, le titre et la date sont ceux du sujet. Aucune information supplémentaire sur l'œuvre n'a été avancée au-delà de ce que le sujet et la connaissance publique du roman établissent (institution de Douaumont, Marguerite devenue sourde) ; la présentation reste sur ce terrain vérifiable.
- **Faits de langue** : l'analyse des temps (passé simple « devint, s'intégra, finirent, refusa, fut dépêché » ; imparfait « adressions, répétait, redoutait, lassions, contrastait, étaient, écrivait » ; plus-que-parfait « n'avait pas informé » ; présent « sont atteints ») relue verbe par verbe contre le texte. Les décomptes de lettres des mots difficiles ont été revus au second tour (corrections apportées : « dépêché » un seul p, « quotidiennes » un seul d au radical, « naturellement » double l et non double n, « leur » pronom indirect présenté une seule fois).
- **Forme** : en-tête, avertissement et signature identiques dans les deux fichiers ; sections `Présentation du sujet` et `Bilan` présentes dans le brut et le guidé ; aucune donnée de jury inventée — le bloc `[!JURY]` du guidé formule des exigences générales de correction sans citation ni attribution, faute de rapport de jury DNB disponible dans le dépôt.
- **Format technique** : aucun LaTeX, aucune figure, aucun caractère de contrôle ; encadrés `> [!INDICATION|METHODE|PIEGE|JURY]` uniquement dans le guidé, aucun dans le brut.
- **Longueur relative** : le guidé atteint bien plus de 1,2 × le brut (indications graduées, rappels de cours, bilans développés), conformément à la règle.

## Erreurs corrigées lors de la relecture

| Question | Nature | Gravité | Correction |
|---|---|---|---|
| Présentation brut et guide | lettres comptées à tort dans les remarques orthographiques (« dépêché » deux p, « quotidiennes » double d, « naturellement » double n) | mineure | décomptes corrigés dans les deux fichiers |
| Brut, pronoms | « leur » décrit deux fois avec des libellés incohérents | mineure | fusion en un seul point : pronom indirect invariable, distinct de l'article |
| Guide, [!JURY] | risque de fausse attribution à un rapport de jury absent | mineure | reformulé sans citation ni attribution |

## Questions non traitées de la source

Aucune : l'intégralité du sujet extrait (la dictée seule) est traitée. Les parties manquantes de l'épreuve proviennent de l'absence de source, non d'un choix de correction — à reprendre si le PDF complet est un jour versé.
