# Documents fichiers — disque local et Cloudflare R2

Contrat de lecture V1 pour les PDF et Markdown **hors base**. La fiche donne
l'URL de la banque (`sujet_url` / `rapport_url`). Le Markdown des copies
publiées en base reste dans `GeneratedCopy.contenu`.

Les drapeaux `has_sujet_markdown`, `has_rapport_markdown`, `has_sujet_pdf`,
`has_rapport_pdf`, `has_copie_markdown` et `has_copie_pdf` décrivent les clés
de ce store (un inventaire par préfixe, mis en cache 60 s — pas un HEAD par
épreuve). S'il n'y a aucune copie publiée en base, un fichier
`copies/<slug>.*` fait passer `nb_copies` à 1. La page d'épreuve s'en sert
pour afficher le Markdown et lier le PDF, sans inventer un fichier absent.
Le lien vers la banque reste.

Ce service **sert le contenu** d'un arbre de fichiers identifié par une clé
stable (chemin relatif). Il ne stocke pas de blob PDF en base. Le modèle
`Document` a été retiré (migration `0004`) : on ne le réintroduit pas.

## Aperçus des sujets

Le workflow manuel `publication-sujets.yml` lit les lots vérifiés de
`data/publication-sujets/`. Un lot associe chaque PDF à ses fiches, sa source,
son empreinte SHA-256, ses conditions de réutilisation et, le cas échéant, la
page entière à mettre en aperçu. Le PDF et sa provenance vont dans le bucket
privé `annales-sources-privees`. Le WebP va dans le bucket du catalogue, sous
`apercus/sujets/<slug>.webp`. Le workflow relit les objets déposés pour vérifier
leur empreinte.

`sync_catalog_from_r2` remplit le drapeau `presence.apercu_sujet` transmis par
l’instantané. Le front charge l’image à la demande via
`/api/catalog/documents/apercus/sujets/<slug>.webp`. Réexécuter la
synchronisation du catalogue après la publication du lot.

### Préparer les vignettes du catalogue en série

Exporter depuis une base contenant les fiches à traiter, puis lancer le script
depuis la racine du dépôt. En développement, `manage.py ingest_annales` met
la base locale au niveau du registre. Le rendu requiert `PyMuPDF` et `Pillow`.

```sh
mkdir -p /tmp/vignettes
DJANGO_DEBUG=true .venv/bin/python apps/api/manage.py exporter_inventaire_vignettes \
  > /tmp/vignettes/catalogue.json
.venv/bin/python scripts/preparer_vignettes.py --catalogue /tmp/vignettes/catalogue.json \
  --sortie /tmp/vignettes/sortie --cache /tmp/vignettes/cache
```

Le script rapproche chaque fiche des lots approuvés. Il vérifie l’empreinte du
PDF, produit les WebP localement, puis écrit `inventaire.tsv`, `bilan.json` et
`lot-a-publier.json`. Le TSV indique les sources ou autorisations à vérifier,
les fiches sans sujet et les erreurs par fiche. Les lots approuvés visant des
slugs absents de la base sont signalés dans le bilan. Passer `--reconstruire`
pour recréer les images déjà référencées par la base, ou retirer `--cache`
pour établir un inventaire sans lancer de téléchargement.

Pour traiter une nouvelle décision approuvée, passer `--decisions` avec un
fichier JSON contenant une liste de notices. Chaque notice indique `slugs`,
`attribution`, `page_apercu` et `licence` (URL HTTPS) ou `autorisation`
(référence de l’accord). Ajouter `source` si l’URL du PDF n’est pas directement
référencée sur la fiche, et `cadre` si l’accord permet de cadrer l’image.
Le script relève l’empreinte et le nombre de pages des nouvelles sources.
Le lot obtenu reste local jusqu’à sa relecture et au lancement du workflow de
publication. Il prépare les vignettes seules (`archiver: false`).

Lorsque aucun aperçu du sujet n’est prêt, ajouter le dépôt des corrigés et
les choix de figures validés. Le script sélectionne automatiquement un SVG
déclaré et cité quand il est le seul candidat. Pour une épreuve commune, il
réutilise le corrigé sur les fiches de chaque filière et privilégie un corrigé
propre à la fiche s’il existe.

