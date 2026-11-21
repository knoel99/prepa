# Compteur de vues retiré du site. Rien à exporter : `VueEpreuve` ne garde qu'un HMAC
# sur une fenêtre de 30 minutes, `nb_vues` un total. La table part avec son modèle :
# sinon sa clé étrangère bloquerait la suppression d'une fiche déjà vue.

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0015_libelles_longs"),
    ]

    operations = [
        migrations.DeleteModel(name="VueEpreuve"),
        migrations.RemoveField(model_name="examcontext", name="nb_vues"),
    ]
