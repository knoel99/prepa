"""Profil étudiant (extension du User Django).

Le User standard de Django porte l'authentification ; le Profile porte les attributs
métier (filière de prépa, consentement RGPD). L'abonnement et les quotas vivront dans
les apps `billing`/`quotas` à l'incrément 2.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models


class Profile(models.Model):
    FILIERES = [
        ("MPSI", "MPSI"),
        ("MP", "MP"),
        ("PCSI", "PCSI"),
        ("PC", "PC"),
        ("PTSI", "PTSI"),
        ("PT", "PT"),
        ("PSI", "PSI"),
        ("BCPST", "BCPST"),
        ("autre", "Autre"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    filiere = models.CharField(max_length=10, choices=FILIERES, blank=True)
    rgpd_consent_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Profil de {self.user}"
