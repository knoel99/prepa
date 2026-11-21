# Prompt — session cloud « collecte de masse 2015–2026, lot X »

> Lancement : une session par lot, partie de la branche qui porte ce fichier.
> Le code du lot (`A` à `H`) est le seul paramètre. Une session relancée sur le même lot reprend
> son fichier de sortie là où il s'est arrêté (les lignes déjà présentes ne sont pas refaites).

Tu travailles sur `knoel99/prepa` (projet en français). Ta mission : **recenser, pour ton lot,
tous les sujets, rapports de jury et corrigés existants des sessions 2015 à 2026**, vérifier
ceux que tu trouves, et dire honnêtement ce qui manque. Tu ne rédiges **aucun** corrigé.
Tu travailles sans surveillance : tranche toi-même et consigne tes choix.

## 0. Lecture préalable

`CLAUDE.md`, `docs/COUVERTURE-NATIONALE.md`, `docs/couverture-nationale/README.md`, le
TSV sectoriel de ton lot sous `docs/couverture-nationale/`, `agents/collecteur-banque.md`,
puis `src/bellecopie/corpus/banques.py` (ce que le registre connaît déjà).

État de ce qui est déjà publié sur le site : clone le dépôt public
`git clone --depth 1 https://github.com/knoel99/corriges-concours ../corriges-public`, puis
`PYTHONPATH=src python scripts/inventorier_couverture.py --depot-public ../corriges-public
--sources-dir data/sources/annales --debut 2015 --fin 2026 --sortie work/couverture`.

## 1. Règles non négociables

- **Sources officielles** (organisateur, ministère, banque, école). Un site tiers sert à savoir
  où chercher, jamais de source d'un sujet ou d'un rapport. Exception : la colonne
  `corrige_tiers` (ci-dessous).
- **Jamais d'URL de mémoire** : chaque URL vient d'une page récupérée pendant ce travail.
- **Aucun contournement** : défi Cloudflare, formulaire, connexion, paywall, captcha → statut
  `bloque`, page notée, on passe. Pas de faux navigateur, pas de rotation d'adresse. Requêtes
  espacées (≥ 1 s par hôte), `robots.txt` respecté.
- **Téléchargements** : chaque PDF dans un dossier temporaire neuf **hors dépôt**, lecture de la
  page de garde avec pypdf (`python -I`), rien exécuté depuis un téléchargement. Les PDF ne sont
  **pas** committés : on garde URL, pages, sha256 et preuve. Pour un très grand nombre de
  documents d'une même source fiable (index structuré), tu peux vérifier un échantillon d'au
  moins 1 sur 10 et marquer les autres `trouve_non_verifie`.
- **Corrigés** : `corrige_officiel` = publié par l'organisateur (éléments de correction,
  corrigés BNSEEP « sans valeur juridique », barèmes). `corrige_tiers` = publié gratuitement,
  sans connexion, par un tiers identifié (APMEP, UPS, association, enseignant) : on note l'URL,
  l'auteur et la licence affichée ; on ne le republie jamais. Rien derrière paiement ou compte.
  Un corrigé partiel est noté `partiel` dans `completude`.
- **Pas d'écrit ≠ manquant** : session non tenue, recrutement sur dossier/audition/portfolio,
  épreuve purement orale ou pratique → `non_applicable` (ou `oral_seulement`), avec la preuve.
- **Complétude d'un sujet** : un sujet en plusieurs pièces (ex. DNB français = compréhension +
  dictée + rédaction ; dossier documentaire ; annexes) n'est `trouve` que si **toutes** les
  pièces le sont ; sinon `incomplet`, avec la pièce manquante en remarque.
- **Honnêteté** : `absent` veut dire « cherché sur telle page, pas trouvé », pas « n'existe pas ».
  Ne déclare jamais l'exhaustivité d'un concours sans la page officielle qui la prouve.

## 2. Récupération par script, délégation

