# Gendarmerie Sous-officier — Culture générale (zone Session de mars 2024) — PRINCIPAL MARS 2024 2 2024 · Revue

## Source et périmètre

Le fichier `sujet.txt` a été lu en entier et confronté au `sujet.pdf` d’une page du même dossier : les deux textes concordent. L’épreuve est la composition de culture générale du concours externe sur épreuves d’admission au corps des sous-officiers de gendarmerie : trois heures, coefficient 7, note éliminatoire inférieure à 6/20, annexe I – I – 1.1 de l’arrêté du 27 avril 2011 modifié. Le sujet unique est « Vivons nous dans une société de plus en plus violente ? », sans document, sans figure et sans longueur imposée.

Le dossier ne contient ni rapport de jury ni copie IA antérieure. Les deux corrigés sont donc une rédaction originale de cette session, et cette revue en est la relecture de contrôle. Le bloc `[!JURY]` du guidé s’appuie sur les seules exigences écrites dans l’énoncé, sans citation de rapport.

## Contrôle de forme

- Gabarit « dissertation » de `docs/CORRIGES.md` (« Épreuves rédactionnelles ») : le brut est une copie rédigée, sans titre `##` ni numérotation. Il porte la ligne `**Problématique**` après la signature et des séparateurs `* * *` entre l’introduction, les trois parties et la conclusion. La consigne demandant `## Présentation du sujet` et `## Bilan` dans le brut vaut pour le gabarit à questions ; pour une dissertation, `scripts/verifier_corriges.py` refuse tout titre `##` dans le brut. Ces deux sections figurent dans le guidé.
- Guidé : Présentation du sujet, Analyse du sujet, Problématique, Plan détaillé (trois `### Partie`), Références et exemples, Introduction et conclusion rédigées, Pièges à éviter, Bilan. Chaque `#### Solution` (six) est précédée d’au moins une `[!INDICATION]`. Les rappels de cours et de méthode sont en `[!METHODE]`. L’introduction et la conclusion sont reprises mot pour mot du brut.
- Aucune formule, aucun encadré dans le brut, aucun caractère de contrôle. Pas de méta, conformément à la consigne du lot : elle sera créée au versement avec `"gabarit": "dissertation"` et `"questions": 0`.

## Points relus

| Point | Nature | Gravité | Traitement |
| --- | --- | --- | --- |
| Trait d’union absent de l’énoncé (« Vivons nous ») | forme de l’énoncé | sans incidence | Sujet cité tel quel dans le guidé ; la copie écrit « vivons-nous », et le guidé signale la correction au candidat. |
| Superlatif historique | exactitude | corrigé en rédaction | Une première formulation (« jamais la violence n’a été aussi rare ») a été remplacée par un constat vérifiable : à l’échelle des siècles, l’homicide est devenu un fait rare. |
| Taux d’homicide | donnée chiffrée | sûre en ordre de grandeur | « Moins de deux pour 100 000 habitants » aujourd’hui en France, « plusieurs dizaines dans certaines villes » de la fin du Moyen Âge, plutôt qu’un chiffre annuel précis. |
| Femmes tuées par leur conjoint ou ex-conjoint | donnée chiffrée | sûre en ordre de grandeur | « De l’ordre d’une centaine par an », sans chiffre d’une année donnée. |
| Premiers chiffres 2023 du SSMSI | donnée | à confirmer avant publication | Formulation qualitative : hausse des coups et blessures volontaires et des violences sexuelles enregistrés en 2023, sans pourcentage. |
| Enquêtes de victimation | interprétation | à confirmer avant publication | Formulation prudente : pas d’augmentation « d’une telle ampleur » des agressions physiques déclarées. |
| Marseille 2023 | donnée chiffrée | à confirmer avant publication | « Près d’une cinquantaine de morts », niveau record ; décompte officiel à vérifier. |
| Samuel Paty | précision de lieu | corrigé en rédaction | Présenté comme « professeur à Conflans-Sainte-Honorine », car l’attentat a eu lieu sur la commune voisine d’Éragny. |
| Mucchielli (2011) | chronologie | corrigé en rédaction | « Voyait déjà » : l’ouvrage précède les hausses récentes et ne peut pas les commenter. |
| Citations entre guillemets | exactitude | contrôlée | Quatre seulement : un fragment de Weber dans la traduction française usuelle, l’article 371-1 du Code civil, l’article 12 de la Déclaration de 1789 et l’article L. 111-1 du Code de la sécurité intérieure. Tocqueville et Arendt sont paraphrasés sans guillemets. |
| Anachronismes | cohérence temporelle | contrôlée | Aucun fait postérieur à mars 2024 dans la copie : les exemples s’arrêtent à novembre 2023 et aux premiers chiffres de 2023, publiés au début de 2024. |
| Personnes nommées | respect des victimes | contrôlée | Seules des victimes dont le nom a été rendu public dans le débat national sont nommées ; les auteurs ne le sont pas ; l’étudiante tuée à Marseille ne l’est pas. |

## Limites

Travail sans accès réseau : les références (auteurs, titres, dates) et les faits d’actualité proviennent des connaissances du rédacteur et n’ont pas été recoupés en ligne pendant cette session. Les trois points « à confirmer avant publication » portent sur des données récentes. Aucun ne porte la structure de l’argumentation, et chacun peut être retiré sans affaiblir la copie.
