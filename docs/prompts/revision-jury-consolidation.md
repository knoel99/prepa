> **Terminé le 2026-11-11** : lots consolidés, publiés sur R2, branches archivées en tags
> `archive/revision-jury-2026-lot-NN` et `archive/donnees/revision-jury-2026`. Pour rejouer ce
> prompt, recréer d'abord les branches depuis ces tags.

# Prompt — session cloud « révision jury 2026 : consolidation »

Tu travailles sur le dépôt `knoel99/prepa`. Dix sessions ont révisé les corrigés 2026 avec les
rapports de jury (`docs/prompts/revision-jury-lot.md`), chacune sur une branche
`revision-jury-2026-lot-NN` issue de la branche de données `donnees/revision-jury-2026`. Ta
mission : **réunir les dix lots sur la branche de données, régénérer les `.tex` et `.pdf`, tout
vérifier**. Tu travailles sans surveillance. Tu n'ouvres pas de PR et ne fusionnes rien vers
`master`.

## 1. Attendre que les lots soient finis

```bash
git fetch origin
for n in 01 02 03 04 05 06 07 08 09 10; do
  git ls-tree --name-only "origin/revision-jury-2026-lot-$n" -- \
    "data/generated/corriges/BILAN-REVISION-LOT-$n.md" 2>/dev/null | grep -q . \
    && echo "lot $n : terminé" || echo "lot $n : en cours"
done
```

Si un lot n'est pas terminé, consolide quand même les lots finis, puis note les lots manquants
dans le bilan. Une session relancée plus tard reprendra les lots restants.

## 2. Réunir les lots

```bash
git checkout -B donnees/revision-jury-2026 origin/donnees/revision-jury-2026
for n in <lots terminés>; do
  git merge --no-edit "origin/revision-jury-2026-lot-$n"
done
```

Les lots touchent des slugs disjoints : un conflit est une anomalie. Dans ce cas, garde la
version du lot qui porte le slug dans `MANIFESTE-REVISION-2026.tsv` et note-le dans le bilan.

## 3. Régénérer LaTeX et PDF

```bash
sudo apt-get update && sudo apt-get install -y pandoc texlive-luatex texlive-latex-extra \
  texlive-fonts-recommended texlive-lang-french fonts-lmodern
pip install -e '.[dev]'
bellecopie exporter-corriges --pdf --bilan data/generated/corriges/BILAN-PDF-REVISION.md
python3 scripts/verifier_corriges.py
pytest tests/engine/test_sans_marque.py
```

Pour chaque échec d'export, lis le journal, corrige le **Markdown** (jamais le `.tex` à la main)
dans le respect de `docs/CORRIGES.md`, puis relance l'export du slug (`--slug`).

## 4. Bilan et envoi

Écris `data/generated/corriges/BILAN-REVISION-2026.md` :
- par lot : épreuves révisées, corrections de fond, citations 2026, alertes de densité restantes ;
- le total des alertes de densité avant/après
  (`python3 scripts/verifier_corriges.py | grep -c 'formules en ligne\|relations sur une ligne'`) ;
- les exports en échec ;
- les incertitudes signalées par les lots, à relire par un humain.

```bash
git add -f data/generated/corriges/
git commit -m "Données : corrigés 2026 révisés avec les rapports de jury, LaTeX et PDF"
git push origin donnees/revision-jury-2026
```

Ne lance pas la publication sur R2 : elle est lancée ensuite, après lecture du bilan
(`gh workflow run publication-r2.yml -f branche=donnees/revision-jury-2026 -f type=corriges`).