```sh
.venv/bin/python scripts/preparer_vignettes.py --catalogue /tmp/vignettes/catalogue.json \
  --sortie /tmp/vignettes/sortie --cache /tmp/vignettes/cache \
  --corriges ../corriges-concours --choix-corriges data/choix-vignettes-corriges.json
.venv/bin/python scripts/injecter_vignettes_corriges.py /tmp/vignettes/sortie \
  --documents /tmp/vignettes/documents
```

Le fichier des choix permet de désigner une figure existante, un bloc de
diagramme en texte dans le corrigé ou un cadre sur un PDF du corrigé. Les quatre
coordonnées de `cadre` sont des fractions entre 0 et 1. Par exemple :

```json
{
  "x-ens_psi_modelisation_2026": {
    "fichier": "figures/q33-pas-electromecanique.svg",
    "cadre": [0.02, 0.26, 0.97, 0.86]
  },
  "ccinp_mpi_informatique_2024": {
    "fichier": "guide.md",
    "bloc": "Insertion de 5      Insertion de 1"
  }
}
```

Ajouter `--choisir-schemas` pour traiter en série les corrigés qui citent
plusieurs figures. Le choix privilégie les schémas de synthèse et les figures
communes au brut et au guidé. Les choix explicites restent prioritaires. Le
lot indique quand la sélection a été automatique. Inkscape sert de repli
pour les SVG dont le premier rendu est vide, notamment certaines partitions.

Pour un PDF, placer `guide.pdf` ou `brut.pdf` à côté du Markdown et indiquer
`page` (à partir de 1) et `cadre`. Les blocs texte utilisent la police système
DejaVu Sans Mono. Le TSV liste les figures candidates et les
fiches sans schéma ou sans corrigé dans le dépôt. Le lot de schémas enregistre la
provenance et les empreintes des sources et des WebP. L’injection vérifie toutes
les empreintes avant de copier les images.

En production, `injecter_vignettes_corriges.py --publier` utilise les variables
`R2_DIFFUSION_*` du workflow de publication des sujets. Puis réexécuter
`sync_catalog_from_r2` et vérifier les cartes. Les WebP sont servis sous
`apercus/corriges/<slug>.webp`. Une carte avec un aperçu du sujet continue
d’afficher ce dernier en priorité. Les schémas du corrigé sont attribués au
dépôt des corrigés sous CC BY 4.0.

## Variables d'environnement

| Variable | Défaut | Rôle |
|---|---|---|
| `DOCUMENT_STORAGE` | `local` | `local` (disque) ou `r2` (Cloudflare R2, API S3) |
| `BELLECOPIE_DOCUMENTS_DIR` | `<repo>/data` | Racine locale du store. Les clés sont relatives à ce dossier |
| `R2_BUCKET` | *(vide)* | Nom du bucket. Alias Render accepté : `R2_BUCKET_NAME` (le nom canonique prime) |
| `R2_ENDPOINT_URL` | *(vide)* | Point de terminaison, ex. `https://<accountid>.r2.cloudflarestorage.com`. Alias : `R2_ENDPOINT`. Sinon `R2_ACCOUNT_ID` construit cette URL |
| `R2_ACCESS_KEY_ID` | *(vide)* | Clé d'accès S3 du token R2 (même nom sur Render) |
| `R2_SECRET_ACCESS_KEY` | *(vide)* | Secret du token R2. Jamais versionné (même nom sur Render) |
| `R2_PRESIGN_TTL_SECONDS` | `3600` | Durée de vie des URL pré-signées, entier de 1 à 604800 (7 jours) |

`DOCUMENT_STORAGE` autre que `local` ou `r2` empêche le démarrage
(`ImproperlyConfigured`). En mode `r2`, un `manage.py check` échoue
(`catalog.E001`) si une des quatre variables `R2_*` (hors TTL) est vide.
Le mode `local` n'exige aucune clé R2 : la CI n'a pas de bucket.

Django ne charge pas `apps/api/.env` tout seul. Exporter les variables, ou
les poser dans le dashboard Render.

## Clés d'objet

