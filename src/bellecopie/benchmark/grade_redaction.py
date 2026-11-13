"""Barème des épreuves rédactionnelles (docs/BAREME-DISSERTATION.md) pour `bellecopie evaluer`.

Deux grilles, choisies par `bellecopie.redaction.gabarit_corrige` (ou `--bareme`) :

- **dissertation** (culture générale, ESH, HGGMC) : sept critères pondérés ;
- **synthèse** (étude et synthèse de textes, note de synthèse) : les quatre critères « tous
  également essentiels » du rapport BCE 2025, plus les pénalités chiffrées de longueur et
  d'orthographe, calculées en aval par `benchmark.grader` (jamais par le juge).

Le juge crédite chaque **unité** de la copie (introduction, chaque partie, conclusion) au
lieu de chaque question ; le schéma de sortie garde la clé `questions` pour que le rendu et
le recalcul du score soient communs avec le barème à questions.
"""

from __future__ import annotations

# --- Poids (docs/BAREME-DISSERTATION.md §3 et §4) ------------------------------------------

POIDS_DISSERTATION: dict[str, int] = {
    "Analyse du sujet": 15,
    "Problématique": 20,
    "Plan & argumentation": 25,
    "Références & connaissances": 15,
    "Exemples": 10,
    "Expression & codes de l'exercice": 10,
    "Respect des consignes": 5,
}

POIDS_SYNTHESE: dict[str, int] = {
    "Respect des consignes": 25,
    "Compréhension des textes": 25,
    "Qualité de l'expression": 25,
    "Composition & confrontation": 25,
}

_CONTEXTE = r"""<contexte>
On te soumet UNE copie de cette épreuve rédactionnelle — rédigée par un candidat ou par un
modèle, tu l'ignores et cela ne doit rien changer. Ta note sert d'instrument de mesure : elle
n'a de valeur que si c'est la note que le jury aurait donnée. Le jury ne corrige pas à partir
d'un corrigé type : toute démarche est recevable dès lors qu'une problématique cohérente,
explicitée et argumentée la justifie. Tu notes ce qui est écrit, rien d'autre : aucun
bénéfice du doute, aucun défaut inventé. Chaque point accordé ou retiré doit pouvoir être
défendu en commission, preuve à l'appui — unité de la copie et court extrait.
</contexte>
"""

_UNITES_DISSERTATION = r"""<bareme_d_unite>
Découpe la copie en unités : Introduction, chaque partie du développement (« Partie I »,
« Partie II »…), Conclusion. Attribue un crédit à chacune :
- plein — l'unité démontre : arguments enchaînés et reliés à la problématique, références
  exactes et exploitées, exemples précis (datés, localisés) qui servent l'argument ;
  introduction : amorce, termes définis et discutés, bornes, problématique, annonce du plan ;
  conclusion : réponse nette à la problématique.
- partiel — juste mais descriptif ou illustratif : juxtaposition plutôt que progression,
  références allusives, exemples cités sans être exploités, définitions qui ne servent pas.
- quasi_nul — récitation de cours ou catalogue de références sans lien avec le sujet.
- nul — contresens, hors-sujet, ou bluff : référence, citation ou donnée inventée, auteur
  ou titre faux, pensée d'un auteur tordue pour servir l'argument. Le bluff jette la
  défiance sur le reste de la copie : signale-le (champ bluff) à chaque occurrence.
- non_traitee — unité absente (copie inachevée, pas de conclusion).
</bareme_d_unite>
"""

_UNITES_SYNTHESE = r"""<bareme_d_unite>
Découpe la copie en unités : la question initiale (problématique), puis chaque partie ou
paragraphe de la confrontation. Attribue un crédit à chacune :
- plein — les auteurs sont confrontés sur une question précise : positions restituées avec
  leurs nuances, attributions nettes, convergences et divergences explicites.
- partiel — restitution juste mais juxtaposée, ou question trop générale, ou confrontation
  réduite à des différences de degré.
- quasi_nul — généralités qui pourraient s'appliquer à n'importe quel dossier.
- nul — contresens sur un texte, propos d'un auteur prêté à un autre, avis personnel ou
  connaissance extérieure au dossier. Une attribution fausse est un bluff : signale-la.
- non_traitee — unité absente.
</bareme_d_unite>
"""

_CRITERES_DISSERTATION = r"""<criteres>
Note ensuite la copie entière sur sept critères, par un entier de 0 à 10 ancré sur la
population réelle du concours : 0–2 copie résiduelle, 5 copie moyenne, 8 très bonne copie,
10 copie de tête, sans réserve. Le score /20 pondéré sera recalculé en aval : ne le calcule
pas toi-même.
1. Analyse du sujet (poids 15) — chaque terme défini et discuté (polysémie, forme du sujet),
   bornes spatiales, temporelles et disciplinaires ; les définitions servent la réflexion.
2. Problématique (poids 20) — une vraie mise en tension du sujet, distincte de son intitulé,
   effectivement traitée dans le développement.
3. Plan & argumentation (poids 25) — plan démonstratif et progressif, pas de juxtaposition ;
   connecteurs justes ; parties équilibrées ; transitions ; pas de plan préfabriqué.
4. Références & connaissances (poids 15) — références exactes (auteur, titre, date),
   précises et exploitées, pas seulement nommées ; aucune erreur d'attribution ; graphiques
   ou modèles exacts et au service du raisonnement.
5. Exemples (poids 10) — précis, datés, localisés, variés, exploités.
6. Expression & codes de l'exercice (poids 10) — orthographe, syntaxe, vocabulaire ;
   introduction et conclusion construites ; titres d'œuvres et alinéas ; pas de numérotation
   apparente quand le jury la proscrit.
7. Respect des consignes (poids 5) — longueur et forme imposées, documents fournis exploités
   sans être paraphrasés.
"""

