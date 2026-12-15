---
name: verify-disjoncteur
description: Vérifie par model checking (TLA+, TLC) le disjoncteur des appels du front vers l'API (apps/web/src/lib/disjoncteur.ts) : pendant une panne, un seul appel d'essai touche l'API, et le disjoncteur se referme quand l'API revient. À utiliser avant de livrer toute modification de disjoncteur.ts, de son usage dans lib/api.ts (appeler, fetchAvecReprise, délais), ou du code qui décide quand un appel compte comme un échec.
---

# Vérifier le disjoncteur des appels API

Les tests de `disjoncteur.test.ts` rejouent quelques suites d'appels écrites à la main. Ce skill vérifie **tous les entrelacements** d'appels concurrents, de pannes et de retours de l'API, dans les bornes ci-dessous. Toutes les commandes partent de la racine du dépôt.

## Ce qui est vérifié

Sous l'afflux des robots, le front Next fait de nombreux appels concurrents à l'API Django. Pendant un redéploiement, l'API ne répond plus. Après deux échecs de suite, `creerDisjoncteur` coupe les appels pendant 5 s, puis laisse passer un seul appel d'essai.

| Propriété (`modele/Disjoncteur.tla`) | En clair | Dommage si elle casse |
|---|---|---|
| `UnSeulEssai` (invariant) | Quand le disjoncteur n'est pas fermé, au plus un appel d'essai est en vol vers l'API. | L'API qui redémarre reçoit toute la rafale. Les requêtes s'empilent sur l'instance starter jusqu'à bloquer le front (25 novembre 2026). |
| `Retablissement` (vivacité) | Si l'API redevient joignable pour de bon, le disjoncteur finit par se refermer et le rester. | Le site resterait coupé de l'API alors qu'elle répond : seules les pages déjà en cache seraient servies, les autres échoueraient. |

**Bornes et hypothèses.** Le modèle compte 4 appels concurrents (chacun peut être relancé sans fin) et prend `Seuil = 2`, la valeur de production. Il suppose que chaque `fetch` finit, ce que garantissent le délai et les tentatives bornées de `fetchAvecReprise` dans `lib/api.ts`. Il suppose aussi que le temps passe (fin de `pauseMs`) et que des visiteurs reviennent. Toute panne de l'API (délai dépassé, connexion refusée, réponse 502/503/504) compte comme un « échec ». Toute autre réponse, même 404 ou 500, est un « succès ».

**Hors champ.** Le modèle ne couvre ni le contenu des réponses, ni le cache de données de Next servi pendant la coupure (appel `coupe`, qui ne touche ni l'API ni l'état du disjoncteur), ni `fetchAvecReprise` lui-même. Il ne couvre pas non plus `memoPartage.ts`. Un succès ne prouve rien au-delà de 4 appels concurrents, même si rien dans le code ne dépend du nombre d'appels.

## Couverture et synchronisation

| Modèle | Code |
|---|---|
| `Etat` | `etat()` |
| `Lancer(c)` | `appeler()` jusqu'à `await faire()` : calcul de l'état, `essaiEnCours = true`, départ de `faire()` |
| `Terminer(c)` | `appeler()` après `await faire()` : `echec()` ou `echecs = 0`, puis le `finally` |
| `enPause` | `maintenant() < ouvertJusqua` (posé par `echec()`, levé par `FinPause`) |
| `api` | la réponse de `faire()` : échec réseau ou 502/503/504, ou autre réponse |

Fichiers couverts : `apps/web/src/lib/disjoncteur.ts` (tout `creerDisjoncteur`).

Commit de synchronisation : `5e2595883f698eca3a430bd0803812137c8d5a60` (#497, le dernier qui modifie `disjoncteur.ts`).

Avancez ce commit seulement après avoir relu le code couvert à un commit plus récent et confirmé que le tableau ci-dessus le décrit encore. Le script compare les fichiers couverts entre ce commit et l'arbre de travail.

**Atomicité.** Node exécute sans interruption le code synchrone entre deux `await`. C'est pourquoi `Lancer` et `Terminer` sont chacun un pas indivisible. Si une modification ajoute un `await` au milieu de l'un d'eux (par exemple avant `essaiEnCours = true`, ou entre `faire()` et `echec()`), découpez le pas correspondant en deux actions dans le modèle.

## Lancer

```bash
.claude/skills/verify-disjoncteur/scripts/verifier.sh
```

Il faut Java 11 ou plus. Au premier lancement, le script télécharge `tla2tools.jar` v1.7.4 dans `~/.cache/bellecopie/`, depuis les releases GitHub de tlaplus, et en contrôle l'empreinte SHA-256. Le contrôle prend quelques secondes. Le script :

1. vérifie le modèle du code : les deux propriétés doivent tenir ;
2. vérifie deux mutants, qui doivent échouer, sinon le modèle ne prouve plus rien :
   - `sans_drapeau` : pas de `essaiEnCours = true`. Plusieurs essais partent à la fois, et `UnSeulEssai` casse ;
   - `sans_finally` : pas de remise à `false` dans le `finally`. Après un essai raté, le disjoncteur reste ouvert pour toujours, et `Retablissement` casse ;
3. signale si `disjoncteur.ts` a changé depuis le commit de synchronisation.

Codes de sortie : 0 = tout tient ; 1 = une propriété casse ou un mutant n'est plus détecté ; 3 = le code couvert a changé et le modèle est à revoir. Pour voir la trace complète d'un seul cas :

```bash
.claude/skills/verify-disjoncteur/scripts/verifier.sh aucun
```

Les valeurs possibles sont `aucun`, `sans_drapeau` et `sans_finally`.

Lisez chaque résultat avec le skill pstack `/statechart` : il raconte un contre-exemple comme le plus court chemin en mots simples, et dessine les états du disjoncteur quand tout tient.

## Quand le code change

1. Lancez le script. S'il répond 3, lisez le diff qu'il affiche.
2. Reportez la modification dans `modele/Disjoncteur.tla`, au même niveau d'atomicité que le code (voir le tableau de couverture). Gardez les noms du code.
3. Relancez. Un échec est alors :
   - **un vrai défaut du code** si la trace, rejouée pas à pas dans `disjoncteur.ts`, est possible (deux requêtes concurrentes, une panne, la fin de la pause…). Signalez-le avec la trace racontée dans les mots du code. N'affaiblissez ni la propriété ni le modèle pour faire passer le contrôle ;
   - **une erreur de modélisation** si un pas de la trace est impossible dans le code (par exemple deux pas séparés alors que le code les fait sans `await` entre eux). Corrigez alors le modèle, pas la propriété.
4. Si la modification est voulue et change une promesse (seuil, nombre d'essais simultanés, statuts comptés comme pannes), changez la propriété et le tableau « Ce qui est vérifié », et ajoutez un mutant qui la viole.
5. Une fois le modèle conforme et le script à 0 sur le code (hors commit de synchronisation), avancez le commit de synchronisation au commit qui contient la modification.

Pour remettre ce skill en phase après des changements qui ne l'ont pas relancé, utilisez le skill pstack `/maintain-formal-verification-skill`.
