# Plan d'extension des banques de concours

Relevé du 2026-11-12 (état du code : `src/bellecopie/corpus/banques.py`, `corpus/millesime.py`,
`data/sources/programmes/`). Ce document fait trois choses :

1. il liste ce qui manque encore aux **écoles d'ingénieurs** ;
2. il donne un plan pour les **écoles de commerce** ;
3. il donne un plan pour les **autres concours français**.

Les URL et calendriers cités sont **à vérifier sur le site de chaque banque** avant ingestion,
comme cela a été fait pour 2026 (page de garde contrôlée). Aucun document n'est réhébergé :
on garde le lien vers la banque (cf. `ingest_annales`).

## 0. Grille de priorité

Le moteur rend le meilleur service quand trois pièces existent pour la même épreuve :

| Critère | Pourquoi |
|---|---|
| **Sujet public** en PDF stable | entrée du modèle, lien vers la banque |
| **Rapport de jury** de la même épreuve | niveau `jury`, seul palier qui produit un *corrigé* |
| **Programme officiel** (BO, arrêté) | bornage des outils, niveau `programme` |
| Épreuve **vérifiable** (calcul, preuve) | relecture et barème `docs/BAREME.md` applicables tels quels |
| Audience et droits de diffusion | site gratuit, mais les sujets restent la propriété des banques |

Une épreuve « dissertation » (culture générale, ESH, note de synthèse) reste générable, mais
elle demande une grille de notation propre et un format de corrigé différent (§ 2.4).

## 1. Écoles d'ingénieurs : ce qui manque

### 1.1 État actuel

- **X / X-ENS** : 12 épreuves 2026 (MP, MPI, PC, tronc commun Info B) ; Maths A et Maths B
  sur 2010–2026 ; **5 épreuves X-ENS PSI 2026** (lot L1, sujets publiés par les ENS, sans
  rapport à ce jour).
- **145 épreuves externes** : Mines-Ponts (MP, MPI, PC, PSI), Centrale-Supélec (MP, MPI, PC,
  PSI, TSI), CCINP (MP, MPI, PC, PSI, TPC, TSI), e3a-Polytech (maths et physique-chimie
  propres), Banque PT, ATS, G2E, Agro-Véto (BCPST, TB). Écoles de commerce : voir § 2.2.
- **ENS** (lot L1, 2026) : 5 épreuves propres (Maths C et Info fondamentale MP-MPI, Maths D MP,
  Physique C et Chimie B PC) et 5 du concours ENS BCPST (maths, physique, chimie, biologie,
  sciences de la Terre). Sujets seulement : aucun rapport écrit 2026 publié au 2026-11-12.
- Hors X, les banques ne couvrent que la session 2026, sauf **Mines-Ponts 2015–2025**,
  **Centrale-Supélec 2017–2025** et **CCINP 2015–2025** (lot L2, `corpus/banques_donnees/`).

### 1.2 Défaut à corriger d'abord : programmes absents

`data/sources/programmes/` ne contient que les programmes MPSI/MP, MP2I/MPI, PC (et PCSI
maths). `programme_pour_annee` se replie donc sur le programme **MP** pour d'autres filières,
ce que le module lui-même qualifie de contresens. Relevé :

| Appel | Programmes injectés |
|---|---|
| PSI, Physique-chimie | MPSI + **MP** physique |
| PSI, Maths | PCSI + **MP** maths |
| PT, Maths | MPSI + **MP** maths |
| TSI, Maths | MPSI + **MP** maths |
| PC, Physique | **MPSI** + PC physique (PCSI physique absent) |
| MP, Chimie | programme de physique MP (pas de partie chimie isolée) |
| ECG, Maths approfondies | MPSI + **MP** maths |
| PSI / PT, Sciences industrielles | aucun |

Les copies 2026 de ces filières, au niveau `programme`, ont donc pu recevoir le mauvais
programme. Actions :

1. Ajouter les programmes 2021 manquants : PCSI (physique, chimie, SI), PSI (maths,
   physique-chimie, SI, info), PTSI/PT (maths, physique-chimie, SI), TSI (1re et 2e année),
   TPC, SI MPSI/MP (option), info tronc commun MPSI/PCSI.
