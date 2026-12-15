---------------------------- MODULE Disjoncteur ----------------------------
(* Modèle de creerDisjoncteur (apps/web/src/lib/disjoncteur.ts).

   Atomicité : Node exécute sans interruption le code synchrone entre deux
   `await`. Un appel à `appeler` a donc deux pas indivisibles :
     Lancer   = etat() + `essaiEnCours = true` + départ de faire()  (avant l'await)
     Terminer = retour de faire() + echec()/remise à zéro + finally (après l'await)
   Un appel « ouvert » passe par faire(AbortSignal.abort()) : il ne touche ni
   l'API ni l'état du disjoncteur, donc il n'apparaît pas ici.

   Temps : seul `maintenant() < ouvertJusqua` le lit. Il devient le booléen
   `enPause`, posé à chaque echec() au-delà du seuil et levé par FinPause
   (le temps passe). `echecs` n'est comparé qu'au seuil : borné à Seuil. *)
EXTENDS Naturals, FiniteSets

CONSTANTS Appels,   \* requêtes concurrentes du front (ensemble fini)
          Seuil,    \* options.seuil (2 en production)
          Mutant    \* "aucun" = le code ; sinon un défaut injecté (Mutants ci-dessous)

Mutants == {"aucun", "sans_drapeau", "sans_finally"}
ASSUME Seuil >= 1 /\ Mutant \in Mutants

VARIABLES echecs,        \* let echecs
          enPause,       \* maintenant() < ouvertJusqua
          essaiEnCours,  \* let essaiEnCours
          appel,         \* appel[c] : "repos" | "normal" | "essai" (en vol vers l'API)
          api            \* l'API répond ("joignable") ou non (délai, refus, 502/503/504)

vars == <<echecs, enPause, essaiEnCours, appel, api>>

\* etat() de disjoncteur.ts
Etat == IF echecs < Seuil THEN "ferme"
        ELSE IF enPause \/ essaiEnCours THEN "ouvert" ELSE "essai"

Init == /\ echecs = 0 /\ enPause = FALSE /\ essaiEnCours = FALSE
        /\ appel = [c \in Appels |-> "repos"]
        /\ api \in {"joignable", "injoignable"}

\* appeler(), jusqu'à `await faire()` : un appel fermé ou d'essai part vers l'API.
Lancer(c) ==
  /\ appel[c] = "repos"
  /\ Etat # "ouvert"
  /\ appel' = [appel EXCEPT ![c] = IF Etat = "essai" THEN "essai" ELSE "normal"]
  /\ essaiEnCours' = IF Etat = "essai" /\ Mutant # "sans_drapeau" THEN TRUE ELSE essaiEnCours
  /\ UNCHANGED <<echecs, enPause, api>>

\* appeler(), après `await faire()` : succès, ou echec() puis finally.
Terminer(c) ==
  /\ appel[c] # "repos"
  /\ IF api = "joignable"
       THEN /\ echecs' = 0 /\ UNCHANGED enPause
       ELSE /\ echecs' = IF echecs + 1 > Seuil THEN Seuil ELSE echecs + 1
            /\ enPause' = IF echecs + 1 >= Seuil THEN TRUE ELSE enPause
  /\ essaiEnCours' = IF appel[c] = "essai" /\ Mutant # "sans_finally" THEN FALSE ELSE essaiEnCours
  /\ appel' = [appel EXCEPT ![c] = "repos"]
  /\ UNCHANGED api

FinPause == /\ enPause /\ enPause' = FALSE
            /\ UNCHANGED <<echecs, essaiEnCours, appel, api>>

\* L'API tombe ou revient (redéploiement Render).
Basculer == /\ api' = IF api = "joignable" THEN "injoignable" ELSE "joignable"
            /\ UNCHANGED <<echecs, enPause, essaiEnCours, appel>>

Next == \/ \E c \in Appels : Lancer(c) \/ Terminer(c)
        \/ FinPause \/ Basculer

\* Le temps passe, chaque fetch finit (délai de lib/api.ts), les visiteurs reviennent.
Equite == /\ WF_vars(FinPause)
          /\ \A c \in Appels : WF_vars(Terminer(c)) /\ WF_vars(Lancer(c))

Spec == Init /\ [][Next]_vars /\ Equite

TypeOK == /\ echecs \in 0..Seuil /\ enPause \in BOOLEAN /\ essaiEnCours \in BOOLEAN
          /\ appel \in [Appels -> {"repos", "normal", "essai"}]

(* Propriété 1. Disjoncteur ouvert, un seul appel d'essai touche l'API à la fois :
   l'API qui redémarre ne reçoit pas la rafale des robots. *)
UnSeulEssai == Cardinality({c \in Appels : appel[c] = "essai"}) <= 1

(* Propriété 2. Si l'API redevient joignable pour de bon, le disjoncteur finit
   par se refermer et le rester : le site ne reste pas coupé de l'API. *)
Retablissement == (<>[](api = "joignable")) => <>[](echecs < Seuil)
=============================================================================
