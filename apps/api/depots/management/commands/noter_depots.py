"""Consomme la file des dépôts.

Défaut : le placeholder (`depots.notation`), aucun appel modèle. Un vrai juge
se branche par `BELLECOPIE_NOTATEUR_DEPOT` ou `settings.NOTATEUR_DEPOT`
(voir le docstring de `depots.notation`).

Avec `DEPOT_PLANIFICATION=file`, la requête HTTP ne note pas : cette commande
le fait. Gunicorn coupe à 60 s ; un modèle lent doit passer par ici, pas par
`inline`.
"""

from __future__ import annotations

from django.core.management.base import BaseCommand

from depots.models import STATUT_COURS, STATUT_ECHEC, STATUT_FILE, Depot
from depots.notation import noter_depot


class Command(BaseCommand):
    help = (
        "Note les dépôts en file (placeholder par défaut, ou NOTATEUR_DEPOT). "
        "À lancer quand DEPOT_PLANIFICATION=file."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            "--relancer",
            action="store_true",
            help="Reprend aussi les dépôts en échec.",
        )
        parser.add_argument(
            "--debloquer",
            action="store_true",
            help="Remet en file les dépôts restés « en cours » (processus interrompu).",
        )

    def handle(self, *args, **options):
        if options["debloquer"]:
            remis = Depot.objects.filter(statut=STATUT_COURS).update(statut=STATUT_FILE, erreur="")
            self.stdout.write(f"{remis} dépôt(s) remis en file.")
        statuts = [STATUT_FILE]
        if options["relancer"]:
            statuts.append(STATUT_ECHEC)
        identifiants = list(
            Depot.objects.filter(statut__in=statuts).order_by("id").values_list("id", flat=True)
        )
        comptes = {"note": 0, "echec": 0, "ignore": 0}
        for identifiant in identifiants:
            resultat = noter_depot(identifiant, relancer=options["relancer"])
            comptes[resultat] = comptes.get(resultat, 0) + 1
        self.stdout.write(
            f"{comptes['note']} noté(s), {comptes['echec']} échec(s), "
            f"{comptes['ignore']} ignoré(s)."
        )
