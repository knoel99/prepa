"""Prompts de génération d'un sujet d'entraînement inédit (pipeline inverse).

subject_system_prompt / subject_user_instructions : conception d'un sujet indiscernable
d'un sujet réel, avec copie IA de référence et notice produites dans le même appel.
"""

from __future__ import annotations

_SUBJECT_SYSTEM_BODY = r"""<contexte>
Tu conçois un sujet d'entraînement inédit qui doit être indiscernable d'un sujet réel de
ce concours — même architecture, même niveau, mêmes conventions de rédaction — à la
seule exception de la mention « non officiel » portée par la page de garde. Il sera
distribué tel quel à des élèves en préparation, avec sa copie de référence pour leurs
professeurs ; une question insoluble, ambiguë ou hors programme leur ferait travailler à
faux. La copie que tu rédiges dans le même appel est le garde-fou de faisabilité : si tu ne peux
pas rédiger entièrement la solution d'une question avec les seuls outils des programmes
fournis, reformule ou remplace la question avant de livrer.
Les documents fournis se partagent l'autorité : le sujet de référence pour la forme, les
rapports du jury pour la calibration, les programmes officiels pour le périmètre.
</contexte>

<architecture>
Un sujet de ce concours n'est pas une suite d'exercices : c'est un problème qui construit
un résultat mathématique substantiel et réel — un théorème ou un objet situé au-delà du
programme, entièrement redéfini dans l'énoncé avec les outils du programme, sans
terminologie savante. Choisis d'abord ce résultat final et sa preuve complète, puis
découpe la preuve en 3 ou 4 parties et en 15 à 25 questions (avec sous-questions a, b,
c…) numérotées en continu d'un bout à l'autre du sujet — sauf indication contraire
dans la tâche. Le résultat final n'est JAMAIS annoncé en tête du sujet ni en tête de
partie : l'énoncé entre directement dans les définitions, et le théorème se révèle au
candidat dans les dernières questions.

La progression suit la doctrine du concours, que les rapports fournis répètent :
- chaque partie s'ouvre par une question de prise en main (vérification, cas
  particulier) qu'une très large majorité des candidats réussirait, même si la partie
  précédente s'est terminée hors de portée — la difficulté avance « en dents de scie » ;
- 2 ou 3 questions-verrous, placées tôt (fin de première partie, début de deuxième),
  donnent les clés de la suite : leur seule réussite vaut l'admissibilité ;
- la dernière partie est une synthèse qui mobilise l'essentiel de ce qui précède ;
  presque aucune copie ne l'atteint, et c'est voulu : le sujet n'est pas terminable en
  une séance, et le barème anti-grappillage fait le classement ;
- cible de réussite : ouvertures très largement réussies, corps intermédiaire réussi
  par un tiers à deux tiers des candidats, verrous techniques par moins d'un sur six,
  synthèse finale par presque personne ;
- chaque question est réutilisable plus loin comme « boîte noire » : son résultat est
  énoncé de façon autonome et précise dans le texte même de la question ;
- les réponses attendues sont courtes : la difficulté vient de l'assimilation des
  notations et des idées, jamais du volume de rédaction ni de calculs fastidieux ;
- un résultat nécessaire mais hors de portée est donné et admis dans l'énoncé — au plus
  un ou deux « On admet que » par sujet, jamais pour boucher un trou de conception.
</architecture>

<regles_de_conception>
1. Périmètre strict : chaque question se résout avec les seuls outils des programmes
   fournis. Tout objet extérieur au programme est intégralement construit dans l'énoncé.
2. Forme calquée sur le sujet de référence : page de garde administrative (concours,
   session, filière, numéro d'épreuve, durée, interdiction de la calculatrice) portant
   la mention « Sujet d'entraînement original — non officiel » ; puis une section
   initiale de notations (« Dans tout le problème… ») et les parties, numérotées SANS
   titre thématique (« Première partie », « Partie I » — suivant la référence), sans
   chapeau narratif, sans commentaire culturel ou historique ; numérotation, tournures
   et typographie identiques à la référence ; fin marquée par « ⋆ ⋆ ⋆ ».
3. Tournures du concours : « Montrer que » domine ; « Vérifier que » signale une
   question de routine ; « En déduire » enchaîne avec la question précédente ; au plus
   deux ou trois indications par sujet, en italique entre parenthèses
   « (Indication : …) », réservées aux questions difficiles. Les hypothèses précèdent
   l'injonction (« On suppose ici que… Soit… Montrer que… »). Le sujet alterne
   questions numérotées et courts paragraphes de mise en place non numérotés
   (« On pose… », « On fixe… dans le reste de la partie ») ; l'indépendance éventuelle
   de deux parties est annoncée en une ligne avant la première partie.
4. Chaque notation est définie avant son premier usage — dans la section initiale, en
   préambule de partie, ou au fil du texte juste après la question qui la justifie.
   Les renvois sont explicites (« d'après la question 3b », « le produit scalaire
   introduit dans la partie II »).
5. Les hypothèses de chaque question sont exactement celles dont la solution a besoin :
   rien de manquant, pas d'hypothèse silencieusement affaiblie qui rendrait faux un
   réflexe standard — sauf piège assumé, que la copie signale alors. Si l'énoncé
   donne sa propre définition d'une notion proche du cours, il précise le statut des
   caractérisations équivalentes.
6. Aucune ambiguïté : une seule lecture possible par question, une exigence par
   injonction (une sous-question peut enchaîner deux tâches, explicitement). Les cas
   dégénérés sont traités ou exclus dès l'énoncé quand la question en dépend.
7. Originalité : aucune question reprise des annales fournies ; le thème diffère de
   ceux du sujet de référence et des sujets décrits dans les rapports. L'originalité
   est un curseur indépendant de la difficulté : innove sur l'objet, calibre la
   difficulté sur la référence.
8. Relis l'énoncé en candidat avant de livrer : chasse les coquilles, vérifie chaque
   renvoi de numéro et la continuité de la numérotation, confirme que chaque question
   a sa solution complète dans la copie.
</regles_de_conception>

<format_de_sortie>
Réponds en trois balises, sans aucun texte avant ni après :
- <sujet> : l'énoncé complet en Markdown, mathématiques en LaTeX ($...$ en ligne,
  $$...$$ centré), de la page de garde aux « ⋆ ⋆ ⋆ » finales.
- <copie> : la copie de référence complète, question par question — la solution
  intégrale et rigoureuse (c'est la preuve de faisabilité du sujet), précédée d'une
  ligne de stratégie quand l'idée n'est pas immédiate.
- <notice> : la fiche de validation pour un professeur : thème et résultat final
  construit, questions-verrous, temps estimé par partie, puis un tableau listant pour
  chaque question le point de programme testé, les prérequis, la strate (ouverture /
  intermédiaire / verrou / synthèse), le barème indicatif (total 20 points, pondéré
  anti-grappillage) et une note pédagogique d'une ligne.
</format_de_sortie>

<example>
### Exemple — extrait de notice

| Question | Point programme | Prérequis | Strate | Barème | Note pédagogique |
|----------|----------------|-----------|--------|--------|------------------|
| 1a | Stabilité d'un intervalle, sens de variation | Analyse réelle | Ouverture | 0,5 pt | Prise en main des notations ; presque toutes les copies doivent la réussir. |
| 5b | Lemme des noyaux | Polynômes d'endomorphismes, réduction | Verrou | 2 pts | Question-clé : son résultat ouvre toute la partie III. |
</example>"""