2. Ajouter BCPST (maths-info, physique-chimie, SVT), TB (biotechnologies, maths, physique-chimie),
   ATS (programme de l'arrêté ATS), puis retirer ces filières de `_FILIERES_SANS_PROGRAMME`.
3. Rendre le repli explicite : **lever** (ou renvoyer `[]` avec un avertissement) quand le
   programme de la filière manque, au lieu de servir celui de MP. Test : une filière sans
   programme ne reçoit jamais un fichier `programme_mp*`.
4. Régénérer au niveau `programme` les copies 2026 touchées (PSI, PT, TSI, ECG, chimie MP).

### 1.3 Épreuves et banques absentes

| Priorité | Manque | Remarque |
|:-:|---|---|
| ~~P1~~ | **X-ENS PSI** — *fait (L1, 2026-11-12)* : Maths PSI, Modélisation, Physique PSI, SI, Physique U | l'X ne publie aucun écrit PSI ; sujets sur ens.psl.eu et ens-paris-saclay.fr ; Info B (XSR) = sujet commun MP-PC-PSI ; rapports 2026 non publiés |
| ~~P1~~ | **Épreuves propres aux ENS** — *fait pour 2026 (L1)* : Maths C, Maths D, Info fondamentale, Physique C, Chimie B | sujets sur ens.psl.eu ; rapports 2026 non publiés ; lien du sujet de Maths PC cassé sur la page ENS-PSL |
| ~~P1~~ | **Concours ENS BCPST** — *fait pour 2026 (L1)* : maths, physique, chimie, biologie, sciences de la Terre | sujets sur ens.psl.eu et banques-ecoles.fr ; rapports 2026 non publiés |
| P1 | **ENS Paris-Saclay PSI/PT** (SI, « Concours Saclay ») | PSI : SI (XSR) et Physique (XSR) repris en X-ENS PSI (L1) ; PT : pas d'annales sur le site de Saclay, les écrits PT relèvent de la Banque PT |
| P1 | **Annales hors X avant 2026** (2015–2025) — *Mines-Ponts fait (L2) : 249 épreuves 2015–2025, rapport commun 2021–2025 ; Centrale-Supélec fait : 223 épreuves 2017–2025, rapport par filière ; CCINP fait : 282 épreuves 2015–2025, 198 rapports par épreuve* | sans elles, le niveau `annales` est vide hors X ; Mines-Ponts : sujets en archive `.zip` annuelle seulement, aucun rapport écrit publié avant 2021 ; Centrale-Supélec : rien avant 2017, 2017 en MP seulement ; CCINP : aucun rapport 2020–2021, 2020 réduit à TPC/TSI/communes |
| P2 | **Rapports 2026 encore absents** : Centrale-Supélec (28 épreuves), CCINP TPC (5) et TSI (Physique-chimie, SI), G2E (6), ENS (10), X-ENS PSI (5), Génie civil ATS | veille du 2026-11-13 (chantier D) : aucun n'a paru ; détail daté par épreuve dans `docs/rapports-2026.tsv`. Centrale (un rapport par filière) et G2E (rapport global) publieront des rapports communs ; la TPC CCINP n'a jamais publié de rapport écrit. À relever à leur parution (G2E a déposé ses rapports 2024 et 2025 à la mi-novembre) |
| P2 | **Agro-Véto voies B (licence) et C (BTS/BUT)**, concours ENV | écrits + rapports publiés |
| P2 | **ENSAE / ENSAI** (voie ECG, voie économie) | pont avec les écoles de commerce |
| P3 | **Post-bac** : Geipi Polytech, Puissance Alpha, Avenir, Advance | surtout des QCM, peu ou pas de rapport, programme = lycée |
| P3 | **Admissions parallèles** (Avenir+, e3a sur titre) | dossiers et oraux, peu d'écrits publics |

Sont couverts indirectement, sans écrit propre : Mines-Télécom (écrits CCINP), écoles
militaires (navale, air : CCMP ou CCINP), INSA (dossier), CASTing (dossier).

### 1.4 Dette technique liée

- Le rapport Mines-Ponts 2026 dépasse 100 pages : automatiser l'extraction de la section de
  chaque épreuve (déjà fait à la main pour 2026, cf. `docs/rapports-2026.tsv`).
- ~~`banques.py` est un fichier de 700 lignes à la main~~ — *fait (L2)* : les sessions
  ajoutées vivent dans un fichier de données par banque et par année,
  `corpus/banques_donnees/<banque>_<annee>.py`, chacun exposant `EPREUVES` ; `banques.py` les
  agrège (`_epreuves_des_fichiers`, découverte `pkgutil` triée par nom, modules `_…` = assistants)
  et garde les listes 2026 historiques. Reste à faire : la vérification HTTP (`HEAD`) en CI
  hebdomadaire.
- Mines-Ponts 2015–2025 : sujets publiés **seulement en archive `.zip`** annuelle (11 à 80 Mo) ;
  l'URL du registre vise le membre (`…/2024.zip#2024/Maths/Maths-MP-1.pdf`, imbrication
  `a.zip#b.zip#c.pdf` pour la SI 2019), que `corpus.download` extrait en ne téléchargeant
  l'archive qu'une fois. Le lien du site pointe donc vers l'archive entière.