Une clé est un chemin POSIX relatif, sans segment `.` ni `..`, sans séparateur
`\`, sans caractère de contrôle, au plus 1024 octets UTF-8. Extensions
servies : `.pdf`, `.md`, `.markdown` (casse ignorée pour l'extension, conservée
dans la clé), plus `.svg` pour les seules figures des corrigés (voir plus bas). Toute autre forme répond **404**, comme un objet absent — la
réponse ne distingue pas une clé interdite d'un fichier manquant.

Arbre publié (c'est aussi ce que sert `GET /api/catalog/documents/<clé>`) :

```
annales/<slug>/sujet.pdf
annales/<slug>/sujet.md
annales/<slug>/rapport.pdf
annales/<slug>/rapport.md
copies/<slug>.md
copies/<slug>.pdf
corriges/<slug>/brut.md
corriges/<slug>/guide.md
corriges/<slug>/figures/<nom>.svg   ← servi par /api/catalog/figures/…, pas par /documents/
programmes/<nom>.pdf
programmes/<nom>.md
```

La lecture reconnaît aussi les clés cibles, dont les quatre premiers segments
sont les filtres du catalogue :

```
annales/<concours>/<filiere>/<matiere>/<annee>/sujet.pdf
annales/<concours>/<filiere>/<matiere>/<annee>/sujet.md
annales/<concours>/<filiere>/<matiere>/<annee>/rapport.pdf
annales/<concours>/<filiere>/<matiere>/<annee>/rapport.md
copies/<concours>/<filiere>/<matiere>/<annee>/<variante>.md
copies/<concours>/<filiere>/<matiere>/<annee>/<variante>.pdf
```

`ExamContext.cles_copies` est la liste de ces clés de copies, remplie par
`sync_catalog_from_r2` à partir de l'inventaire du seau. S'il y a plusieurs variantes, il
n'y a pas de clé `copie.md`. `copie.md` ne vaut que pour l'ancienne clé plate
`copies/<slug>.<ext>` quand elle est la seule copie de l'épreuve. Un PDF ne
fait pas lire un `.md` voisin. La fiche ouvre l'unique variante directement et
liste les autres, sans en marquer une officielle. Le catalogue garde un seul
lien « Corrigés ». `sync_docs_to_r2 --canonique` écrit les clés plates
(`annales/<slug>/…`, `copies/<slug>.…`) ; les fiches se rattachent aux clés
hiérarchiques, et l'API redirige d'une forme à l'autre pour les PDF d'annales.

`<slug>` est celui d'`ExamContext` (`x-ens_mp_maths-a_2022`), produit par
`bellecopie.corpus.index.slug`. `GET /api/catalog/documents/<clé>` ne sert
que les formes listées ci-dessus : toute autre clé, même un PDF ou un
Markdown déjà normalisé, répond **404** comme un objet absent, sans lecture
du stockage. Le store et la sync acceptent encore tout relatif valide ;
`sync_docs_to_r2 --canonique` écrit **cet** arbre, sans renommer les fichiers
sur le disque. Le mode miroir (sans `--canonique`) recopie un arbre déjà
rangé ainsi, tel quel.

Les liens symboliques qui sortent de la racine sont refusés. La commande de
sync n'envoie pas les liens symboliques.

## Endpoints

Préfixe : `/api/catalog/`.

`GET /api/catalog/documents/<cle>`

`<cle>` contient des barres obliques (`annales/x-ens_mp_maths-a_2022/sujet.pdf`).
Pas de slash final. Autre méthode : **405**.

Un seul corps par clé : ni paramètre `format`, ni négociation par `Accept`.

### Markdown (`.md`, `.markdown`)

`200`, `text/markdown; charset=utf-8`, `Cache-Control: public, max-age=60`.
UTF-8 illisible : **415** `{"detail": "document illisible"}`.

### Source LaTeX d'un corrigé (`corriges/<slug>/{brut,guide}.tex`)

`200`, `text/plain; charset=utf-8`, `Content-Disposition: inline`,
`Cache-Control: public, max-age=3600`.

### PDF

| Stockage | Statut | Résultat |
|---|---|---|
| `local` | 200 | `application/pdf`, flux (`FileResponse`), `Content-Disposition: inline`, `Cache-Control: public, max-age=3600` |
| `r2` | 302 | `Location` = URL pré-signée (GET, signature `s3v4`, région `auto`). `Cache-Control: private, no-store` |

Le flux local et la redirection 302 R2 envoient `X-Robots-Tag: noindex`. La
fiche HTML du site est la page indexable. L'objet dans le bucket n'est pas modifié.
En R2, le cas courant ne fait qu'un `HEAD` avant la signature : l'équivalent plat
ou hiérarchique d'une annale n'est cherché (302 vers lui) que si la clé demandée manque.

### Erreurs communes

| Cas | Statut | Corps |
|---|---|---|
| Clé invalide ou objet absent | 404 | `{"detail": "document introuvable"}`, `Cache-Control: no-store` |
| `DOCUMENT_STORAGE=r2` sans les variables requises | 503 | `{"detail": "stockage non configuré"}` |
| R2 injoignable, ou erreur autre qu'un objet absent | 502 | `{"detail": "stockage indisponible"}` |

Le message 502 ne reprend pas la réponse du fournisseur (pas de signature, pas
de secret).

## Local et R2

`get_document_store()` (`catalog/document_store.py`) choisit
`LocalDocumentStore` ou `R2DocumentStore`. Les deux exposent `existe`,
`lire_texte`, `ouvrir_binaire`, `url_lecture` (`None` en local : pas d'URL
externe). Le client R2 est `boto3` avec `endpoint_url=R2_ENDPOINT_URL`,
`region_name="auto"`, `signature_version="s3v4"`.

La base (SQLite en dev, Postgres en prod) garde les métadonnées d'épreuve,
les URL de banque et le Markdown des copies (`GeneratedCopy.contenu`). Aucune
colonne blob n'est ajoutée. La migration `0004` a supprimé `catalogue_document`.

`python manage.py sync_docs_to_r2` envoie vers R2 (`Content-Type` selon
l'extension). `--dry-run` n'ouvre pas de session et n'exige pas de secret.
La commande cible toujours R2, quel que soit `DOCUMENT_STORAGE` (sélecteur
de **lecture**, pas d'écriture).

- `--canonique` — lit le corpus du moteur et le projette vers l'arbre
  ci-dessus. C'est le mode de l'ingestion de production.
- sans `--canonique` — miroir : `--dir` (défaut `BELLECOPIE_DOCUMENTS_DIR`)
  est recopié tel quel. `--prefix` préfixe les clés dans les deux modes.

## Correspondance corpus → clés

`catalog/publication.py` (`sync_docs_to_r2 --canonique`) fait le lien. Les
fichiers du moteur restent à leur place.

| Fichier local | Clé R2 |
|---|---|
| `data/sources/annales/x-ens_mp_maths_<année>/<année>_MP_SUJET_MATHS_A_X.pdf` (et le `.md` jumeau OCR) | `annales/x-ens_mp_maths-a_<année>/sujet.pdf` et `…/sujet.md` |
| le rapport du même dossier (`…_RAPPORT_…`) | `annales/x-ens_mp_maths-a_<année>/rapport.pdf` et `…/rapport.md` |
| mêmes motifs pour les autres matières de `IDENTITES_ANNALES` (page de garde de `scripts/generer_corriges_2026.sh` : Maths B est `X`, pas `X-ENS`) | `annales/<slug>/sujet.*` et `…/rapport.*` |
| `data/sources/annales/<slug>/{sujet,rapport}.{pdf,md}` déjà nommés ainsi (banques externes) | la même clé |
| copie retenue dans `data/generated/copies/` | `copies/<slug>.md` ; `copies/<slug>.pdf` si un PDF jumeau existe |
| `data/generated/corriges/corrige-brut_<slug>.md` (désigné par `corrige_<slug>.meta.json`) | `corriges/<slug>/brut.md` |
| `data/generated/corriges/corrige-guide_<slug>.md` | `corriges/<slug>/guide.md` |
| `data/generated/corriges/figures/<slug>/<nom>.svg` (pas `src/`) | `corriges/<slug>/figures/<nom>.svg` (`image/svg+xml`) |
| `data/sources/programmes/<fichier>.md` (ou `.pdf`) | `programmes/<fichier>.md` |

Une seule clé `copies/<slug>.*` par épreuve. S'il y a plusieurs fournisseurs,
on publie le **corrigé** (rapport de jury injecté) plutôt qu'une copie IA,
puis le fournisseur `opus`, puis l'ordre lexicographique du provider. Les
autres runs restent en base (`GeneratedCopy`, une ligne par provider) via
`ingest_catalog`. Un `.tex` n'est pas servi : seul son `.pdf` compilé part.
`README.md`, les liens symboliques et les extensions hors PDF / Markdown
ne partent pas.

Corrigés ([`CORRIGES.md`](CORRIGES.md)) : le `<slug>` est recalculé depuis le champ
`epreuve` de la méta, comme à l'ingestion. Seuls `brut.md` et `guide.md` sont publiés
sous `corriges/<slug>/` ; la revue reste locale et en base (`analyse`). Le site lit le
corps des corrigés en base (`GeneratedCopy.contenu`), ces objets R2 en sont la copie
servable (`GET /api/catalog/documents/corriges/<slug>/guide.md`).

Figures des corrigés ([`CORRIGES.md`](CORRIGES.md#figures)) : `figures/<slug>/<nom>.svg`
part sous `corriges/<slug>/figures/<nom>.svg` avec `Content-Type: image/svg+xml`.
`<slug>` est le slug **source** (champ `slug` de la méta, sinon recalculé), y compris
composite (`centrale-supelec_mp-mpi_maths-1_2026`). Seuls les SVG au premier niveau
au nom kebab-case ASCII partent : `src/` (sources du dessin) reste local. Relancer
réécrit les mêmes clés. `sync_catalog_from_r2` liste aussi `corriges/` : il relit le
Markdown des corrigés dont l'ETag a changé et crée les lignes manquantes ; une clé de
figure ne crée jamais de fiche.

`GET /api/catalog/figures/corriges/<slug>/<nom>.svg` (secret du front requis, comme
tout `/api/catalog/`) lit cette clé via le store (local ou R2, jamais de redirection
pré-signée) et répond `image/svg+xml`, `X-Content-Type-Options: nosniff`,
`Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; font-src data:; img-src data:`,
`Cache-Control: public, max-age=86400, stale-while-revalidate=604800`. Slug ou nom hors
regex, objet absent : **404** (`no-store`). Plus de 2 Mo : **413**. Le navigateur, lui,
appelle l'URL même origine `/figures/corriges/<slug>/<nom>.svg`, une route Next qui
relaie avec l'en-tête secret. La vue `documents/` continue de refuser toute clé `.svg`.

Le Markdown des copies **en base** n'est pas remplacé par cet envoi :
`GeneratedCopy.contenu` continue d'être rempli par `ingest_catalog`.

## Ingestion locale (WSL / ARTIK)

L'ingestion **ne tourne pas sur Render**. Elle tourne sur la machine qui a
le corpus (`data/sources`, `data/generated`) — le poste WSL (ARTIK). Depuis
la racine du clone :

```bash
source .venv/bin/activate

