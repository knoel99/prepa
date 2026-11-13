# Suppression des 9 anciennes fiches « HEC » 2025, renommées en épreuves BCE (#328).
#
# Depuis #328, l'alias d'identité (`catalog/alias_identite.py`) rattache les objets R2
# `annales/hec/ecg/…` à la fiche BCE et le front redirige les anciens slugs en 308
# (`apps/web/src/lib/redirections.ts`, vérifié en ligne). Les lignes HEC, vidées par
# `sync_catalog_from_r2` mais gardées, restaient dans les listes du catalogue.
#
# Une ligne n'est supprimée que si rien n'y est rattaché : aucune `GeneratedCopy`
# (donc aucune validation de corrigé), aucun fil ni « Modifier » de discussion (liés
# par slug, sans clé étrangère). Son compteur `nb_vues` est reporté sur la fiche BCE :
# c'est la même épreuve, et l'ancien slug n'a pu compter des vues que tant que la
# fiche BCE n'existait pas (l'alias la sert avant la ligne directe), donc sans double
# compte. Sans fiche BCE pour recevoir des vues, la ligne est gardée. Les lignes
# `VueEpreuve` (déduplication sur 30 min, purgées au fil de l'eau) partent avec la
# fiche. Une ligne gardée est signalée sur la sortie de `migrate`.
#
# Liste figée (une migration ne lit pas une table qui peut évoluer) ; `test_bce`
# vérifie qu'elle est exactement la partie HEC d'`ALIAS_IDENTITE`. Idempotente :
# une ligne absente est sautée.

from django.db import migrations
from django.db.models import F

ANCIENS_SLUGS_HEC = {
    "hec_ecg_maths-approfondies_2025": "bce_ecg_maths-approfondies-essec-hec_2025",
    "hec_ecg_maths-2-approfondies_2025": "bce_ecg_maths-2-approfondies-escp-hec_2025",
    "hec_ecg_maths-appliquees_2025": "bce_ecg_maths-appliquees-essec-hec_2025",
    "hec_ecg_maths-2-appliquees_2025": "bce_ecg_maths-2-appliquees-essec_2025",
    "hec_ecg_culture-generale_2025": "bce_ecg_culture-generale-emlyon-hec_2025",
    "hec_ecg_esh_2025": "bce_ecg_esh-essec-hec_2025",
    "hec_ecg_hggmc_2025": "bce_ecg_hggmc-essec_2025",
    "hec_ecg_synthese-de-textes_2025": "bce_ecg_synthese-de-textes-escp-hec_2025",
    "hec_ecg_management_2025": "bce_ect_management-hec_2025",
}


def supprimer_fiches_hec(apps, schema_editor, ecrire=print):
    ExamContext = apps.get_model("catalog", "ExamContext")
    GeneratedCopy = apps.get_model("catalog", "GeneratedCopy")
    DiscussionThread = apps.get_model("discussions", "DiscussionThread")
    ModificationHumaine = apps.get_model("discussions", "ModificationHumaine")

    for ancien, nouveau in sorted(ANCIENS_SLUGS_HEC.items()):
        fiche = ExamContext.objects.filter(slug=ancien).first()
        if fiche is None:
            continue
        cible = ExamContext.objects.filter(slug=nouveau).first()
        raisons = []
        if GeneratedCopy.objects.filter(epreuve_id=fiche.pk).exists():
            raisons.append("copies rattachées")
        if (
            DiscussionThread.objects.filter(epreuve_slug=ancien).exists()
            or ModificationHumaine.objects.filter(epreuve_slug=ancien).exists()
        ):
            raisons.append("discussions rattachées")
        if fiche.nb_vues and cible is None:
            raisons.append(f"{fiche.nb_vues} vue(s) sans fiche {nouveau}")
        if raisons:
            ecrire(f"  fiche {ancien} gardée : {', '.join(raisons)}")
            continue
        if fiche.nb_vues:
            ExamContext.objects.filter(pk=cible.pk).update(nb_vues=F("nb_vues") + fiche.nb_vues)
        fiche.delete()
        ecrire(f"  fiche {ancien} supprimée ({fiche.nb_vues} vue(s) reportée(s) sur {nouveau})")


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0013_concours_centrale_supelec"),
        ("discussions", "0007_suppression_fonctions"),
    ]

    operations = [
        migrations.RunPython(supprimer_fiches_hec, migrations.RunPython.noop),
    ]