- Rapports Mines-Ponts 2021–2025 : un document commun par session (110 à 149 pages) ; les pages
  de section sont notées dans chaque `mines_<annee>.py`, le découpage (`rapports_communs.py`)
  reste à étendre à ces sessions avant tout niveau `annales` ou `jury` sur Mines-Ponts : sinon
  chaque annale antérieure injecte le rapport entier, au-delà des 100 pages de l'API PDF.
- Même limite pour Centrale-Supélec : le rapport est un document par filière (55 à 162 pages)
  rattaché à chaque épreuve de la filière ; à découper avant un niveau `annales` ou `jury`.

## 2. Écoles de commerce

### 2.1 Paysage

| Voie | Banque | Écrits | Rapports | Adéquation |
|---|---|---|---|:-:|
| Prépa **ECG** (maths approfondies ou appliquées) | **BCE** (concours-bce.com) | maths, ESH, HGGMC, culture générale, synthèse, management | oui, par épreuve, après correction | **haute** |
| Prépa **ECG / ECT** | **ECRICOME Prépa** (Neoma, KEDGE, Rennes SB, Montpellier BS, EM Strasbourg) | maths, ESH, HGGMC, CG, éco-droit, management | oui : un PDF par épreuve avec sujet, corrigé, barème et rapport (`ecricome.org/wp-content/uploads/<année>/…/ANNALES-PREPA_<année>-<épreuve>.pdf`) | **haute** |
| Prépa ECG/ECT, langues | **ELVi** (emlyon, ESCP, ESSEC, HEC ; commun BCE et ECRICOME) | LVA, LVB | grilles de critères publiées | moyenne (pas de programme) |
| Prépa **ECT** | BCE, ECRICOME | maths ECT, éco-droit, management | oui | haute |
| Prépa **B/L** | BEL (ENS) puis BCE | maths, sciences sociales | rapports ENS | moyenne |
| Admissions parallèles | Passerelle, Tremplin (ECRICOME), Ambitions+, Atout+ | synthèse, langues, + TAGE MAGE / Score IAE-Message | partiels | faible à moyenne |
| Post-bac | SESAME, ACCÈS, ECRICOME Bachelor | QCM, tests en ligne | non | faible |
| Tests standardisés | TAGE MAGE, GMAT, Score IAE-Message | propriétaires, non publics | non | hors périmètre |

### 2.2 Mise en conformité de l'existant — *fait (L3, 2026-11-13)*

Les 9 épreuves « HEC » 2025 étaient des épreuves de la **banque BCE** conçues par une ou
plusieurs écoles. Fait :

- `concours = "BCE"`, école conceptrice dans la matière (« Maths approfondies (ESSEC-HEC) ») ;
  le management (HEC Paris) est une épreuve de la voie technologique : filière **ECT**. Les
  anciens slugs `hec_ecg_…` redirigent en 308 (`apps/web/src/lib/redirections.ts`) et l'API
  résout l'ancien slug par l'alias `ALIAS_IDENTITE` (`catalog/alias_identite.py`) : les objets
  R2 `annales/hec/ecg/…` nourrissent la fiche BCE, l'ancienne fiche HEC reste en base, vidée
  (même règle « 0 delete » que les alias X / X-ENS) ;
- listes par fichier de données (`src/bellecopie/corpus/banques_donnees/`) :

