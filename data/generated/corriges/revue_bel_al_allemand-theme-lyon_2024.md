# BEL AL — Allemand (thème Lyon) 2024 · Revue

**Publication à suspendre.** Le passage français manque dans le dépôt. La traduction allemande reste à rédiger dans les deux versions.

## Vérification des sources

Le fichier `data/sources/annales/bel_al_allemand-theme-lyon_2024/sujet.txt` a été lu en entier. Ses 458 octets forment une notice JSON. Les champs `provenance` et `message` reprennent la même observation sur la page de garde. Le champ `lien_source` désigne la page 10 du fascicule de spécialité. Le dossier de l’épreuve contient uniquement cette notice.

Dans `src/bellecopie/corpus/banques_donnees/`, l’entrée « Allemand » de `bel_2024.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer trois renvois.

| Document | Page du PDF | Portée |
|---|---|---|
| *Épreuves de spécialité* | 10 | Thème allemand demandé |
| *Allemand 2024 OK* | 16 | Rubrique du rapport consacrée au thème |
| *Commentaire d’un texte en LVE et traduction* | 2 | Autre épreuve d’allemand |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` recense le fascicule à la ligne 2917 et le rapport à la ligne 2887. Aucun PDF local vérifié ne correspond à leurs empreintes SHA-256. La recherche dans les fichiers et l’historique Git disponibles localement n’a fourni ni transcription du passage ni copie à relire. Aucun accès réseau n’a été effectué.

## Relecture

| Repère | Nature et gravité | Décision |
|---|---|---|
| Q1 — Thème | Lacune bloquante de la source. La consigne exacte et tout le passage sont absents. | Signaler la limite dans les deux versions. Écarter la phrase de provenance de la traduction. |

Q1 sert de repère éditorial pour le thème. La numérotation originale demeure inconnue. Les exemples du guidé illustrent des règles générales de langue. Aucun choix de traduction, auteur ou avis du jury n’est attribué à la session sans pièce justificative.

## Pièce nécessaire pour terminer

Il faut la page 10 du fascicule de 2024 ou sa transcription intégrale, avec la consigne, les alinéas, la référence et les notes éventuelles. La relecture devra ensuite vérifier la couverture du passage, les temps, les référents et le registre, puis l’identité de la traduction dans le brut et le guidé.
