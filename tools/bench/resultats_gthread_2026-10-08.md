# Banc local : 2×2 contre 1×4 (gthread)

**Recommandation : rester en 2 workers × 2 threads.**

Le gain mémoire est réel (environ 90 Mio au repos, pic 1×4 à 308 Mio, sous 450).
En concurrence 4, le p50 de 1×4 est 95 % plus lent et le p95 27 % plus lent.
Les deux seuils de l'issue (+10 % et +20 %) sont dépassés. C'est le critère qui
tranche. Le passage de synchro du catalogue n'a pas été exécuté.

Mesure du 2026-10-08, sur cette machine seulement. Ni la base de prod ni le
stockage objet ne sont contactés. Plafond du cgroup : 512 Mio, `cpu.max` =
`50000 100000` (0,5 CPU), `MALLOC_ARENA_MAX=2`. Les deux configs ont bien été
freinées par ce quota (364 s et 239 s de CPU coupé).

Python 3.12.3, Django 6.1.2, gunicorn 26.2.0. Base SQLite, fichiers locaux,
27 épreuves dont une fiche de 1,5 Mio (semis de démo et lignes synthétiques).
Mêmes drapeaux que le service : `--max-requests 500 --max-requests-jitter 100`,
timeout 60, graceful-timeout 25, keep-alive 5, répertoire temporaire des
battements. Échauffement 15 s, puis 120 s par palier. Mélange fixe : `/healthz`,
liste du catalogue, fiche lourde (deux fois), Markdown, PDF, fiche légère.

Le fil de synchro démarre avec gunicorn, dort 20 s, puis ne lance pas la
commande : sans Postgres le verrou n'existe pas, et les variables du seau sont
absentes. Aucun objet distant n'est lu, écrit, déplacé ou supprimé. Le réveil
ne déplace la mémoire que de 0,1 à 0,4 Mio.

## Mémoire

`memory.current` du cgroup (cache fichier compris). L'anonyme est le tas.
La somme VmRSS compte les pages partagées dans chaque process.

| | 2×2 | 1×4 | écart (2×2 − 1×4) |
|---|---:|---:|---:|
| Repos (Mio) | 201,0 | 110,8 | 90,2 |
| Repos anonyme (Mio) | 199,5 | 109,9 | 89,6 |
| Repos, somme VmRSS (Mio) | 268,8 | 150,0 | 118,8 |
| Après le réveil du fil (Mio) | 201,4 | 110,9 | 90,5 |
| Pic pendant la charge (Mio) | 364,9 | 307,5 | 57,4 |
| Pic anonyme (Mio) | 362,4 | 305,8 | 56,7 |
| Après la charge (Mio) | 204,3 | 121,9 | 82,4 |
| Delta réveil du fil (Mio) | 0,4 | 0,1 | 0,3 |

Critère mémoire de l'issue (repos d'au moins 50 Mio plus bas, pic sous 450) :
tenu sur ce banc. Le repos 2×2 local est 201 Mio, pas les environ 380 Mio
cités dans l'issue. Le seuil absolu de 450 est donc facile ici ; il ne décrit
pas le pic du service.

## Latence

Centiles des requêtes qui ont reçu une réponse. Les erreurs sont des coupures
de transport (recyclage), pas des 5xx. Aucune réponse au-dessus de 5 s.
Aucun `WORKER TIMEOUT`, aucun `oom_kill`.

| Palier | | p50 (ms) | p95 (ms) | p99 (ms) | max (ms) | erreurs | > 5 s |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 2×2 | 4,2 | 56,7 | 59,2 | 2552 | 0,00 % | 0 |
| 1 | 1×4 | 4,5 | 58,1 | 60,8 | 2782 | 0,00 % | 0 |
| 4 | 2×2 | 29,5 | 99,7 | 185,0 | 3597 | 0,21 % | 0 |
| 4 | 1×4 | 57,6 | 126,6 | 197,6 | 3416 | 0,36 % | 0 |
| 8 | 2×2 | 94,5 | 190,7 | 2694,3 | 4075 | 0,24 % | 0 |
| 8 | 1×4 | 104,0 | 265,9 | 2896,9 | 3408 | 0,50 % | 0 |

