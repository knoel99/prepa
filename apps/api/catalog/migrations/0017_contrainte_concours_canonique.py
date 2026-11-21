# Recrée la contrainte avec les jetons ajoutés à `LIBELLES_CONCOURS` depuis 0013
# (agrégation, CAPES, INSP, IEP, BEL, ENM, Geipi Polytech, Concours général, DNB).
# Pas d'étape de données, à la différence de 0013 : `ExamContext.save()` et l'import
# en lot du registre (`fiches_registre`) passent déjà par `concours_canonique`, donc
# aucune ligne ne porte un de ces jetons. Sur Postgres, `AddConstraint` le vérifie :
# une ligne fautive ferait échouer `migrate` au build, avant toute bascule.

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0016_suppression_compteur_vues"),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name="examcontext",
            name="catalogue_epreuve_concours_canonique",
        ),
        migrations.AddConstraint(
            model_name="examcontext",
            constraint=models.CheckConstraint(
                condition=models.Q(
                    (
                        "concours__in",
                        (
                            "agregation",
                            "agro-veto",
                            "ats",
                            "banque-pt",
                            "bce",
                            "bel",
                            "capes",
                            "ccinp",
                            "centrale",
                            "centrale-supelec",
                            "concours-general",
                            "dnb",
                            "e3a-polytech",
                            "ecricome",
                            "enm",
                            "ens",
                            "g2e",
                            "geipi-polytech",
                            "hec",
                            "iep",
                            "insp",
                            "mines",
                            "mines-ponts",
                            "x",
                            "x-ens",
                        ),
                    ),
                    _negated=True,
                ),
                name="catalogue_epreuve_concours_canonique",
            ),
        ),
    ]
