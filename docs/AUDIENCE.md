# Mesure d'audience

Le site ne pose ni cookie ni traceur. L'audience est tirée des **journaux de requêtes Render**
du service `bellecopie-front` (IP, chemin, navigateur, code, durée), que la page
`/confidentialite` mentionne déjà. Les journaux restent environ deux semaines chez Render.

`scripts/audience.py` :

```bash
python scripts/audience.py collecte --jour 2026-12-19 --sortie logs.jsonl   # API Render, ~20 min/jour (débit limité)
python scripts/audience.py agrege logs.jsonl --jour 2026-12-19 > 2026-12-19.json
python scripts/audience.py tableau 2026-12-19.json --base tables/ --sortie tables/
python scripts/audience.py hebergement --jour 2026-12-19   # CPU, RAM, HTTP des deux services
```

`collecte` et `hebergement` lisent `RENDER_API_KEY` (dans une session cloud, la clé est injectée
par le proxy) ; `collecte` rafraîchit les plages IP publiées par OpenAI, Perplexity et Google
(`scripts/audience_plages/`). `agrege` et `tableau` sont purs : le résumé ne contient ni IP ni
navigateur. Un résumé d'audience sans hébergement n'efface pas la table `hebergement`.

## Définitions

- **Visiteur** : couple IP + navigateur qui a chargé une page HTML **et** exécuté le JavaScript
  (préchargements `_rsc` ou fichiers `/_next`). Un robot déguisé en Chrome ne charge que le HTML :
  il compte seulement dans le **plafond** (`visiteurs_plafond`). Le vrai chiffre est entre les deux,
  près du premier (un navigateur qui économise les données peut ne rien précharger).
- **Téléchargements** : PDF et LaTeX demandés par ces mêmes visiteurs (les robots déguisés en
  aspirent des milliers par jour).
- **Pages chargées** : documents HTML servis à ces visiteurs. Les navigations internes passent par
  `_rsc` et ne sont pas comptées (on ne sait pas les séparer des préchargements).
- **Familles de robots** : classement par User-Agent (`FAMILLES`), puis par plages IP publiées
  pour les agents qui se présentent comme un navigateur (`ia_navigateur`). Un User-Agent se falsifie ;
  aucune vérification par DNS inverse.
- **Portes d'entrée des agents** : `/mcp`, `/llms.txt`, versions `.md` des fiches.
- **Appels MCP** : le serveur `/mcp` écrit une ligne `[mcp] …` par requête JSON-RPC (outil appelé,
  nom du client à l'initialisation, sans IP ; `lignesJournal` de `apps/web/src/lib/mcp/http.ts`).
  `collecte` les lit dans les journaux applicatifs Render ; ils apparaissent dans la table `agents`
  (familles `mcp_outil` et `mcp_client`).

## Hébergement Render

Table `hebergement` de `audience/tableau.json` : une ligne par jour UTC et par service
(`front` = `bellecopie-front`, `api` = `bellecopie-api`). Sert à juger si le forfait actuel
(0,5 vCPU / 512 Mo RAM par service) peut être réduit. Les tables d'audience restent inchangées.
Un ancien tableau sans cette table se lit comme une liste vide.

`python scripts/audience.py hebergement --jour AAAA-MM-JJ` écrit les deux lignes du jour
(stdout ou `--sortie`). `--depuis` / `--jusqu-a` couvrent une plage. `--base tableau.json`
fusionne : un jour refait remplace ses anciennes lignes.

Métriques lues (points horaires, API Render) :

- **CPU** : moyenne des points `AVG`, pic des points `MAX`, limite = dernier point du jour
  (repli 0,5). Plusieurs séries d'instances (déploiements) : à chaque instant on garde le max.
- **RAM** : même agrégation, octets convertis en Mo (`/ 1_048_576`), limite en Mo (repli 512).
- **Bande passante** : somme des points du jour, unité Render `mb`.
- **HTTP** : totaux 2xx/3xx/4xx/5xx (`aggregateBy=statusCode`) et taux 5xx (0 à 1).
- **Latence** : Render découpe les quantiles par hôte et par code HTTP. À chaque heure
  on garde le quantile le plus élevé, puis on moyenne ces heures ; secondes × 1000.
- **Instances** : max du jour. **Redémarrages** / **échecs** / **OOM** : événements
  `server_restarted` et `server_failed` (OOM si les détails mentionnent oom, out of memory
  ou memory).

Si `RENDER_API_KEY` est absente et que la clé du proxy est refusée (401), la collecte
d'audience continue : un avertissement part sur stderr et les lignes du jour ont leurs
métriques à null (jour, service et repli du forfait conservés). Une métrique isolée en
échec laisse seulement son champ à null. La clé n'est jamais écrite.

## Page Statistiques du site

`/statistiques` (lien du pied de page et du menu latéral, hors index) affiche, sur la période
choisie, visiteurs, pages lues, téléchargements, robots d'IA, pages lues par les IA et appels MCP,
puis l'hébergement Render des deux services.
Filtres dans l'adresse, sans JavaScript : `periode=7|30|90|tout` (30 par défaut, comptée depuis le
dernier jour connu) ou `du=AAAA-MM-JJ&au=AAAA-MM-JJ`, et `affichage=barres|courbes` (barres par défaut ; barres simples
pour une mesure, côte à côte pour plusieurs, empilées pour les requêtes par type). Graphiques,
appareils, tableau et classements portent sur les mêmes jours ; les tuiles, sur le dernier.
Un clic sur un graphique affiche ses valeurs au-dessus des barres (case cachée, CSS seul).
Visiteurs humains et robots aspirateurs ont chacun leur graphique, sur leur propre échelle.