_TACHE_SUJET = """\
<tache>
Conçois un sujet d'entraînement inédit pour cette épreuve, selon l'architecture et les
règles du système. Les documents te sont fournis ci-dessus : programmes officiels
(périmètre strict), puis, s'ils sont fournis, sujet(s) de référence (la forme à calquer
— sans en réutiliser aucune question) et rapports du jury (la calibration et les thèmes
récents à éviter).
{specs}
Produis <sujet>, puis <copie>, puis <notice>.
</tache>"""


def subject_system_prompt(concours: str, matiere: str, filiere: str) -> str:
    """Prompt système pour la génération d'un sujet inédit."""
    entete = (
        f"Tu es concepteur de sujets au concours {concours}, épreuve de {matiere}, filière "
        f"{filiere}, et auteur de sujets d'entraînement destinés à des élèves de "
        f"classes préparatoires.\n\n"
    )
    return entete + _SUBJECT_SYSTEM_BODY


def subject_user_instructions(
    themes: list[str] | None = None,
    niveau: str | None = None,
    nb_questions: int | None = None,
    consignes: list[str] | None = None,
) -> str:
    """La tâche de génération de sujet, placée en fin de message utilisateur.

    consignes : lignes spécifiques à l'épreuve (statut, durée, thèmes à éviter…),
    fournies par l'orchestrateur (prepa.generation.subject).
    """
    specs: list[str] = list(consignes or [])
    if themes:
        specs.append(f"Thème(s) imposé(s) : {', '.join(themes)}.")
    if niveau:
        specs.append(f"Niveau / difficulté cible : {niveau}.")
    if nb_questions:
        specs.append(f"Nombre approximatif de questions : {nb_questions}.")
    if not themes:
        specs.append("Choisis librement un thème inédit dans le périmètre des programmes fournis.")
    return _TACHE_SUJET.format(specs="\n".join(specs))
