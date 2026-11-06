"""Nature de la ligne publiée : copie IA, corrigé brut ou corrigé guidé.

Reprise : toutes les lignes existantes passent en `copie` (défaut de la colonne).
`avec_rapport_jury` n'est pas touché et reste l'indicateur de provenance.
L'unicité passe de (épreuve, provider) à (épreuve, provider, nature).
"""

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0009_verification_et_validation"),
    ]

    operations = [
        migrations.AddField(
            model_name="generatedcopy",
            name="nature",
            field=models.CharField(
                choices=[
                    ("copie", "copie IA"),
                    ("corrige_brut", "corrigé brut"),
                    ("corrige_guide", "corrigé guidé"),
                ],
                default="copie",
                max_length=16,
            ),
        ),
        migrations.AlterUniqueTogether(
            name="generatedcopy",
            unique_together={("epreuve", "provider", "nature")},
        ),
    ]
