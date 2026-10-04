from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0007_examcontext_filiere_composee"),
    ]

    operations = [
        migrations.AddField(
            model_name="examcontext",
            name="cles_annales",
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.AddField(
            model_name="examcontext",
            name="filieres_liees",
            field=models.JSONField(blank=True, default=list),
        ),
    ]
