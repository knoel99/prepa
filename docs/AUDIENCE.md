# Mesure d'audience

Le site ne pose ni cookie ni traceur. L'audience est tirée des **journaux de requêtes Render**
du service `bellecopie-front` (IP, chemin, navigateur, code, durée), que la page
`/confidentialite` mentionne déjà. Les journaux restent environ deux semaines chez Render.

`scripts/audience.py` :

```bash
python scripts/audience.py collecte --jour 2026-12-19 --sortie logs.jsonl   # API Render, ~20 min/jour (débit limité)
python scripts/audience.py agrege logs.jsonl --jour 2026-12-19 > 2026-12-19.json
python scripts/audience.py tableau 2026-12-19.json --base tables/ --sortie tables/
```

`collecte` lit `RENDER_API_KEY` (dans une session cloud, la clé est injectée par le proxy) et
rafraîchit les plages IP publiées par OpenAI, Perplexity et Google (`scripts/audience_plages/`).
`agrege` et `tableau` sont purs : le résumé ne contient ni IP ni navigateur.

## Définitions

- **Visiteur** : couple IP + navigateur qui a chargé une page HTML **et** exécuté le JavaScript
  (préchargements `_rsc` ou fichiers `/_next`). Un robot déguisé en Chrome ne charge que le HTML :
  il compte seulement dans le **plafond** (`visiteurs_plafond`). Le vrai chiffre est entre les deux,
  près du premier (un navigateur qui économise les données peut ne rien précharger).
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

## Tableau de bord

Artefact « Audience Sujets et corrigés.ai » (type Data, privé au propriétaire), alimenté chaque
jour par une tâche planifiée : collecte de la veille (UTC), `agrege`, `tableau --base` sur les
tables actuelles de l'artefact, puis envoi des quatre fichiers (`jours`, `pages`, `agents`,
`pages_ia`).