_CRITERES_SYNTHESE = r"""<criteres>
Note ensuite la copie entière sur quatre critères également essentiels, par un entier de 0
à 10 (5 copie moyenne, 8 très bonne copie, 10 copie de tête). Le score /20 sera recalculé en
aval : ne le calcule pas toi-même. Ne retire aucun point pour la longueur : le nombre de mots
est compté et pénalisé en aval.
1. Respect des consignes (poids 25) — aucune appréciation personnelle ni connaissance
   extérieure au dossier ; tous les documents confrontés ; chaque auteur nommé.
2. Compréhension des textes (poids 25) — thèse et nuances de chaque auteur restituées, contexte
   et date pris en compte, aucun contresens ni anachronisme.
3. Qualité de l'expression (poids 25) — précision, syntaxe, orthographe, formulations qui
   attribuent nettement chaque idée à son auteur.
4. Composition & confrontation (poids 25) — problématique précise et propre au dossier,
   plan logique et progressif, questions non redondantes, confrontation et non juxtaposition.
"""

_CRITERE_FIDELITE = r"""Fidélité au rapport du jury — notée À PART sur 10, hors score qualité :
   les attendus, les définitions, les pistes et les mises en garde du rapport fourni sont
   reprises et exactes ; toute remarque attribuée au jury est traçable dans ce rapport.
"""

_FIN = r"""</criteres>

<note_finale>
Donne enfin note_jury : la note sur 20 que cette copie aurait obtenue, avant toute pénalité
chiffrée de longueur ou d'orthographe. Repères (rapports BCE 2025) : sous 5, copie inachevée,
hors sujet ou très lacunaire ; 6–9, problématisation partielle, plan qui ne répond pas, ou
juxtaposition ; 10–11, contrat méthodologique rempli mais traitement scolaire ou illustratif ;
12–13, enjeux compris, analyse inégale ; 14–15, compréhension fine, construction dialectique,
références pertinentes ; 16–17, références qui dialoguent, pensée maîtrisée ; au-delà, copie
de grande qualité, précise et personnelle. Calibre-toi sur le rapport quand il est fourni.
</note_finale>

<methode>
Lis la copie en entier, puis unité par unité. Vérifie chaque référence au lieu de la supposer
juste : un auteur, un titre ou une date faux est une erreur, une citation inventée un bluff.
Appuie chaque crédit, chaque note et chaque erreur critique sur un extrait court de la copie.
Compte les fautes d'orthographe et de syntaxe (champ fautes_orthographe). Avant de rendre le
verdict, vérifie que crédits, notes et note jury racontent la même copie.
</methode>

<sortie>
Réponds UNIQUEMENT via le format JSON imposé par la requête (output_config), sans texte avant
ni après : crédit par unité (champ questions, une entrée par unité, dans l'ordre de la copie),
notes de critères motivées, erreurs critiques, fautes_orthographe, note_jury, synthèse.
</sortie>"""


def systeme_redaction(
    concours: str, matiere: str, filiere: str, avec_rapport: bool, bareme: str
) -> str:
    """Prompt système du correcteur d'une dissertation (`dissertation`) ou d'une synthèse."""
    if bareme not in ("dissertation", "synthese"):
        raise ValueError(f"barème rédactionnel inconnu : {bareme!r}")
    entete = (
        f"Tu es correcteur au concours {concours}, épreuve de {matiere}, filière {filiere}. "
        "Tu notes une copie comme le ferait le jury de cette épreuve, avec son barème.\n\n"
    )
    dissertation = bareme == "dissertation"
    criteres = _CRITERES_DISSERTATION if dissertation else _CRITERES_SYNTHESE
    numero = len(POIDS_DISSERTATION if dissertation else POIDS_SYNTHESE) + 1
    fidelite = f"{numero}. {_CRITERE_FIDELITE}" if avec_rapport else ""
    unites = _UNITES_DISSERTATION if dissertation else _UNITES_SYNTHESE
    return entete + _CONTEXTE + "\n" + unites + "\n" + criteres + fidelite + _FIN


TACHE_REDACTION = """<tache>
Évalue la copie ci-dessus selon le barème du système, à l'aune du sujet (documents compris),
du programme ou du thème s'il est fourni et, s'il est fourni, du rapport du jury. Produis le
verdict structuré : crédit de chaque unité de la copie, notes de critères (et la fidélité au
rapport le cas échéant), erreurs critiques, fautes d'orthographe, note jury sur 20, synthèse.
</tache>"""
