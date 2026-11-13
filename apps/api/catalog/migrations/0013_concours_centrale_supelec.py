# Libellé « Centrale-Supélec » (slug `centrale-supelec`, celui du registre) au lieu de
# « CentraleSupélec » (slug `centralesupelec`) : le segment `centrale-supelec` devient,
# comme `ens` (ajouté après 0011) et `bce` / `ecricome` (registre commerce), une valeur
# que la contrainte refuse. On pose d'abord le libellé canonique sur les lignes qui
# portent encore un de ces segments (même règle que 0011 : en cas de doublon
# d'identité, les copies vont à la ligne canonique).

from django.db import migrations, models

# Jetons que la contrainte de 0011 ne refusait pas encore.
_NOUVEAUX = ("bce", "centrale-supelec", "ecricome", "ens")


def normaliser_concours(apps, schema_editor):
    ExamContext = apps.get_model("catalog", "ExamContext")
    GeneratedCopy = apps.get_model("catalog", "GeneratedCopy")
    from catalog.concours import concours_canonique

    for epreuve in ExamContext.objects.filter(concours__in=_NOUVEAUX).iterator():
        canon = concours_canonique(epreuve.concours)
        if canon == epreuve.concours:
            continue
        conflit = (
            ExamContext.objects.filter(
                concours=canon,
                filiere=epreuve.filiere,
                matiere=epreuve.matiere,
                annee=epreuve.annee,
            )
            .exclude(pk=epreuve.pk)
            .first()
        )
        if conflit is None:
            epreuve.concours = canon
            epreuve.save(update_fields=["concours"])
            continue
        for copie in GeneratedCopy.objects.filter(epreuve_id=epreuve.pk):
            if GeneratedCopy.objects.filter(
                epreuve_id=conflit.pk,
                provider=copie.provider,
                nature=copie.nature,
            ).exists():
                continue
            copie.epreuve_id = conflit.pk
            copie.save(update_fields=["epreuve"])
        epreuve.delete()


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0012_vues_epreuve"),
    ]

    operations = [
        migrations.RunPython(normaliser_concours, migrations.RunPython.noop),
        migrations.RemoveConstraint(
            model_name="examcontext",
            name="catalogue_epreuve_concours_canonique",
        ),
        migrations.AddConstraint(
            model_name="examcontext",
            constraint=models.CheckConstraint(
                condition=~models.Q(
                    concours__in=(
                        "agro-veto",
                        "ats",
                        "banque-pt",
                        "bce",
                        "ccinp",
                        "centrale",
                        "centrale-supelec",
                        "e3a-polytech",
                        "ecricome",
                        "ens",
                        "g2e",
                        "hec",
                        "mines",
                        "mines-ponts",
                        "x",
                        "x-ens",
                    )
                ),
                name="catalogue_epreuve_concours_canonique",
            ),
        ),
    ]