# Postgres Render : URL *externe* (dashboard → base → External Database URL).
# L'hôte interne ne répond pas depuis WSL.
export DATABASE_URL='postgres://…@….render.com/…'
export DJANGO_DEBUG=true

# Mêmes noms que sur le service API. Ne pas les committer.
export R2_BUCKET_NAME='…'          # ou R2_BUCKET
export R2_ENDPOINT='…'             # ou R2_ENDPOINT_URL ; sinon R2_ACCOUNT_ID suffit
export R2_ACCESS_KEY_ID='…'
export R2_SECRET_ACCESS_KEY='…'

# Aperçu des clés, sans secret et sans écriture
(cd apps/api && python manage.py sync_docs_to_r2 --canonique --dry-run)

# Base (métadonnées + Markdown) puis blobs R2
make pipeline-r2
```

Équivalent, depuis `apps/api` :

```bash
python manage.py migrate
python manage.py ingest_catalog          # Markdown des copies → GeneratedCopy
python manage.py ingest_annales          # manifeste Maths A + fiches du registre
python manage.py sync_docs_to_r2 --canonique
```

`make pipeline` s'arrête à la base (SQLite locale ou `DATABASE_URL`). Il
n'envoie rien à R2. `DOCUMENT_STORAGE` n'est pas requis pour l'envoi.

Chaque commande est idempotente : relancer met à jour les lignes et
réécrit les objets (put).

## Lancer en local

```bash
export DOCUMENT_STORAGE=local
export BELLECOPIE_DOCUMENTS_DIR=/tmp/bellecopie-docs
mkdir -p "$BELLECOPIE_DOCUMENTS_DIR/annales/x-ens_mp_maths-a_2022" \
         "$BELLECOPIE_DOCUMENTS_DIR/copies"
