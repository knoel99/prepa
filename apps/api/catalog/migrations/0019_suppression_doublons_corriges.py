# Suppression des 25 fiches créées pour des corrigés publiés sous d'autres libellés que
# ceux du registre (ENS de Cachan pour ENS Rennes, CentraleSupélec pour Centrale-Supélec,
# Mathématiques pour Maths, SVT sur documents pour SVT…).
#
# La publication recalcule la clé `corriges/<slug>/` depuis les libellés de la méta du
# dépôt public ; `sync_catalog_from_r2` créait pour ces clés une fiche sans sujet ni
# rapport, et la fiche du registre restait sans corrigé. Les méta sont alignées
# (knoel99/corriges-concours#950 et #951) : la fiche du registre reçoit le corrigé. Les
# anciennes clés restent sur R2 ; l'alias d'identité (`ALIAS_DOUBLONS_CORRIGES`) les
# rattache à la fiche du registre, qui les a déjà, donc le déploiement ne recrée pas les
# doublons. Le front redirige leurs adresses en 308 (`apps/web/src/lib/redirections.ts`).
#
# Un doublon n'est supprimé que si rien ne s'y perd : la fiche du registre existe et a
# déjà une ligne de chaque nature que porte le doublon, aucune validation n'est rattachée
# à ses lignes, aucun fil ni « Modifier » de discussion (liés par slug, sans clé
# étrangère). Ses lignes, en double de celles de la fiche du registre, partent avec lui.
# Un doublon gardé est signalé sur la sortie de `migrate`.
#
# Liste figée (une migration ne lit pas une table qui peut évoluer) ; `test_doublons_corriges`
# vérifie qu'elle est exactement `ALIAS_DOUBLONS_CORRIGES`. Idempotente : une ligne absente
# est sautée.

from django.db import migrations

DOUBLONS = {
    "agro-veto_bcpst_svt-sur-documents_2016": "agro-veto_bcpst_svt_2016",
    "agro-veto_bcpst_svt-sur-documents_2017": "agro-veto_bcpst_svt_2017",
    "agro-veto_bcpst_svt-sur-documents_2018": "agro-veto_bcpst_svt_2018",
    "agro-veto_bcpst_sciences-de-la-vie-et-de-la-terre_2019": "agro-veto_bcpst_svt_2019",
    "agro-veto_bcpst_sciences-de-la-vie-et-de-la-terre_2020": "agro-veto_bcpst_svt_2020",
    "agro-veto_bcpst_sciences-de-la-vie-et-de-la-terre_2021": "agro-veto_bcpst_svt_2021",
    "ens-de-cachan_d1_composition-dordre-economique_2012": (
        "ens-rennes_d1_composition-dordre-economique_2012"
    ),
    "ens-de-cachan_d1_droit-civil_2012": "ens-rennes_d1_droit-civil_2012",
    "ens-de-cachan_d1_droit-commercial_2012": "ens-rennes_d1_droit-commercial_2012",
    "ens-de-cachan_d1_droit-public_2012": "ens-rennes_d1_droit-public_2012",
    "ens-de-cachan_d1_composition-dordre-economique_2013": (
        "ens-rennes_d1_composition-dordre-economique_2013"
    ),
    "ens-de-cachan_d1_droit-civil_2013": "ens-rennes_d1_droit-civil_2013",
    "ens-de-cachan_d1_droit-commercial_2013": "ens-rennes_d1_droit-commercial_2013",
    "ens-de-cachan_d1_droit-public_2013": "ens-rennes_d1_droit-public_2013",
    "ccinp_pc_mathematiques_2024": "ccinp_pc_maths_2024",
    "ccinp_psi_sciences-industrielles-de-lingenieur_2024": "ccinp_psi_sciences-industrielles_2024",
    "ccinp_psi_sciences-industrielles-de-lingenieur_2025": "ccinp_psi_sciences-industrielles_2025",
    "centralesupelec_mpi_physique-chimie-2_2024": "centrale-supelec_mpi_physique-chimie-2_2024",
    "centralesupelec_mpi_physique-chimie-2_2025": "centrale-supelec_mpi_physique-chimie-2_2025",
    "centrale-supelec_pc_mathematiques-1_2024": "centrale-supelec_pc_maths-1_2024",
    "centrale-supelec_pc_mathematiques-1_2025": "centrale-supelec_pc_maths-1_2025",
    "centrale-supelec_pc_mathematiques-2_2024": "centrale-supelec_pc_maths-2_2024",
    "centrale-supelec_pc_mathematiques-2_2025": "centrale-supelec_pc_maths-2_2025",
    "centralesupelec_pc_physique-2_2024": "centrale-supelec_pc_physique-2_2024",
    "centralesupelec_pc_physique-2_2025": "centrale-supelec_pc_physique-2_2025",
}


def supprimer_doublons(apps, schema_editor, ecrire=print):
    ExamContext = apps.get_model("catalog", "ExamContext")
    GeneratedCopy = apps.get_model("catalog", "GeneratedCopy")
    ValidationCorrige = apps.get_model("catalog", "ValidationCorrige")
    DiscussionThread = apps.get_model("discussions", "DiscussionThread")
    ModificationHumaine = apps.get_model("discussions", "ModificationHumaine")

    for doublon, registre in sorted(DOUBLONS.items()):
        fiche = ExamContext.objects.filter(slug=doublon).first()
        if fiche is None:
            continue
        cible = ExamContext.objects.filter(slug=registre).first()
        raisons = []
        if cible is None:
            raisons.append(f"fiche {registre} absente")
        else:
            natures = set(
                GeneratedCopy.objects.filter(epreuve_id=fiche.pk).values_list("nature", flat=True)
            )
            tenues = set(
                GeneratedCopy.objects.filter(epreuve_id=cible.pk).values_list("nature", flat=True)
            )
            if natures - tenues:
                raisons.append(f"{', '.join(sorted(natures - tenues))} absent de {registre}")
        if ValidationCorrige.objects.filter(copie__epreuve_id=fiche.pk).exists():
            raisons.append("validations rattachées")
        if (
            DiscussionThread.objects.filter(epreuve_slug=doublon).exists()
            or ModificationHumaine.objects.filter(epreuve_slug=doublon).exists()
        ):
            raisons.append("discussions rattachées")
        if raisons:
            ecrire(f"  fiche {doublon} gardée : {', '.join(raisons)}")
            continue
        lignes = GeneratedCopy.objects.filter(epreuve_id=fiche.pk).count()
        fiche.delete()
        ecrire(f"  fiche {doublon} supprimée ({lignes} ligne(s) en double de {registre})")


class Migration(migrations.Migration):
    dependencies = [
        ("catalog", "0018_suppression_empreinte_r2"),
        ("discussions", "0007_suppression_fonctions"),
    ]

    operations = [
        migrations.RunPython(supprimer_doublons, migrations.RunPython.noop),
    ]
