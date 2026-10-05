"""Qui peut écrire. La lecture reste ouverte à tous."""

from __future__ import annotations

from rest_framework.permissions import SAFE_METHODS, BasePermission


def est_staff(user) -> bool:
    return bool(user and user.is_authenticated and user.is_active and user.is_staff)


class LectureOuverteEcritureCompte(BasePermission):
    """GET libre ; POST et DELETE demandent un compte actif (jeton, #89)."""

    def has_permission(self, request, view) -> bool:
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        return bool(user and user.is_authenticated and user.is_active)


class AuteurOuStaff(BasePermission):
    """Le soft-delete appartient à l'auteur du contenu ou au staff."""

    message = "Seul l'auteur ou l'équipe de modération peut supprimer ce contenu."

    def has_object_permission(self, request, view, obj) -> bool:
        if request.method in SAFE_METHODS:
            return True
        if est_staff(request.user):
            return True
        return obj.auteur_id is not None and obj.auteur_id == request.user.pk


class StaffSeulement(BasePermission):
    message = "Réservé à l'équipe de modération."

    def has_permission(self, request, view) -> bool:
        return est_staff(request.user)