printf '%s\n' '%PDF-1.4' > "$BELLECOPIE_DOCUMENTS_DIR/annales/x-ens_mp_maths-a_2022/sujet.pdf"
printf '%s\n' '# Sujet' > "$BELLECOPIE_DOCUMENTS_DIR/annales/x-ens_mp_maths-a_2022/sujet.md"
printf '%s\n' '# Copie' > "$BELLECOPIE_DOCUMENTS_DIR/copies/x-ens_mp_maths-a_2022.md"

cd apps/api && python manage.py runserver 127.0.0.1:8000
# BELLECOPIE_FRONT_SECRET est celui de l'API (en-tête X-Bellecopie-Front).
curl -s -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" \
  http://127.0.0.1:8000/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.md
curl -sD- -o /dev/null -H "X-Bellecopie-Front: $BELLECOPIE_FRONT_SECRET" \
  http://127.0.0.1:8000/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf
```

Aperçu d'un envoi (aucun secret requis) :

```bash
python manage.py sync_docs_to_r2 --dir "$BELLECOPIE_DOCUMENTS_DIR" --dry-run
```

## Render (prod)

Sur le service API, dans le dashboard (ne pas committer les secrets) :

Les variables **déjà posées sur Render** sont lues telles quelles (pas besoin
de les renommer) :

| Déjà sur Render | Équivalent canonique | Rôle |
|---|---|---|
| `R2_BUCKET_NAME` | `R2_BUCKET` | nom du bucket |
| `R2_ENDPOINT` | `R2_ENDPOINT_URL` | URL S3 du compte |
| `R2_ACCOUNT_ID` | — | si aucun endpoint n'est posé : `https://<id>.r2.cloudflarestorage.com` |
| `R2_ACCESS_KEY_ID` | *(identique)* | clé d'accès |
| `R2_SECRET_ACCESS_KEY` | *(identique)* | secret |

