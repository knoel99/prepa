# Documents fichiers — disque local et Cloudflare R2

Contrat de lecture V1 pour les PDF et Markdown **hors base**. L'API catalogue
existante ne change pas : `sujet` / `rapport` redirigent toujours vers l'URL de
la banque, le Markdown des corrigés reste dans `GeneratedCopy.contenu`.

Ce service **sert le contenu** d'un arbre de fichiers identifié par une clé
stable (chemin relatif). Il ne stocke pas de blob PDF en base. Le modèle
`Document` a été retiré (migration `0004`) : on ne le réintroduit pas.

## Variables d'environnement

| Variable | Défaut | Rôle |
|---|---|---|
| `DOCUMENT_STORAGE` | `local` | `local` (disque) ou `r2` (Cloudflare R2, API S3) |
| `BELLECOPIE_DOCUMENTS_DIR` | `<repo>/data` | Racine locale du store. Les clés sont relatives à ce dossier |
| `BELLECOPIE_ANNALES_DIR` | *(vide)* | Repli **seulement si** `BELLECOPIE_DOCUMENTS_DIR` est absente. Même sémantique : racine du store, pas le sous-dossier `data/sources/annales/` du moteur |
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
dans la clé). Toute autre forme répond **404**, comme un objet absent — la
réponse ne distingue pas une clé interdite d'un fichier manquant.

Convention recommandée (le store accepte tout autre relatif valide ; il ne
renomme pas le corpus historique du moteur) :

```
annales/<slug>/sujet.pdf
annales/<slug>/sujet.md
annales/<slug>/rapport.pdf
annales/<slug>/rapport.md
copies/<slug>.md
copies/<slug>.pdf
programmes/<nom>.pdf
programmes/<nom>.md
```

`<slug>` est celui d'`ExamContext` (`x-ens_mp_maths-a_2022`). Pour publier
l'arbre déjà rangé par le moteur, pointer la racine sur `data/sources` et
utiliser les clés du manifeste (`annales/<dossier>/<fichier>.pdf`), ou sur
`data` (`sources/annales/...`, `generated/copies/...`). `sync_docs_to_r2`
recopie l'arbre tel quel.

Les liens symboliques qui sortent de la racine sont refusés. La commande de
sync n'envoie pas les liens symboliques.

## Endpoints

Préfixe inchangé : `/api/catalog/`. Une seule route nouvelle.

`GET /api/catalog/documents/<cle>`

`<cle>` contient des barres obliques (`annales/x-ens_mp_maths-a_2022/sujet.pdf`).
Pas de slash final. Autre méthode : **405**.

Paramètre `format` : `json`, `text`, `url`, `stream`. Valeur inconnue : **400**
`{"detail": "format inconnu"}`.

### Markdown (`.md`, `.markdown`)

| Requête | Statut | Content-Type | Corps |
|---|---|---|---|
| défaut | 200 | `text/markdown; charset=utf-8` | texte UTF-8 |
| `?format=json`, ou `Accept: application/json` sans `format` | 200 | `application/json` | `{"cle", "content_type": "text/markdown", "contenu"}` |
| `?format=text` | 200 | `text/markdown; charset=utf-8` | texte, même si `Accept` vaut JSON |
| `?format=url` ou `?format=stream` | 400 | `application/json` | `{"detail": "format non applicable"}` |
| UTF-8 illisible | 415 | `application/json` | `{"detail": "document illisible"}` |

`Cache-Control: public, max-age=60` sur les 200.

### PDF

| Stockage | Requête | Statut | Résultat |
|---|---|---|---|
| `local` | défaut ou `?format=stream` | 200 | `application/pdf`, flux (`FileResponse`), `Content-Disposition: inline` |
| `r2` | défaut | 302 | `Location` = URL pré-signée (GET, signature `s3v4`, région `auto`). `Cache-Control: private, no-store` |
| `r2` | `?format=stream` | 200 | `application/pdf`, flux proxifié depuis `GetObject` |
| `local` ou `r2` | `?format=url` ou `?format=json` | 200 | `{"cle", "content_type": "application/pdf", "url"}`. Local : URL absolue de ce endpoint (flux). R2 : URL pré-signée |
| les deux | `?format=text` | 400 | `{"detail": "format non applicable"}` |

Le flux local porte `Cache-Control: public, max-age=3600`. Le JSON d'URL est
`private, no-store` en R2 (l'URL expire) et `public, max-age=60` en local.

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

`python manage.py sync_docs_to_r2` envoie l'arbre local vers R2 (clés
identiques, `Content-Type` selon l'extension). `--dry-run` n'ouvre pas de
session et n'exige pas de secret. `--dir` choisit la racine (défaut :
`BELLECOPIE_DOCUMENTS_DIR`). `--prefix` préfixe les clés. La commande cible
toujours R2, quel que soit `DOCUMENT_STORAGE` (c'est le sélecteur de **lecture**).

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
curl -s http://127.0.0.1:8000/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.md
curl -s http://127.0.0.1:8000/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.md?format=json
curl -sD- -o /dev/null http://127.0.0.1:8000/api/catalog/documents/annales/x-ens_mp_maths-a_2022/sujet.pdf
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

À ajouter : `DOCUMENT_STORAGE=r2`. `R2_PRESIGN_TTL_SECONDS` reste optionnel
(défaut 3600). Si un nom canonique et son alias sont tous les deux définis,
le canonique l'emporte.

Puis, depuis une machine qui a l'arbre et les mêmes variables :

```bash
cd apps/api && python manage.py sync_docs_to_r2
```

Sans ces variables, laisser `DOCUMENT_STORAGE` absent ou `local` : l'API
démarre, les clés fichier répondent 404, le catalogue (URL banque + copies en
base) continue de répondre.

## Hors scope

- Front Next (`apps/web`) : aucune route ni composant nouveau.
- Upload par un visiteur, comptes, URLs signées côté navigateur au-delà du 302.
- Réintroduction du modèle `Document` ou d'un `BinaryField` PDF.
- Renommage automatique du corpus moteur vers la convention `<slug>`.
- Bucket R2 réel dans la CI : tests locaux + client S3 simulé.