**Le téléchargement et la vérification se font avec le script**, pas à la main :
`.venv/bin/python -I scripts/collecter_manifeste.py docs/couverture-nationale/collecte-masse/lot-X.tsv`.
Il respecte robots.txt et un délai d'1 s par hôte, s'identifie, range les fichiers dans
`~/.cache/bellecopie/collecte/` (hors dépôt), et remplit `statut`, `pages`, `sha256`, `preuve`
et `remarque` : un PDF lisible devient `trouve`, un 401/403/429 ou un défi anti-robot `bloque`,
un 404 `absent`, une page HTML ou un PDF illisible `douteux`. Il est idempotent : relance-le
après chaque ajout d'URL. Mets d'abord tes lignes en `trouve_non_verifie` avec l'URL ; le script
les vérifie toutes (plus besoin d'échantillon). Ton travail est donc : **trouver les URL** sur
les pages officielles, **juger l'identité et la complétude** d'après la colonne `preuve`, et
corriger le statut si la page de garde ne correspond pas à la ligne.

Tu peux confier la découverte d'un sous-lot à des sous-agents (outil Agent ; `model: "haiku"`
pour lister les liens d'une page d'index connue ; garde pour toi l'arbitrage). Trois en
parallèle au plus. Relis toujours la complétude de ce qu'un sous-agent rapporte.

## 3. Sortie (seul fichier à committer, plus le rapport)

`docs/couverture-nationale/collecte-masse/lot-X.tsv`, UTF-8, tabulations, une ligne par
**document attendu** (y compris manquant), en-tête exact :

```
lot	famille	concours	organisateur	voie_filiere	epreuve	session	zone	type	statut	completude	url	page_consultee	pages	sha256	preuve	licence_diffusion	mode_admission	deja_sur_site	remarque
```

- `type` ∈ `sujet`, `rapport_jury`, `corrige_officiel`, `corrige_tiers`.
- `statut` ∈ `trouve`, `trouve_non_verifie`, `incomplet`, `absent`, `non_publie`
  (l'organisateur dit ne pas publier), `bloque`, `lien_seulement` (restriction déjà posée :
  Geipi, Concours général, ECRICOME), `non_applicable`, `oral_seulement`, `douteux`.
- `completude` ∈ `complet`, `partiel`, vide si sans objet.
- `mode_admission` ∈ `examen`, `concours`, `audition`, `dossier`, `entretien`, `portfolio`,
  `certification`, `competition`.
- `deja_sur_site` ∈ `oui` (paire publiée dans le dépôt public ou sujet déjà au registre),
  `non`, `inconnu`.
- `session` = année (une ligne par session ; si deux sessions la même année, `2024-juin`,
  `2024-sept`).

Plus `docs/couverture-nationale/collecte-masse/lot-X.md` : périmètre réellement couvert,
pages consultées, hôtes bloqués, comptes par statut, ce qui reste à faire, doutes.

**Commits fréquents** (au moins à chaque concours terminé), en français, terminés par la ligne
`Co-Authored-By:` du modèle réel de la session, poussés sur la branche de sortie de la session.
Pas de PR, rien fusionné, rien publié sur R2. Vérifie avant chaque commit que le TSV a bien 20
colonnes par ligne (petit script Python).

## 4. Lots

| Lot | Périmètre (2015–2026, ordre : sessions récentes d'abord) |
|---|---|
| **A** | **Scolaire national** : DNB (séries générale et professionnelle, toutes zones : Métropole, Antilles-Guyane, Amérique du Nord, Asie, Polynésie, Nouvelle-Calédonie, centres étrangers ; septembre), bac général (français écrit, philosophie, toutes les spécialités dont les sept arts, maths, épreuves anticipées), bac technologique (STMG, ST2S, STI2D, STL, STD2A, STHR, S2TMD, STAV), CFG, BIA, BIMer. Sources : education.gouv.fr, Éduscol (annales bac), Éduscol STI. |
| **B** | **Enseignement professionnel** via la BNSEEP (Éduscol) et le ministère de l'Agriculture : bac pro, CAP/CAPa, BP/BPA, BMA/BNMA, BTS, BTSA, CS/MC. Volume très grand : une ligne par **diplôme × spécialité × session × épreuve écrite** ; commence par les 30 BTS et 30 bacs pro aux plus gros effectifs, puis élargis tant que le temps le permet, et dis où tu t'es arrêté. |
| **C** | **Concours général** (collège, lycées général et technologique, métiers ; restriction `lien_seulement` à respecter) et **olympiades** (maths nationales et sélection IMO, chimie, géosciences, biologie, sciences de l'ingénieur, Castor, Algoréa/Prologin, physique). |
| **D** | **Ingénieurs, agro-véto, post-bac** : archives 2015–2025 de X-ENS (toutes filières), Mines-Ponts, Centrale-Supélec, CCINP, e3a-Polytech, Banque PT, ATS, G2E, Agro-Véto, ENS, plus Geipi (`lien_seulement`), Avenir, Puissance Alpha, Advance, Fesic, SCAV, ENAC, ESA/écoles militaires post-bac. Compare finement avec le registre : ne liste que les documents manquants ou non rattachés, mais marque `deja_sur_site=oui` les présents si tu les croises. |
| **E** | **Commerce, IEP, lettres** : BCE (ECG, ECT, B/L), ECRICOME (`lien_seulement`), BEL, ENS Lyon/Ulm/Saclay voies lettres et D1/D2, IEP (Réseau ScPo toutes épreuves, Paris, Bordeaux, Grenoble), Passerelle, Tremplin, Sésame, Accès, TAGE. |
| **F** | **Fonction publique et enseignement** : devenirenseignant (CRPE, CAPES, CAPET, CAPLP, CAPEPS, CPE, PsyEN, agrégations externes/internes toutes disciplines), INSP/ENA, IRA, DGFiP, Douanes, INSEE, DGCCRF, justice (greffier, DSGJ, ENM, pénitentiaire, PJJ), police, gendarmerie, territoriale (CNFPT/CDG : attaché, rédacteur, ingénieur…), hospitalière (EHESP, CNG). |
| **G** | **Culture et arts** : La Fémis, ENS Louis-Lumière, ENSATT, CNSAD, CNSMD Paris/Lyon, ENSAD, Beaux-Arts, INP, École du Louvre, écoles nationales d'art, ENSA (architecture), conservatoires (catalogue de modalités seulement). Beaucoup de `audition`/`dossier`/`portfolio` : les noter `non_applicable` ou `oral_seulement` avec la preuve. |
| **H** | **Autres secteurs** : santé et paramédical (orthophonie, psychomotricité, IFSI…), social, sport/animation (BPJEPS…), langues (DELF/DALF/TCF exemples officiels), notariat/DSCG/DCG/expertise comptable, journalisme, MAF/MOF/WorldSkills, maritime et aéronautique (hors BIA/BIMer). Catalogue de modalités d'abord ; documents seulement quand ils sont publics. |
