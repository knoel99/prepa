"""Retire le modèle Document (PDF en BinaryField + Markdown OCR).

La V1 sert les sujets et rapports via ExamContext.sujet_url / rapport_url
(banque d'origine) et le Markdown des copies via GeneratedCopy.contenu.
La table catalogue_document est abandonnée : les blobs ne sont pas recopiés.
Les URL officielles vivent déjà sur l'épreuve depuis 0003.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0003_examcontext_urls_officielles"),
    ]

    operations = [
        migrations.DeleteModel(name="Document"),
    ]
