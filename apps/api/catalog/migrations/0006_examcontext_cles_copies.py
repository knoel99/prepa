from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0005_examcontext_chemins_markdown"),
    ]

    operations = [
        migrations.AddField(
            model_name="examcontext",
            name="cles_copies",
            field=models.JSONField(blank=True, default=list),
        ),
    ]