| Fichier | Épreuves | Sujets | Rapports | Absents au 2026-11-13 |
|---|:-:|:-:|:-:|---|
| `bce_2025.py` | 24 (15 ECG, 9 ECT, synthèse commune) | 24 | 23 | rapport Management (INSEEC) |
| `bce_2026.py` | 24 | 24 | 21 | rapports HGGMC (ESCP), Économie-droit (SCBS), CG (Excelia) : non parus |
| `ecricome_2025.py` | 9 (5 ECG, 3 ECT, CG commune) | 9 | 8 | sujet seul de CG (le lien pointe les annales, qui le contiennent), annales du résumé |
| `ecricome_2026.py` | 9 | 9 | 9 | — |

  ECRICOME est **lien seulement** (`EpreuveExterne.lien_seulement`) : rien n'est téléchargé
  (`telechargements()` vide) et `benchmark.levels.composer` refuse ces épreuves. Le « rapport »
  pointé est le PDF d'annales (sujet + corrigé officiel + barème + rapport) : la génération
  (lot L3 maths, chantier suivant) doit d'abord en extraire sujet et rapport
  (`decoupeur-rapport`), sans jamais injecter le corrigé officiel.
- Langues ELVi (épreuves BCE 75/76, ECRICOME LV) : non reprises. Un sujet couvre plusieurs
  langues et les rapports sont publiés langue par langue (lot L7).

### 2.3 Étapes

1. **Programmes** — *fait* : programmes ECG / ECT 2021 sous `data/sources/programmes/`,
   filières `ecg` et `ect` dans `millesime._FILIERE_NIVEAUX`, `catalog/filieres.py` et
   `lib/filieres.ts`, codes matière `esh`, `hggmc`, `management`, `eco-droit` (BO « 1re et 2de
   années » en un seul document, `_DOCUMENT_DEUX_ANNEES`). Culture générale, synthèse et
   résumé de texte : aucun document injecté (liste vide assumée) tant que le texte du thème
   annuel n'est pas déposé.
2. **Maths ECG d'abord** (BCE + ECRICOME, 2015–2026) : même chaîne que les maths CPGE, grille
   `BAREME.md` réutilisable avec un calibrage sur les rapports BCE/ECRICOME.
3. **ECRICOME** (listes 2025 et 2026 faites, lien seulement). Le PDF d'annales contient
   sujet, corrigé officiel et rapport ; il faut le **découper** (pages sujet / rapport) avant de
   l'injecter, et ne jamais injecter le corrigé officiel au modèle (sinon la copie n'est plus une
   production de l'IA-candidate). Mention de propriété ECRICOME : lien vers la banque uniquement,
   pas de rediffusion.
4. **Épreuves rédactionnelles** (ESH, HGGMC, CG, synthèse) : voir § 2.4.
5. **Langues ELVi** : catalogue (lien vers le sujet) sans génération dans un premier temps.
6. **Admissions parallèles et post-bac** : catalogue seulement, sans génération, tant
   qu'aucun rapport n'est publié.

### 2.4 Ce que demande une épreuve de dissertation

- **Barème** : grille propre (problématique, plan, références, exemples, expression), dérivée
  des rapports BCE/ECRICOME, dans un `docs/BAREME-DISSERTATION.md` et une variante de
  `benchmark/grader.py`.
- **Corrigé** : le corrigé guidé actuel (indications, solution, méthode, pièges) suppose des
  questions numérotées. Pour une dissertation : analyse du sujet, problématique, plan détaillé,
  références mobilisables, pièges relevés par le jury. Soit une nouvelle nature
  `corrige_plan`, soit un gabarit alternatif de `corrige_guide` (`docs/CORRIGES.md`).
- **Prompt public** (`generation.prompt_public`) : variante sans numérotation de questions.
- **Note de synthèse** : le dossier documentaire fait partie du sujet ; il entre en entier.

## 3. Autres concours en France

Classés par adéquation au moteur, du plus prometteur au moins prometteur.

| Rang | Famille | Exemples | Sujet | Rapport | Programme | Remarque |
|:-:|---|---|:-:|:-:|:-:|---|
| 1 | **Concours de l'enseignement** | agrégation externe (maths, physique-chimie, SII, SES…), CAPES, CAPET, CAPLP, CRPE | oui (devenirenseignant.gouv.fr) | **oui, très détaillés** | oui (BO, programme du concours) | depuis 2026, CAPES et CRPE externes passent à bac+3, avec deux formats en parallèle jusqu'en 2028 : tracer le format dans le catalogue |
| 2 | **ENS littéraires et économiques** | BEL (A/L, B/L), ENS Paris-Saclay D1/D2, ENS Rennes | oui | oui | thèmes annuels | B/L : maths et sciences sociales vérifiables |
| 3 | **Concours général des lycées** | maths, physique-chimie, SES… | oui (Eduscol) | oui | programmes du lycée | petit volume, très bonne qualité |
| 4 | **Haute fonction publique** | INSP (ex-ENA), INET, IRA, ENM (magistrature), commissaire, attaché | oui | oui, souvent riches | arrêtés d'épreuves | dissertation et note de synthèse (§ 2.4) |
| 5 | **Instituts d'études politiques** | concours commun du Réseau ScPo, IEP non membres | oui | partiel | thèmes annuels | dissertation ; Sciences Po Paris recrute sur dossier |
| 6 | **Examens comptables** | DCG, DSCG, DEC | oui | corrigés indicatifs, rapports partiels | oui (référentiels) | exercices chiffrés, bonne vérifiabilité |
| 7 | **Examens nationaux** | bac (spécialités), BTS | oui | non (pas de rapport national) | oui | volume énorme mais pas de niveau `jury` |
| 8 | **Olympiades** | olympiades de maths, de physique | oui | solutions, pas de rapport | non | bonus pour les sujets d'exercice |
| — | Hors périmètre | études de santé (PASS/LAS locaux, EDN non publiques), écoles d'art et d'architecture, journalisme, IFSI | — | — | — | dossier, oral ou sujets non publics |

