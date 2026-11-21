# Les voies et les matières reprennent l'intitulé officiel du registre.
# La contrainte sur les banques évolue dans ses propres migrations de données.

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("catalog", "0014_suppression_fiches_hec")]

    operations = [
        migrations.AlterField(
            model_name="examcontext",
            name="filiere",
            field=models.CharField(max_length=128),
        ),
        migrations.AlterField(
            model_name="examcontext",
            name="matiere",
            field=models.CharField(max_length=128),
        ),
    ]
