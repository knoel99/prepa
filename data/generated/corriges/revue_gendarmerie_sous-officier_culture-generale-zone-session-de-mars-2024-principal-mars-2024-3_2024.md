# Gendarmerie Sous-officier — Culture générale (zone Session de mars 2024) — PRINCIPAL MARS 2024 3 2024 · Revue

## Source et périmètre

Le fichier `sujet.txt` a été lu en entier et confronté au `sujet.pdf` local, d'une page : les deux donnent le même texte. L'énoncé indique la durée (3 heures), le coefficient (7) et la note éliminatoire (inférieure à 6/20). Il reproduit l'extrait de l'arrêté du 27 avril 2011 modifié (annexe I – I – 1.1) et pose la question « Quels sont les avantages et inconvénients des réseaux sociaux ? ». Il ne comporte ni dossier, ni figure, ni limite de longueur. Le PDF ne mentionne aucune zone : le libellé « zone Session de mars 2024 » et la référence « PRINCIPAL MARS 2024 3 » viennent du catalogue et sont repris tels quels dans les titres.

Le dossier de l'épreuve ne contient aucun rapport de jury, et `data/generated/copies/` ne contient aucune copie IA pour cette épreuve. Le brut et le guidé sont donc des rédactions originales de cette session ; la présente revue est une relecture de ces deux textes, et non d'une copie source.

## Forme

- **Gabarit.** Culture générale : épreuve rédactionnelle, gabarit dissertation (`docs/CORRIGES.md`, « Épreuves rédactionnelles »). La consigne générale demandait `## Présentation du sujet` et `## Bilan` dans les deux fichiers ; la section rédactionnelle, à appliquer strictement, interdit tout titre `##` dans le brut, et `scripts/verifier_corriges.py` le refuse. Ces deux sections figurent donc seulement dans le guidé, comme pour les corrigés sous-officier de la session 2025.
- **Brut.** Titre, avertissement, signature, ligne `**Problématique**`, puis introduction, trois parties et conclusion séparées par quatre lignes `* * *`, sans titre ni numérotation apparente, sans encadré pédagogique. Environ 2 300 mots, soit une copie complète ; le guidé précise qu'une copie plus courte peut obtenir une excellente note.
- **Guidé.** Sections du gabarit dissertation : Présentation du sujet, Analyse du sujet, Problématique, Plan détaillé (trois `### Partie`), Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan. Chaque `#### Solution` (six au total) est précédée d'une à trois `[!INDICATION]` qui orientent sans livrer la réponse. Rappels de cours dans l'analyse et dans chaque partie. Introduction et conclusion reproduites à l'identique du brut. Le guidé fait environ 2,1 fois le brut en caractères (30 581 contre 14 457).
- **Encadré `[!JURY]`.** Aucun rapport n'étant disponible, il cite seulement l'extrait de l'arrêté imprimé sur l'énoncé, mot pour mot et attribué à l'arrêté. Aucune phrase n'est prêtée au jury.
- **Méta.** Pas de `corrige_<slug>.meta.json`, sur consigne. À sa création : `"gabarit": "dissertation"`, `"questions": 0`, `"rapport_reference": null`.
- **Technique.** Aucune formule, aucune figure, aucun caractère de contrôle (contrôle fait sur les deux fichiers).

## Contrôle des références

Aucune vérification en ligne n'a été faite pendant cette session (consigne : aucune commande réseau). Seuls des faits largement documentés et antérieurs à mars 2024 ont été retenus, pour rester dans ce qu'un candidat pouvait savoir le jour de l'épreuve. Les détails incertains ont été écartés ou formulés prudemment.

