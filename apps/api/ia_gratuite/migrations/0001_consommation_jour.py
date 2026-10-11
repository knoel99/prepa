from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("comptes", "0004_jeton_reinitialisation"),
    ]

    operations = [
        migrations.CreateModel(
            name="ConsommationJour",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("jour", models.DateField()),
                ("portee", models.CharField(max_length=16)),
                ("compte", models.CharField(blank=True, default="", max_length=64)),
                ("appels", models.PositiveIntegerField(default=0)),
            ],
            options={
                "db_table": "auth_ia_gratuite_jour",
                "constraints": [
                    models.UniqueConstraint(
                        fields=("jour", "portee", "compte"),
                        name="auth_ia_gratuite_jour_unique",
                    )
                ],
            },
        ),
    ]
