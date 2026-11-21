# Compteur de vues retiré du site. Rien à exporter : `VueEpreuve` ne garde qu'un HMAC
# sur une fenêtre de 30 minutes, `nb_vues` un total. La table part avec son modèle :
# sinon sa clé étrangère bloquerait la suppression d'une fiche déjà vue.
#
# La colonne `nb_vues`, elle, ne quitte que l'état Django. Render lance `migrate` au
# build, pendant que l'instance précédente sert encore le trafic : son code lit
# `nb_vues` dans toutes les requêtes sur les fiches, et répondrait 500 sans la colonne
# (jusqu'à la fin du déploiement, ou durablement si le build échoue après `migrate`).
# `db_default` remplit la colonne pour les lignes que le nouveau code insère sans elle.
# ponytail : colonne orpheline en base — la supprimer (`RunSQL` DROP COLUMN) dans la PR
# de nettoyage qui suit l'export (docs/POSTGRES-ET-EXPORT.md).

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0015_libelles_longs"),
    ]

    operations = [
        migrations.DeleteModel(name="VueEpreuve"),
        migrations.AlterField(
            model_name="examcontext",
            name="nb_vues",
            field=models.PositiveIntegerField(default=0, db_default=0),
        ),
        migrations.SeparateDatabaseAndState(
            state_operations=[migrations.RemoveField(model_name="examcontext", name="nb_vues")],
        ),
    ]