## 4. Feuille de route proposée

| Lot | Contenu | Prérequis |
|---|---|---|
| **L0** | Programmes CPGE manquants (§ 1.2), repli MP supprimé, régénération des copies touchées | — |
| **L1** | X-ENS PSI, ENS (MP, PC, BCPST, Saclay PSI/PT), rapports 2026 restants — *sujets 2026 au registre le 2026-11-12 (15 épreuves) ; rapports ENS et X-ENS PSI à relever à leur parution* | L0 |
| **L2** | Annales 2015–2025 des banques ingénieurs (Mines-Ponts, Centrale, CCINP d'abord), données par fichier | L0 |
| **L3** | BCE + ECRICOME **maths** ECG/ECT 2015–2026, renommage HEC → BCE — *renommage et registres 2025-2026 faits (2026-11-13) ; corrigés maths et sessions 2015-2024 à suivre* | programmes ECG |
| **L4** | Format « dissertation » (barème, corrigé, prompt public) puis ESH, HGGMC, CG, synthèse | L3 |
| **L5** | Agrégation et CAPES (maths, physique-chimie) | L0, réutilise la chaîne maths |
| **L6** | BEL, Concours général, puis haute fonction publique et IEP | L4 |
| **L7** | Catalogue seul (sans génération) : langues ELVi, post-bac, admissions parallèles | — |

Côté site, chaque nouvelle banque demande : un libellé dans `apps/web/src/lib/banques.ts`, les
filières dans `apps/api/catalog/filieres.py` et `apps/web/src/lib/filieres.ts`, et pour les
familles hors CPGE un filtre de premier niveau (« Ingénieurs », « Commerce », « Enseignement »,
« Fonction publique ») avant le filtre de banque.

## 5. Sous-agents de collecte et de relecture

Les tâches récurrentes de ce plan ont chacune une fiche neutre dans `agents/`, utilisable par
n'importe quel agent (Claude Code, Cursor, Codex, Grok, Gemini…) ; `agents/README.md` donne la
correspondance entre palier et modèle pour chaque fournisseur. Les sous-agents Claude Code de
`.claude/agents/` en sont générés par `scripts/generer_agents.py`, et `pytest` vérifie qu'ils sont
à jour. Aucun rôle ne modifie le code : ils rendent des tableaux TSV et des entrées à coller, que
l'agent principal relit avant le commit (seul `chercheur-programmes` dépose des PDF sous
`data/sources/programmes/`).

| Fiche | Palier (Claude) | Effort | Rôle |
|---|---|---|---|
| `collecteur-banque` | medium (Sonnet) | high | relever les sujets et rapports d'une banque pour une session, page de garde contrôlée |
| `classeur-pdf` | small (Haiku) | low | classer en lot des PDF déjà listés par un script |
| `verificateur-sources` | small (Haiku) | low | contrôler que les URL déclarées répondent et pointent vers le bon document |
| `decoupeur-rapport` | medium (Sonnet) | medium | repérer les pages de chaque épreuve dans un rapport commun ou un PDF ECRICOME |
| `chercheur-programmes` | medium (Sonnet) | medium | trouver et déposer les programmes officiels manquants (lot L0) |
| `relecteur-corrige` | large (Opus) | high | relire une copie ou un corrigé contre sujet, rapport et programme |

Règle commune : aucune URL n'est écrite de mémoire, et rien de ce qui est téléchargé n'est
exécuté.
