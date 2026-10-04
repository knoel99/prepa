from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0006_examcontext_cles_copies"),
    ]

    operations = [
        migrations.AlterField(
            model_name="examcontext",
            name="filiere",
            field=models.CharField(max_length=40),
        ),
    ]