| Référence | Ce qui est affirmé | Précaution prise |
| --- | --- | --- |
| Facebook | Lancé le 4 février 2004 à Harvard ; plus de trois milliards d'utilisateurs actifs mensuels | Chiffre arrondi par défaut, présenté comme revendiqué par l'entreprise |
| Confinement | En France à partir du 17 mars 2020 | Aucune |
| #PorteOuverte | Soir des attentats du 13 novembre 2015 | Aucune |
| Tunisie | Immolation de Mohamed Bouazizi à Sidi Bouzid (décembre 2010) ; départ de Ben Ali le 14 janvier 2011 | Rôle de Facebook formulé comme une contribution, nuance développée dans le guidé |
| #MeToo, #BalanceTonPorc | Octobre 2017, après les révélations visant Harvey Weinstein | « Des milliers » de témoignages, sans chiffre précis |
| Brigade numérique | Créée en 2018, réponse en ligne jour et nuit | Année seule, sans date précise ni lieu |
| Capitole | 6 janvier 2021 ; émeutiers identifiés par leurs propres images | « De nombreux », sans chiffre |
| Mila | Janvier 2020, vidéo sur Instagram, déscolarisation ; onze condamnations en juillet 2021 | « Des milliers » de messages, sans chiffre |
| Samuel Paty | Assassiné le 16 octobre 2020 ; professeur à Conflans-Sainte-Honorine | Le lieu du crime n'est pas donné comme Conflans (l'attaque a eu lieu à proximité du collège, sur la commune voisine) |
| *Science*, 2018 | Fausses informations 70 % plus relayées que les vraies sur Twitter ; robots indifférents | Étude de Vosoughi, Roy et Aral, nommée dans le guidé |
| Cambridge Analytica | 2018 ; données de dizaines de millions d'utilisateurs recueillies à leur insu ; société ayant travaillé pour la campagne Trump de 2016 | Ordre de grandeur sans chiffre exact ; l'effet réel du ciblage n'est pas affirmé |
| VIGINUM | Créé en 2021 ; campagne russe imitant des quotidiens français dévoilée en juin 2023 | Le nom de code de la campagne n'est pas donné |
| Boston | Avril 2013 ; étudiant innocent désigné à tort par des internautes | Nom de l'étudiant volontairement omis |
| Patrick Le Lay | 2004, « du temps de cerveau humain disponible » | Seul le fragment exact est cité |
| Eli Pariser | « Bulle de filtres », 2011 | Effet présenté comme possible (« peut »), son ampleur étant discutée |
| Frances Haugen | 2021, documents internes sur Instagram et le mal-être d'adolescentes | Aucune citation de document |
| Platon, *Phèdre* | Mythe de Theuth et Thamous ; *pharmakon* | Paraphrase, sans guillemets |
| Umberto Eco | Propos de 2015 sur les « légions d'imbéciles » | Paraphrase sans guillemets dans le brut : l'original est en italien et ses traductions varient |
| Déclaration de 1789, article 11 | « parler, écrire, imprimer librement, sauf à répondre de l'abus de cette liberté dans les cas déterminés par la Loi » | Citation exacte, majuscule de « Loi » conservée |
| Lois de 2018, 2021 et 2023 | Harcèlement en meute (3 août 2018) ; mise en danger par diffusion d'informations personnelles (24 août 2021) ; majorité numérique (7 juillet 2023) ; influence commerciale (9 juin 2023, variante du guidé) | Contenu paraphrasé ; la loi de 2023 « prévoit » la majorité numérique, non encore appliquée en mars 2024 |
| Règlement sur les services numériques | Applicable à toutes les plateformes depuis le 17 février 2024 ; amendes jusqu'à 6 % du chiffre d'affaires mondial | Obligations résumées sans numéros d'articles |
| Loi Avia | Décision n° 2020-801 DC du 18 juin 2020, censure de l'essentiel de la loi | Motif résumé : incitation à retirer aussi des contenus licites |
| Trump, Musk | Suspension par Twitter en janvier 2021 ; rachat en 2022 | Aucun jugement porté sur les personnes |
| 3018, Pharos | Numéro national gratuit contre le cyberharcèlement ; signalement des contenus illicites | Aucune |
| Code de la défense, article L4121-2 | Réserve exigée par l'état militaire | Paraphrase |

Ont été écartés parce que postérieurs au concours : le rapport de la commission sur l'exposition des enfants aux écrans (avril 2024) et la loi visant à sécuriser et réguler l'espace numérique (mai 2024).

## Erreurs relevées et corrections apportées

Relecture faite pendant la rédaction ; aucune erreur majeure ne reste connue.

| Point | Nature | Gravité | Correction |
| --- | --- | --- | --- |
| Samuel Paty | Premier jet : « assassiné à Conflans-Sainte-Honorine », lieu inexact | Mineure | « Professeur d'histoire-géographie à Conflans-Sainte-Honorine » |
| Cambridge Analytica | Premier jet : ciblage électoral présenté comme établi | Mineure | Collecte à l'insu des utilisateurs, puis exploitation par une société ayant travaillé pour la campagne de 2016 |
| Majorité numérique | Premier jet : la loi « fixe », alors qu'elle n'était pas appliquée | Mineure | « Prévoit », et rappel de cours dans le guidé |
| Cohérence interne | L'introduction annonçait quatre propriétés, la transition et la conclusion n'en reprenaient que trois | Mineure | Les quatre propriétés sont reprises partout |
| Longueur du brut | L'« infodémie » (OMS, 2020) et Michel Desmurget (2019) chargeaient la partie II | Choix éditorial | Exemples retirés du brut et proposés en variantes dans le guidé |
| Encadré `[!JURY]` | Accord fautif (« le candidat… leur point de vue ») autour de la citation de l'arrêté | Mineure | « Les candidats doivent présenter… », citation inchangée |

## Points à vérifier par un relecteur humain

- L'année de création de la brigade numérique (2018) et la déscolarisation de Mila en 2020, retenues de mémoire.
- La date du 17 février 2024 pour l'application du règlement sur les services numériques à toutes les plateformes.
- La formule exacte de Patrick Le Lay et celle de l'article 11 de la Déclaration de 1789, citées entre guillemets.