À ajouter si ce n'est pas déjà fait : `DOCUMENT_STORAGE=r2`.
`R2_PRESIGN_TTL_SECONDS` reste optionnel (défaut 3600). Si un nom canonique
et son alias sont tous les deux définis, le canonique l'emporte.

### Ce que fait Render, et ce que fait la machine locale

| | Machine locale (WSL) | Service Render |
|---|---|---|
| Lit les PDF et Markdown du disque | oui (`data/sources`, `data/generated`) | non : le disque du service n'a pas le corpus |
| Écrit la base | oui, si `DATABASE_URL` est l'URL **externe** Postgres | au build : `migrate` puis `ingest_annales` (URL du manifeste, pas les copies) |
| Envoie les blobs vers R2 | oui (`make pipeline-r2`) | non |
| Sert `GET /api/catalog/documents/<clé>` | disque si `DOCUMENT_STORAGE=local` | R2, car `DOCUMENT_STORAGE=r2` |

Le build Render ne peuple pas les copies ni le bucket. Après un Postgres
vide, lancer `make pipeline-r2` depuis WSL : `ingest_annales` rafraîchit
les lignes V1 (idempotent), `ingest_catalog` ajoute le Markdown,
`sync_docs_to_r2 --canonique` remplit le bucket. Le site lit ensuite la
base et R2 ; il n'a pas besoin du disque de la machine locale.

Sans les variables R2, laisser `DOCUMENT_STORAGE` absent ou `local` : l'API
démarre, les clés fichier répondent 404, le catalogue (URL banque + copies en
base) continue de répondre.

## Hors scope

- Upload par un visiteur, comptes, URLs signées côté navigateur au-delà du 302.
- Réintroduction du modèle `Document` ou d'un `BinaryField` PDF.
- Renommage des fichiers du moteur sur le disque (la projection ne vaut qu'à l'envoi).
- Bucket R2 réel dans la CI : tests locaux + client S3 simulé.
