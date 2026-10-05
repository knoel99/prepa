"""Rédacteur du chat (issue #87). Hors-ligne : aucun appel réseau."""

from __future__ import annotations

import os
from unittest import mock

from django.test import SimpleTestCase, override_settings

from discussions.redacteur import RedactionImpossible, rediger

_SANS_FOURNISSEUR = {"BELLECOPIE_REDACTEUR_IA": "", "ANTHROPIC_API_KEY": ""}


class RedacteurTests(SimpleTestCase):
    @mock.patch.dict(os.environ, _SANS_FOURNISSEUR)
    @override_settings(REDACTEUR_IA=None)
    def test_hors_ligne_la_demande_est_le_texte(self):
        self.assertEqual(
            rediger(demande="  Soit f continue.  ", origine="ancien"),
            "Soit f continue.",
        )

    @override_settings(REDACTEUR_IA=lambda demande, origine: f"{origine} / {demande}")
    def test_fournisseur_injecte(self):
        self.assertEqual(rediger(demande="neuf", origine="ancien"), "ancien / neuf")

    def test_fournisseur_en_echec(self):
        def casse(*, demande: str, origine: str) -> str:
            raise RuntimeError(demande or origine)

        with override_settings(REDACTEUR_IA=casse), self.assertRaises(RedactionImpossible):
            rediger(demande="x", origine="")

    @mock.patch.dict(
        os.environ,
        {"BELLECOPIE_REDACTEUR_IA": "anthropic", "ANTHROPIC_API_KEY": "sk-test"},
    )
    @mock.patch("discussions.redacteur._anthropic", return_value="  texte ia  ")
    @override_settings(REDACTEUR_IA=None)
    def test_anthropic_seulement_si_le_mode_est_demande(self, appel):
        self.assertEqual(rediger(demande="consigne", origine="bloc"), "texte ia")
        appel.assert_called_once_with("sk-test", demande="consigne", origine="bloc")

    @mock.patch.dict(os.environ, {"BELLECOPIE_REDACTEUR_IA": "", "ANTHROPIC_API_KEY": "sk-test"})
    @override_settings(REDACTEUR_IA=None)
    def test_la_cle_seule_ne_suffit_pas(self):
        self.assertEqual(rediger(demande="consigne", origine="bloc"), "consigne")
