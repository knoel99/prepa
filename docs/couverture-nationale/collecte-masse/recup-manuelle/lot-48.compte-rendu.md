# Lot 48 — eduscol STI BTS (fiches sti.eduscol)

- Lignes d'origine : 5 (extrait.tsv). Lignes rendues : 59.
- Fichier(s) du dépôt à mettre à jour : `docs/couverture-nationale/collecte-masse/lot-B.tsv` (59 lignes rendues).
- Identification : chaque ligne d'extrait.tsv est remplacée par la ou les lignes de rendu.tsv correspondantes. Colonne `lot` inchangée.
- Statuts : trouve 55, absent 4.
- Fichiers : 55 dans `fichiers/`.

## Notes

Les cinq lignes pointaient vers eduscol.education.gouv.fr/sti/sujets-bts et bnseep.eduscol.education.fr. L'inventaire de sujets-bts ne contient que des fiches BTS (pas de PDF directs). Chaque fiche officielle a été ouverte, puis les sous-fiches qui y étaient liées, et les PDF/ZIP ont été téléchargés en curl depuis sti.eduscol.education.fr. Seule la ligne BTS (776) reçoit ces fichiers. Les lignes BP/BMA, baccalauréat professionnel, CAP et CS/MC sont en absent (la page ne publie pas ces diplômes). bnseep.eduscol.education.fr répond HTTP 503. Les « sujets 0 » et les sessions antérieures à 2015 ont été écartés (hors plage 2015-2026 de la ligne).
