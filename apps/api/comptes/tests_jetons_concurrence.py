"""Deux demandes de lien simultanées pour le même compte : un seul lien reste ouvert.

Rejoue sur le vrai code le contre-exemple de tests/formel/test_jetons_modele.py :
la demande A a fait son UPDATE et son INSERT, et n'a pas encore validé ; la demande B
fait son UPDATE dans cette fenêtre. Sans verrou sur le compte, B ne voit pas le lien
de A (READ COMMITTED) et les deux liens restent valables.

Postgres seulement : SQLite sérialise les écritures et ignore select_for_update.
"""

from __future__ import annotations

import threading
import time
from unittest import mock, skipUnless

from django.contrib.auth import get_user_model
from django.db import connection
from django.test import TransactionTestCase

from comptes import jeton_email, jeton_mdp
from comptes.models import JetonReinitialisation, JetonVerificationEmail

User = get_user_model()
FENETRE_S = 0.6


@skipUnless(connection.vendor == "postgresql", "concurrence réelle : Postgres requis")
class EmissionsSimultaneesTests(TransactionTestCase):
    def _deux_demandes(self, module, modele):
        user = User.objects.create_user("ada@ac-paris.fr", "ada@ac-paris.fr", "x" * 12)
        creer = modele.objects.create
        premier = threading.Event()

        def creer_puis_attendre(**champs):
            ligne = creer(**champs)
            if not premier.is_set():
                premier.set()
                time.sleep(FENETRE_S)  # A garde son INSERT non validé
            return ligne

        erreurs: list[BaseException] = []

        def demande():
            try:
                module.emettre_jeton(User.objects.get(pk=user.pk))
            except BaseException as exc:  # remonté dans le fil principal
                erreurs.append(exc)
            finally:
                connection.close()

        with mock.patch.object(modele.objects, "create", side_effect=creer_puis_attendre):
            a = threading.Thread(target=demande)
            a.start()
            self.assertTrue(premier.wait(5))
            b = threading.Thread(target=demande)  # B arrive dans la fenêtre de A
            b.start()
            a.join(10)
            b.join(10)
        self.assertEqual(erreurs, [])
        self.assertEqual(modele.objects.filter(user=user).count(), 2)
        return modele.objects.filter(user=user, utilise_le__isnull=True).count()

    def test_reinitialisation_un_seul_lien_ouvert(self):
        self.assertEqual(self._deux_demandes(jeton_mdp, JetonReinitialisation), 1)

    def test_verification_email_un_seul_lien_ouvert(self):
        self.assertEqual(self._deux_demandes(jeton_email, JetonVerificationEmail), 1)