En concurrence 1, l'écart est faible (p50 +5 %, p95 +2 %). En concurrence 4,
p50 +95 % et p95 +27 %. En concurrence 8, p50 +10 % et p95 +39 %.

Le médian n'est pas tiré par les recyclages : ils touchent moins de 0,4 % des
requêtes. En concurrence 4, le p95 de la fiche lourde passe de 109 ms à 164 ms,
et celui de la liste du catalogue de 95 ms à 181 ms. Les quatre threads
s'attendent sur un seul interpréteur pendant la sérialisation. Le quota 0,5 CPU
rend ce partage visible. C'est le risque nommé dans l'issue, et il se produit
déjà à 4 requêtes simultanées.

## Démarrage et recyclage

| | 2×2 | 1×4 |
|---|---:|---:|
| Démarrage jusqu'au premier /healthz 200 (s) | 4,21 | 2,05 |
| WORKER TIMEOUT | 0 | 0 |
| Recyclages pendant la mesure (max-requests 500) | 49 | 50 |
| p95 /healthz autour du réveil du fil (ms) | 2,3 | 2,3 |

Essai séparé, `--max-requests 40` et jitter 0, concurrence 4, 45 s.
Le jitter est coupé pour forcer le trou ; en service il vaut 100.

| | redémarrages | silence (s) | latence max (ms) | erreurs transport | 5xx |
|---|---:|---:|---:|---:|---:|
| 2×2 | 19 | 3,93 | 4004 | 19 | 0 |
| 1×4 | 19 | 3,06 | 3160 | 33 | 0 |

En 1×4, le plus long silence entre deux réponses réussies est 3,1 s, sous les
5 s, et gunicorn ne renvoie pas de 5xx. Des requêtes échouent quand même :
33 coupures de transport sur 606, au moment où l'unique worker sort et où le
suivant n'a pas fini de charger Django (environ 2 s au démarrage à froid de
cette config, jusqu'à 3,2 s d'attente ici). Un proxy qui ne réessaie pas peut
en faire des 502. Ce banc n'a pas de proxy.

Le silence de 3,9 s en 2×2 sur cet essai ne se lit pas comme le service :
jitter 0 fait sortir les deux workers ensemble. Avec le jitter 100 de la
mesure principale, l'autre worker continue, et les coupures restent rares
(16 en concurrence 4 sur 120 s).

## Critères de l'issue

| Critère | Résultat |
|---|---|
| Repos −50 Mio au moins, pic sous 450 Mio | Tenu ici (90 Mio, pic 308 Mio), sur un tas plus léger que le service |
| p50 ≤ +10 % et p95 ≤ +20 % en concurrence 4 | Non tenu (+95 % et +27 %) |
| /healthz sous 1 s pendant la synchro | Non établi : la commande n'est pas lancée |
| Aucun WORKER TIMEOUT au démarrage | Tenu (2,1 s et 4,2 s) |
| Recyclage : moins de 5 s sans réponse, aucun 502 | Silence 3,1 s et zéro 5xx ; 33 coupures de transport en 1×4 |
| Zéro 5xx sur l'ensemble | Tenu |

## Limites par rapport à la prod

- SQLite local, pas le Postgres du service. Les lectures n'attendent presque
  pas le réseau, donc le GIL pèse plus ici que devant une base distante.
  L'écart de latence est une borne haute du risque, pas une prévision du p95 réel.
- Catalogue de banc (fixtures de démo, 24 épreuves légères, une fiche de
  1,5 Mio), bien plus petit que le catalogue publié.
- PDF et Markdown lus sur le disque. Le client du stockage objet n'est pas
  chargé, le cache Markdown distant reste vide.
- Le fil de synchro se réveille et ne fait rien. On n'a pas mesuré `/healthz`
  pendant un vrai passage, ni un `WORKER TIMEOUT` pendant ce passage.
- Pas de proxy : une coupure de transport n'est pas observée comme un 502.
- Rafale de quelques minutes, pas le débit d'une journée. Avec 500 requêtes
  par worker, ce débit recycle des dizaines de fois ; au trafic décrit dans
  l'issue, un recyclage est rare. Le p50/p95 ci-dessus n'en dépend pas.
- Le pic mémoire inclut ces recyclages. Il n'est pas le tas stable d'une rafale
  sans redémarrage.