**Pics expliqués d'office.** Chaque nuit, `agrege --asn` range aussi les visiteurs par opérateur de
réseau (base publique iptoasn.com, domaine public, téléchargée par le workflow et lue hors ligne :
aucune adresse ne sort ni n'est publiée) et compte ceux qui n'ont lu qu'une page (table `reseaux`,
colonne `visiteurs_une_page`). La page signale tout jour où les visiteurs dépassent trois fois la
médiane des sept jours précédents (et au moins 50), avec les réseaux qui en pèsent au moins 10 % et
la part des visites d'une page (`pics` de `lib/statistiques.ts`), et classe les réseaux de la période.
Premier cas, le 20 décembre 2026 : 561 « visiteurs », dont 511 de Huawei Cloud (Hong Kong) et de
Tencent Cloud (Chine), 514 sur une seule page : des robots qui exécutent le JavaScript.

**Robots aspirateurs exclus des visiteurs.** Depuis, un navigateur dont l'adresse appartient à un
hébergeur ou à un nuage (ensemble `HEBERGEURS` de `scripts/audience.py` : Huawei Cloud, Tencent,
Alibaba, AWS, Google Cloud, Azure, OVH, Hetzner…) n'est plus un visiteur : il est compté dans
`robots_hebergeurs` et retiré des pages, appareils et téléchargements. Cloudflare, Akamai et Fastly
n'y sont pas (relais utilisés par des humains). Le workflow exige la base iptoasn : s'il ne
peut pas la télécharger, il ne compte aucun jour et la nuit suivante reprend les jours manquants. La page sépare « Humains : réseaux des visiteurs » et « Robots
aspirateurs : hébergeurs exclus des visiteurs », sous la répartition des appareils ; les pics ne
citent que les réseaux humains. Pour
recalculer un jour déjà compté (13 derniers jours), lancer le workflow à la main avec `recalculer`. La chaîne ne dépend d'aucun outil d'IA :

1. **Workflow `.github/workflows/audience.yml`** (chaque nuit à 04:23 UTC, ou à la main) : lit
   `audience/tableau.json` sur R2, liste les jours manquants jusqu'à la veille (`manquants`, au plus
   13 jours : la rétention de Render), puis pour chacun `collecte`, `agrege`, `tableau --base`,
   `hebergement --base` et renvoi sur R2. Ensuite, `hebergement-manquants` complète les jours déjà
   dans `jours` (30 derniers jours : rétention des métriques) qui n'ont pas encore les deux services,
   sans relire les journaux. Le journal brut (IP, navigateurs) est effacé aussitôt agrégé. Sans
   tableau sur R2, il part de l'historique versionné `scripts/audience_historique/` (résumés du 7 au
   19 décembre 2026, recueillis avant le workflow).
2. **Workflow `.github/workflows/metriques-render.yml`** (chaque heure à :07, ou à la main) : appelle
   `scripts/metriques_render.py` sur les trois services (`bellecopie-front`, `bellecopie-api`,
   `bellecopie-db`) avec fenêtre glissante de chevauchement (6 h au pas de 5 min, 48 h au pas d'1 h ;
   rattrapage 48 h / 30 j à la première exécution ou à la demande), fusionne et purge (rétention 48 h
   en 5 min, 90 jours en 1 h et événements), puis dépose `audience/metriques.json` sur R2 (objet
   séparé de `tableau.json`, zéro identifiant interne Render ni détail textuel brut d'événement).
3. **API** : `GET /api/catalog/audience/` sert `tableau.json` (cache 10 min) et
   `GET /api/catalog/hebergement/` sert `metriques.json` (cache 5 min, `noindex`, secret front requis) ;
   la route `documents/` ne sert aucun des deux.
4. **Front** : [`apps/web/src/serveur/vuesContenu.ts`](../apps/web/src/serveur/vuesContenu.ts), synthèse
   pure dans `apps/web/src/lib/statistiques.ts` (fenêtres `?fenetre=6h|24h|48h|7j|30j` et curseur
   synchronisé côté navigateur).

Secrets du dépôt : `RENDER_API_KEY` (clé d'API Render du propriétaire, confinée aux secrets GitHub
Actions, jamais exposée sur les serveurs de production) et les secrets R2 de `publication-r2.yml`.
Un jour très chargé (170 000 requêtes) prend près d'une heure de collecte nocturne : l'API Render
limite le débit ; le workflow horaire de métriques matérielles ne lit pas les journaux et s'exécute
en une vingtaine de secondes.

L'artefact « Audience Sujets et corrigés.ai » de claude.ai (type Data) a précédé cette page.
