# Lot 51 — navigateur final (FEI, eduscol, education.gouv.fr)

- Lignes d'origine : 14 (extrait.tsv). Lignes rendues : 174.
- Fichier(s) du dépôt à mettre à jour : `docs/couverture-nationale/collecte-masse/lot-H.tsv` (12 lignes rendues), `docs/couverture-nationale/collecte-masse/lot-A.tsv` (3 lignes rendues), `docs/couverture-nationale/collecte-masse/lot-F.tsv` (159 lignes rendues).
- Identification : chaque ligne d'extrait.tsv est remplacée par la ou les lignes de rendu.tsv correspondantes (pièces juste après), sauf la ligne 1432 : deux pièces sont ajoutées au bloc Métropole existant, qui n'est pas réécrit. Colonne `lot` inchangée.
- Statuts (lignes d'origine, hors complément 1432) : trouve 11, absent 2.
- Ligne 1432 : 2 pièces hors Métropole ajoutées (parent inchangé, reste incomplet).
- Fichiers : 172 dans `fichiers/`, noms d'origine (non renommés ; rapports PsyEN <n>.pdf).

## Notes

Fichiers téléchargés en navigateur depuis les serveurs officiels (journal v3/nav/dl3/journal.tsv : 172 fichiers OK pour 12 lignes, 2 lignes absentes). Les URL officielles des fichiers education.gouv.fr ont été lues dans les métadonnées de téléchargement du navigateur (History / downloads_url_chains) et, pour la ligne 3057, recoupées avec les chemins /sites/default/files/document/ relevés sur la page (edu_raw.txt) : le journal avait concaténé à tort le chemin de la page et celui du fichier. Lignes 3056 et 3065 : pages officielles lues, aucun document du type demandé (rapports SAENES ; sujets IEN/IA-IPR). Ligne 1432 : seulement deux pièces hors Métropole (Arts plastiques 2021 Centres étrangers G1 ; Cinéma 2021 Amérique du Nord) ; le bloc Métropole déjà récupéré n'est pas réécrit. Ligne 1966 : ZIP officiel S2TMD 2021 (125 Mo). Quinze rapports PsyEN ont été rétablis sous leur nom d'origine <n>.pdf. Les lignes 3058-3065, dont le champ session vaut 2026, couvrent d'après l'épreuve les sessions 2015-2026 : les documents de cette plage publiés sur les pages officielles ont été retenus (completude partiel s'il manque des années).
