"""Discussions : lecture publique, écriture par compte, soft-delete, signalement staff.

SQLite, zéro réseau. Le secret du front est celui de `manage.py test`.
"""

from __future__ import annotations

from unittest import mock

from catalog.models import ExamContext, GeneratedCopy
from comptes.postgres import SCHEMA_CATALOGUE, schema_pour_table
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from discussions.models import (
    CONTENU_MAX,
    CORPS_MAX,
    DEMANDE_MAX,
    REDACTEUR_IA,
    REDACTEUR_PERSONNE,
    ROLE_IA,
    ROLE_PERSONNE,
    DiscussionMessage,
    DiscussionThread,
    MessageRedactionIa,
    ModificationHumaine,
    RedactionIa,
)
from discussions.redacteur import RedactionImpossible
from discussions.views import EcritureDiscussion, EcritureRedactionIa

User = get_user_model()

SLUG = "x-ens_mp_maths-a_2022"
BASE = "/api/catalog/discussions"


class _Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        ExamContext.objects.create(
            concours="X-ENS", filiere="MP", matiere="Maths A", annee=2022, slug=SLUG
        )
        cls.ada = User.objects.create_user("ada@example.com", "ada@example.com", "x" * 12)
        cls.bob = User.objects.create_user("bob@example.com", "bob@example.com", "x" * 12)
        cls.staff = User.objects.create_user(
            "modo@example.com", "modo@example.com", "x" * 12, is_staff=True
        )

    def setUp(self):
        cache.clear()  # compteurs de throttling
        self.client = APIClient()

    def _entetes(self, user=None, *, secret=True) -> dict:
        entetes = {}
        if secret:
            entetes["HTTP_X_BELLECOPIE_FRONT"] = settings.BELLECOPIE_FRONT_SECRET
        if user is not None:
            entetes["HTTP_AUTHORIZATION"] = f"Bearer {AccessToken.for_user(user)}"
        return entetes

    def get(self, chemin, user=None, **kw):
        return self.client.get(chemin, **self._entetes(user, **kw))

    def post(self, chemin, donnees, user=None, **kw):
        return self.client.post(chemin, donnees, format="json", **self._entetes(user, **kw))

    def delete(self, chemin, user=None):
        return self.client.delete(chemin, **self._entetes(user))

    def patch(self, chemin, donnees, user=None):
        return self.client.patch(chemin, donnees, format="json", **self._entetes(user))

    def creer_fil(self, user=None, titre="Question 3 : convergence", corps="Pourquoi ?"):
        reponse = self.post(
            f"{BASE}/epreuves/{SLUG}/", {"titre": titre, "corps": corps}, user or self.ada
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        return reponse.json()


class LecturePubliqueTests(_Base):
    def test_lecture_sans_compte(self):
        fil = self.creer_fil()
        liste = self.get(f"{BASE}/epreuves/{SLUG}/")
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(liste["Cache-Control"], "no-store")
        self.assertEqual(liste.json()["count"], 1)
        ligne = liste.json()["results"][0]
        self.assertEqual(ligne["id"], fil["id"])
        self.assertEqual(ligne["epreuve_slug"], SLUG)
        self.assertEqual(ligne["auteur_id"], self.ada.pk)
        self.assertEqual(ligne["nb_messages"], 1)

        detail = self.get(f"{BASE}/fils/{fil['id']}/")
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(detail.json()["titre"], "Question 3 : convergence")

        messages = self.get(f"{BASE}/fils/{fil['id']}/messages/")
        self.assertEqual(messages.status_code, 200)
        corps = messages.json()["results"][0]
        self.assertEqual(corps["corps"], "Pourquoi ?")
        self.assertEqual(set(corps), {"id", "thread_id", "auteur_id", "corps", "cree_a"})

    def test_drapeaux_de_moderation_jamais_publics(self):
        fil = self.creer_fil()
        DiscussionMessage.objects.update(signale=True)
        for chemin in (
            f"{BASE}/epreuves/{SLUG}/",
            f"{BASE}/fils/{fil['id']}/",
            f"{BASE}/fils/{fil['id']}/messages/",
        ):
            reponse = self.get(chemin)
            self.assertEqual(reponse.status_code, 200)
            self.assertNotIn(b"signale", reponse.content)
            self.assertNotIn(b"soft_deleted", reponse.content)

    def test_jeton_expire_ne_bloque_pas_la_lecture(self):
        self.creer_fil()
        reponse = self.client.get(
            f"{BASE}/epreuves/{SLUG}/",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION="Bearer pas-un-jeton",
        )
        self.assertEqual(reponse.status_code, 200)

    def test_secret_du_front_exige(self):
        self.creer_fil()
        reponse = self.get(f"{BASE}/epreuves/{SLUG}/", secret=False)
        self.assertEqual(reponse.status_code, 403)
        ecrit = self.post(
            f"{BASE}/epreuves/{SLUG}/", {"titre": "Titre", "corps": "x"}, self.ada, secret=False
        )
        self.assertEqual(ecrit.status_code, 403)
        self.assertEqual(DiscussionThread.objects.count(), 1)

    def test_epreuve_inconnue(self):
        self.assertEqual(self.get(f"{BASE}/epreuves/x-ens_mp_maths-a_1900/").status_code, 404)
        reponse = self.post(
            f"{BASE}/epreuves/x-ens_mp_maths-a_1900/", {"titre": "Titre", "corps": "x"}, self.ada
        )
        self.assertEqual(reponse.status_code, 404)
        self.assertFalse(DiscussionThread.objects.exists())

    def test_tri_par_activite(self):
        ancien = self.creer_fil(titre="Ancien fil")
        self.creer_fil(titre="Fil récent")
        self.post(f"{BASE}/fils/{ancien['id']}/messages/", {"corps": "Relance"}, self.bob)
        titres = [f["titre"] for f in self.get(f"{BASE}/epreuves/{SLUG}/").json()["results"]]
        self.assertEqual(titres, ["Ancien fil", "Fil récent"])

    def test_tri_par_activite_independant_de_lordre_de_creation(self):
        # Ni l'ordre des id, ni son inverse : seul un vrai ORDER BY donne ce résultat.
        premier = self.creer_fil(titre="Premier")
        self.creer_fil(titre="Second")
        troisieme = self.creer_fil(titre="Troisième")
        self.post(f"{BASE}/fils/{premier['id']}/messages/", {"corps": "Relance"}, self.bob)
        self.post(f"{BASE}/fils/{troisieme['id']}/messages/", {"corps": "Relance"}, self.bob)
        titres = [f["titre"] for f in self.get(f"{BASE}/epreuves/{SLUG}/").json()["results"]]
        self.assertEqual(titres, ["Troisième", "Premier", "Second"])


class MasquagePublicTests(_Base):
    """Un fil masqué sort de la fiche et du compteur, et y revient si on le démasque."""

    def test_fil_masque_absent_de_la_fiche_et_du_compteur(self):
        visible = self.creer_fil(titre="Question 1")
        fil_qa = self.creer_fil(titre="QA export smoke fil contenu")
        self.creer_fil(self.bob, titre="Question 5")
        DiscussionThread.objects.filter(pk=fil_qa["id"]).update(masque=True)
        self.assertTrue(DiscussionThread.objects.filter(pk=fil_qa["id"], masque=True).exists())
        self.assertEqual(DiscussionMessage.objects.filter(thread_id=fil_qa["id"]).count(), 1)

        liste = self.get(f"{BASE}/epreuves/{SLUG}/")
        self.assertEqual(liste.status_code, 200)
        corps = liste.json()
        titres = [fil["titre"] for fil in corps["results"]]
        self.assertEqual(corps["count"], 2)
        self.assertEqual(titres, ["Question 5", "Question 1"])
        self.assertNotIn(b"QA export smoke fil contenu", liste.content)
        self.assertNotIn(b"masque", liste.content)
        self.assertEqual(self.get(f"{BASE}/compteurs/").json(), {SLUG: 2})
        self.assertEqual(self.get(f"{BASE}/fils/{fil_qa['id']}/").status_code, 404)
        self.assertEqual(self.get(f"{BASE}/fils/{fil_qa['id']}/messages/").status_code, 404)
        reponse = self.post(f"{BASE}/fils/{fil_qa['id']}/messages/", {"corps": "suite"}, self.ada)
        self.assertEqual(reponse.status_code, 404)
        detail = self.get(f"{BASE}/fils/{visible['id']}/")
        self.assertEqual(detail.status_code, 200)
        self.assertNotIn(b"masque", detail.content)

        DiscussionThread.objects.filter(pk=fil_qa["id"]).update(masque=False)
        self.assertFalse(DiscussionThread.objects.get(pk=fil_qa["id"]).masque)
        liste = self.get(f"{BASE}/epreuves/{SLUG}/").json()
        self.assertEqual(liste["count"], 3)
        self.assertIn(fil_qa["id"], [fil["id"] for fil in liste["results"]])
        self.assertEqual(self.get(f"{BASE}/compteurs/").json(), {SLUG: 3})
        self.assertEqual(self.get(f"{BASE}/fils/{fil_qa['id']}/").status_code, 200)
        messages = self.get(f"{BASE}/fils/{fil_qa['id']}/messages/")
        self.assertEqual(messages.status_code, 200)
        self.assertEqual(messages.json()["count"], 1)

    def test_migration_ne_masque_que_les_deux_fils_qa(self):
        import importlib

        from django.apps import apps

        migration = importlib.import_module("discussions.migrations.0006_masque")
        SLUG_QA = migration.SLUG_QA
        TITRES_QA = migration.TITRES_QA

        def poser(slug, titre, **extra):
            return DiscussionThread.objects.create(
                epreuve_slug=slug, titre=titre, auteur=self.ada, **extra
            )

        qa_export = poser(SLUG_QA, TITRES_QA[0])
        qa_courte = poser(SLUG_QA, TITRES_QA[1])
        meme_titre_ailleurs = poser("x-ens_mp_maths-a_2024", TITRES_QA[0])
        voisin = poser(SLUG_QA, "Convergence de la série")
        deja_masque = poser("x-ens_mp_physique_2026", "Autre fil", masque=True)

        migration.masquer(apps, None)
        for fil in (qa_export, qa_courte, meme_titre_ailleurs, voisin, deja_masque):
            fil.refresh_from_db()
        self.assertTrue(qa_export.masque)
        self.assertTrue(qa_courte.masque)
        self.assertFalse(meme_titre_ailleurs.masque)
        self.assertFalse(voisin.masque)
        self.assertTrue(deja_masque.masque)
        self.assertEqual(DiscussionThread.objects.filter(pk=qa_export.pk).count(), 1)
        self.assertEqual(DiscussionThread.objects.filter(pk=qa_courte.pk).count(), 1)

        migration.demasquer(apps, None)
        for fil in (qa_export, qa_courte, meme_titre_ailleurs, voisin, deja_masque):
            fil.refresh_from_db()
        self.assertFalse(qa_export.masque)
        self.assertFalse(qa_courte.masque)
        self.assertFalse(meme_titre_ailleurs.masque)
        self.assertFalse(voisin.masque)
        self.assertTrue(deja_masque.masque)


class CompteursTests(_Base):
    def test_nombre_de_fils_visibles_par_epreuve(self):
        self.assertEqual(self.get(f"{BASE}/compteurs/").json(), {})
        premier = self.creer_fil()
        self.creer_fil(self.bob, titre="Question 5")
        supprime = self.creer_fil(titre="Doublon")
        DiscussionThread.objects.filter(pk=supprime["id"]).update(soft_deleted=True)
        reponse = self.get(f"{BASE}/compteurs/")
        self.assertEqual(reponse.status_code, 200)
        self.assertEqual(reponse["Cache-Control"], "no-store")
        self.assertEqual(reponse.json(), {SLUG: 2})
        # Un fil reste compté tant qu'il est visible, même si ses messages ne le sont plus.
        DiscussionMessage.objects.filter(thread_id=premier["id"]).update(soft_deleted=True)
        self.assertEqual(self.get(f"{BASE}/compteurs/").json(), {SLUG: 2})

    def test_secret_du_front_exige(self):
        self.assertEqual(self.get(f"{BASE}/compteurs/", secret=False).status_code, 403)


class EcritureTests(_Base):
    def test_ecriture_sans_compte_refusee(self):
        reponse = self.post(f"{BASE}/epreuves/{SLUG}/", {"titre": "Titre", "corps": "x"})
        self.assertEqual(reponse.status_code, 401)
        fil = self.creer_fil()
        reponse = self.post(f"{BASE}/fils/{fil['id']}/messages/", {"corps": "x"})
        self.assertEqual(reponse.status_code, 401)
        self.assertEqual(DiscussionMessage.objects.count(), 1)

    def test_jeton_invalide_en_ecriture(self):
        reponse = self.client.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Titre", "corps": "x"},
            format="json",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION="Bearer pas-un-jeton",
        )
        self.assertEqual(reponse.status_code, 401)

    def test_compte_inactif_refuse(self):
        jeton = AccessToken.for_user(self.bob)
        User.objects.filter(pk=self.bob.pk).update(is_active=False)
        reponse = self.client.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Titre", "corps": "x"},
            format="json",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION=f"Bearer {jeton}",
        )
        self.assertEqual(reponse.status_code, 401)

    def test_creation_fil_avec_premier_message(self):
        fil = self.creer_fil(titre="  Question 2  ", corps="  Indice ?  ")
        self.assertEqual(fil["titre"], "Question 2")
        self.assertEqual(fil["ancre_question"], "")
        self.assertEqual(fil["blocs"], [])
        self.assertEqual(fil["nb_messages"], 1)
        objet = DiscussionThread.objects.get(pk=fil["id"])
        self.assertEqual(objet.ancre_question, "")
        self.assertEqual(objet.blocs, "")
        self.assertEqual(objet.auteur, self.ada)
        message = objet.messages.get()
        self.assertEqual(message.corps, "Indice ?")
        self.assertEqual(message.auteur, self.ada)
        self.assertEqual(objet.dernier_message_a, message.cree_a)

    def test_auteur_impose_par_le_jeton(self):
        reponse = self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Titre", "corps": "x", "auteur_id": self.bob.pk, "signale": True},
            self.ada,
        )
        self.assertEqual(reponse.status_code, 201)
        fil = DiscussionThread.objects.get()
        self.assertEqual(fil.auteur, self.ada)
        self.assertFalse(fil.messages.get().signale)

    def test_reponse_met_a_jour_le_fil(self):
        fil = self.creer_fil()
        avant = DiscussionThread.objects.get(pk=fil["id"]).dernier_message_a
        reponse = self.post(f"{BASE}/fils/{fil['id']}/messages/", {"corps": "Voir Q2"}, self.bob)
        self.assertEqual(reponse.status_code, 201)
        self.assertEqual(reponse.json()["auteur_id"], self.bob.pk)
        self.assertEqual(reponse.json()["thread_id"], fil["id"])
        apres = DiscussionThread.objects.get(pk=fil["id"]).dernier_message_a
        self.assertGreaterEqual(apres, avant)
        self.assertEqual(self.get(f"{BASE}/fils/{fil['id']}/").json()["nb_messages"], 2)

    def test_validation(self):
        for donnees in (
            {"titre": "ab", "corps": "x"},
            {"titre": "Titre correct", "corps": "   "},
            {"titre": "T" * 201, "corps": "x"},
            {"titre": "Titre correct", "corps": "x" * (CORPS_MAX + 1)},
            {"corps": "x"},
        ):
            reponse = self.post(f"{BASE}/epreuves/{SLUG}/", donnees, self.ada)
            self.assertEqual(reponse.status_code, 400, donnees)
        self.assertFalse(DiscussionThread.objects.exists())

    def test_alias_de_slug_range_sous_le_slug_canonique(self):
        ExamContext.objects.create(
            concours="CCINP",
            filiere="mp",
            matiere="Maths 1",
            annee=2024,
            slug="ccinp_mp_maths-1_2024",
        )
        reponse = self.post(
            f"{BASE}/epreuves/ccinp_mp-mpi_maths-1_2024/",
            {"titre": "Titre", "corps": "x"},
            self.ada,
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse.json()["epreuve_slug"], "ccinp_mp_maths-1_2024")

    def test_ancre_question_sur_un_titre(self):
        ancre = "exercice-i-requêtes-sql-question-1"
        fil = self.creer_fil()
        # Le helper n'envoie pas l'ancre : on poste explicitement.
        reponse = self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Sur la question 1", "corps": "Pourquoi ?", "ancre_question": f"  {ancre}  "},
            self.ada,
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse.json()["ancre_question"], ancre)
        objet = DiscussionThread.objects.get(pk=reponse.json()["id"])
        self.assertEqual(objet.ancre_question, ancre)

        liste = self.get(f"{BASE}/epreuves/{SLUG}/?ancre_question={ancre}")
        self.assertEqual(liste.status_code, 200)
        self.assertEqual([ligne["id"] for ligne in liste.json()["results"]], [reponse.json()["id"]])
        # Un fil sans ancre (celui du helper) ne sort pas de ce filtre.
        self.assertNotIn(fil["id"], [ligne["id"] for ligne in liste.json()["results"]])
        # Sans filtre, les deux fils restent.
        self.assertEqual(self.get(f"{BASE}/epreuves/{SLUG}/").json()["count"], 2)

        refuse = self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Titre correct", "corps": "x", "ancre_question": "Pas un slug"},
            self.ada,
        )
        self.assertEqual(refuse.status_code, 400)
        invalide = self.get(f"{BASE}/epreuves/{SLUG}/?ancre_question=Pas%20un")
        self.assertEqual(invalide.status_code, 400)

    def test_blocs_de_la_selection(self):
        ancre = "question-1"
        reponse = self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {
                "titre": "Sur ces lignes",
                "corps": "Pourquoi ce passage ?",
                "ancre_question": ancre,
                "blocs": [" l15 ", "l12", "l15", "l13-17"],
            },
            self.ada,
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse.json()["blocs"], ["l15", "l12", "l13-17"])
        self.assertEqual(reponse.json()["ancre_question"], ancre)
        objet = DiscussionThread.objects.get(pk=reponse.json()["id"])
        self.assertEqual(objet.blocs, "l15 l12 l13-17")

        # Une chaîne (même forme que `dataset.blocsSelectionnes`) est acceptée.
        chaine = self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Une ligne", "corps": "x", "blocs": "  l20  "},
            self.ada,
        )
        self.assertEqual(chaine.status_code, 201, chaine.content)
        self.assertEqual(chaine.json()["blocs"], ["l20"])

        for blocs in (
            "l0",
            "l012",
            "l17-13",
            "l5-5",
            "bloc",
            ["l12", "pas-un-bloc"],
            ["l12", 12],
            "l" + "9" * 8,
        ):
            refuse = self.post(
                f"{BASE}/epreuves/{SLUG}/",
                {"titre": "Titre correct", "corps": "x", "blocs": blocs},
                self.ada,
            )
            self.assertEqual(refuse.status_code, 400, blocs)

        trop = self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {"titre": "Titre correct", "corps": "x", "blocs": [f"l{i}" for i in range(1, 402)]},
            self.ada,
        )
        self.assertEqual(trop.status_code, 400)
        self.assertIn("Trop de blocs", trop.json()["blocs"][0])


class PlafondTests(_Base):
    def test_plafond_decriture_par_compte(self):
        fil = self.creer_fil()
        chemin = f"{BASE}/fils/{fil['id']}/messages/"
        with mock.patch.object(EcritureDiscussion, "THROTTLE_RATES", {"discussion": "2/min"}):
            cache.clear()
            for _ in range(2):
                self.assertEqual(self.post(chemin, {"corps": "x"}, self.bob).status_code, 201)
            self.assertEqual(self.post(chemin, {"corps": "x"}, self.bob).status_code, 429)
            # Un autre compte derrière la même IP (le BFF) n'est pas bloqué.
            self.assertEqual(self.post(chemin, {"corps": "x"}, self.ada).status_code, 201)
            # La lecture ne consomme pas ce plafond.
            self.assertEqual(self.get(chemin).status_code, 200)

    def test_la_redaction_ia_a_sa_portee(self):
        """Le POST qui appelle le rédacteur consomme `redaction_ia`.

        Un message de fil ne consomme pas cette portée.
        """
        self.assertEqual(EcritureRedactionIa.scope, "redaction_ia")
        self.assertEqual(
            settings.REST_FRAMEWORK["DEFAULT_THROTTLE_RATES"]["redaction_ia"],
            "5/min",
        )
        fil = self.creer_fil()
        chemin_fil = f"{BASE}/fils/{fil['id']}/messages/"
        chemin_ia = f"{BASE}/epreuves/{SLUG}/redactions-ia/"
        cache.clear()
        with mock.patch("discussions.views.rediger", return_value="texte") as redacteur:
            ouvert = self.post(chemin_ia, {"blocs": ["l12"], "demande": "ouvre"}, self.ada)
            self.assertEqual(ouvert.status_code, 201, ouvert.content)
            pk = ouvert.json()["id"]
            for numero in range(4):
                suite = self.post(
                    f"{chemin_ia}{pk}/messages/",
                    {"demande": f"tour {numero}"},
                    self.ada,
                )
                self.assertEqual(suite.status_code, 201, suite.content)
            self.assertEqual(redacteur.call_count, 5)
            bloque = self.post(
                f"{chemin_ia}{pk}/messages/",
                {"demande": "sixième"},
                self.ada,
            )
            self.assertEqual(bloque.status_code, 429)
            autre = self.post(chemin_ia, {"blocs": ["l12"], "demande": "encore"}, self.ada)
            self.assertEqual(autre.status_code, 429)
            self.assertEqual(redacteur.call_count, 5)

        cle_ia = f"throttle_redaction_ia_{self.ada.pk}"
        cle_discussion = f"throttle_discussion_{self.ada.pk}"
        self.assertEqual(len(cache.get(cle_ia)), 5)
        self.assertIsNone(cache.get(cle_discussion))

        for _ in range(6):
            message = self.post(chemin_fil, {"corps": "x"}, self.ada)
            self.assertEqual(message.status_code, 201, message.content)
        self.assertIsNotNone(cache.get(cle_discussion))
        self.assertEqual(len(cache.get(cle_ia)), 5)

        contenu = self.post(chemin_ia, {"blocs": ["l12"], "contenu": "Mon texte."}, self.ada)
        self.assertEqual(contenu.status_code, 201, contenu.content)
        edition = self.post(f"{chemin_ia}{pk}/contenu/", {"contenu": "Ma phrase."}, self.ada)
        self.assertEqual(edition.status_code, 200, edition.content)
        self.assertEqual(len(cache.get(cle_ia)), 5)


class SoftDeleteTests(_Base):
    def test_auteur_supprime_son_message(self):
        fil = self.creer_fil()
        reponse = self.post(f"{BASE}/fils/{fil['id']}/messages/", {"corps": "Oups"}, self.bob)
        message_id = reponse.json()["id"]
        self.assertEqual(self.delete(f"{BASE}/messages/{message_id}/", self.ada).status_code, 403)
        self.assertEqual(self.delete(f"{BASE}/messages/{message_id}/").status_code, 401)
        self.assertEqual(self.delete(f"{BASE}/messages/{message_id}/", self.bob).status_code, 204)
        message = DiscussionMessage.objects.get(pk=message_id)
        self.assertTrue(message.soft_deleted)
        self.assertEqual(message.corps, "Oups")  # conservé pour la modération
        corps = [
            m["corps"] for m in self.get(f"{BASE}/fils/{fil['id']}/messages/").json()["results"]
        ]
        self.assertEqual(corps, ["Pourquoi ?"])
        self.assertEqual(self.get(f"{BASE}/fils/{fil['id']}/").json()["nb_messages"], 1)
        self.assertEqual(self.delete(f"{BASE}/messages/{message_id}/", self.bob).status_code, 404)

    def test_staff_supprime_le_message_dun_autre(self):
        fil = self.creer_fil()
        message_id = DiscussionMessage.objects.get(thread_id=fil["id"]).pk
        self.assertEqual(self.delete(f"{BASE}/messages/{message_id}/", self.staff).status_code, 204)
        self.assertTrue(DiscussionMessage.objects.get(pk=message_id).soft_deleted)

    def test_suppression_dun_fil(self):
        fil = self.creer_fil()
        chemin = f"{BASE}/fils/{fil['id']}/"
        self.assertEqual(self.delete(chemin, self.bob).status_code, 403)
        self.assertEqual(self.delete(chemin).status_code, 401)
        self.assertEqual(self.delete(chemin, self.ada).status_code, 204)
        self.assertTrue(DiscussionThread.objects.get(pk=fil["id"]).soft_deleted)
        self.assertEqual(DiscussionMessage.objects.count(), 1)  # rien n'est effacé
        self.assertEqual(self.get(chemin).status_code, 404)
        self.assertEqual(self.get(f"{chemin}messages/").status_code, 404)
        self.assertEqual(self.get(f"{BASE}/epreuves/{SLUG}/").json()["count"], 0)
        reponse = self.post(f"{chemin}messages/", {"corps": "Encore là ?"}, self.bob)
        self.assertEqual(reponse.status_code, 404)

    def test_staff_supprime_un_fil(self):
        fil = self.creer_fil()
        self.assertEqual(self.delete(f"{BASE}/fils/{fil['id']}/", self.staff).status_code, 204)
        self.assertTrue(DiscussionThread.objects.get(pk=fil["id"]).soft_deleted)

    def test_compte_supprime_garde_le_contenu_sans_auteur(self):
        fil = self.creer_fil(user=self.bob)
        self.bob.delete()
        ligne = self.get(f"{BASE}/fils/{fil['id']}/").json()
        self.assertIsNone(ligne["auteur_id"])
        message = self.get(f"{BASE}/fils/{fil['id']}/messages/").json()["results"][0]
        self.assertIsNone(message["auteur_id"])
        message_id = message["id"]
        self.assertEqual(self.delete(f"{BASE}/messages/{message_id}/", self.ada).status_code, 403)


class SignalementTests(_Base):
    def test_signalement_reserve_au_staff(self):
        fil = self.creer_fil()
        message_id = DiscussionMessage.objects.get(thread_id=fil["id"]).pk
        chemin = f"{BASE}/messages/{message_id}/"
        self.assertEqual(self.patch(chemin, {"signale": True}).status_code, 401)
        self.assertEqual(self.patch(chemin, {"signale": True}, self.ada).status_code, 403)
        self.assertEqual(self.patch(chemin, {"signale": True}, self.bob).status_code, 403)
        self.assertFalse(DiscussionMessage.objects.get(pk=message_id).signale)

        reponse = self.patch(chemin, {"signale": True}, self.staff)
        self.assertEqual(reponse.status_code, 200)
        self.assertTrue(reponse.json()["signale"])
        self.assertTrue(DiscussionMessage.objects.get(pk=message_id).signale)
        self.assertEqual(self.patch(chemin, {}, self.staff).status_code, 400)
        self.assertFalse(self.patch(chemin, {"signale": False}, self.staff).json()["signale"])

    def test_liste_des_signales_staff_seulement(self):
        fil = self.creer_fil()
        reponse = self.post(f"{BASE}/fils/{fil['id']}/messages/", {"corps": "Spam"}, self.bob)
        message_id = reponse.json()["id"]
        DiscussionMessage.objects.filter(pk=message_id).update(signale=True, soft_deleted=True)
        chemin = f"{BASE}/messages/signales/"
        self.assertEqual(self.get(chemin).status_code, 401)
        self.assertEqual(self.get(chemin, self.ada).status_code, 403)
        liste = self.get(chemin, self.staff)
        self.assertEqual(liste.status_code, 200)
        self.assertEqual(liste["Cache-Control"], "no-store")
        lignes = liste.json()["results"]
        self.assertEqual([m["id"] for m in lignes], [message_id])
        self.assertTrue(lignes[0]["signale"])
        self.assertTrue(lignes[0]["soft_deleted"])
        self.assertEqual(lignes[0]["epreuve_slug"], SLUG)


class ModificationHumaineTests(_Base):
    """Issue #86 : soumettre un nouveau contenu, sans toucher aux fils."""

    CHEMIN = f"{BASE}/epreuves/{SLUG}/modifications/"

    def test_soumettre_le_contenu_des_blocs(self):
        reponse = self.post(
            self.CHEMIN,
            {"blocs": [" l15 ", "l12", "l15", "l13-17"], "contenu": "  Symétrique.  "},
            self.ada,
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse["Cache-Control"], "no-store")
        corps = reponse.json()
        self.assertEqual(
            set(corps),
            {"id", "epreuve_slug", "blocs", "contenu", "auteur_id", "cree_a"},
        )
        self.assertNotIn("ancre_question", corps)
        self.assertEqual(corps["epreuve_slug"], SLUG)
        self.assertEqual(corps["blocs"], ["l15", "l12", "l13-17"])
        self.assertEqual(corps["contenu"], "Symétrique.")
        self.assertEqual(corps["auteur_id"], self.ada.pk)
        objet = ModificationHumaine.objects.get()
        self.assertEqual(objet.blocs, "l15 l12 l13-17")
        self.assertEqual(objet.contenu, "Symétrique.")
        self.assertEqual(objet.auteur, self.ada)
        self.assertFalse(DiscussionThread.objects.exists())
        self.assertFalse(DiscussionMessage.objects.exists())

    def test_chaine_comme_dataset_blocs_selectionnes(self):
        reponse = self.post(self.CHEMIN, {"blocs": "  l20 l12  ", "contenu": "neuf"}, self.ada)
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse.json()["blocs"], ["l20", "l12"])

    def test_ne_reecrit_ni_blocs_ni_ancre_du_fil(self):
        fil = self.creer_fil()
        self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {
                "titre": "Question",
                "corps": "Pourquoi ?",
                "ancre_question": "question-1",
                "blocs": ["l12"],
            },
            self.ada,
        )
        avant = list(
            DiscussionThread.objects.order_by("id").values_list("id", "blocs", "ancre_question")
        )
        messages = DiscussionMessage.objects.count()
        reponse = self.post(
            self.CHEMIN,
            {
                "blocs": ["l12", "l15"],
                "contenu": "Autre rédaction.",
                "ancre_question": "question-9",
                "auteur_id": self.bob.pk,
            },
            self.ada,
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(ModificationHumaine.objects.get().auteur, self.ada)
        self.assertEqual(
            list(
                DiscussionThread.objects.order_by("id").values_list("id", "blocs", "ancre_question")
            ),
            avant,
        )
        self.assertEqual(DiscussionMessage.objects.count(), messages)
        self.assertEqual(DiscussionThread.objects.get(pk=fil["id"]).blocs, "")
        self.assertEqual(DiscussionThread.objects.get(pk=fil["id"]).ancre_question, "")

    def test_ecriture_sans_compte_refusee(self):
        reponse = self.post(self.CHEMIN, {"blocs": ["l12"], "contenu": "x"})
        self.assertEqual(reponse.status_code, 401)
        self.assertFalse(ModificationHumaine.objects.exists())

    def test_compte_inactif_refuse(self):
        jeton = AccessToken.for_user(self.bob)
        User.objects.filter(pk=self.bob.pk).update(is_active=False)
        reponse = self.client.post(
            self.CHEMIN,
            {"blocs": ["l12"], "contenu": "x"},
            format="json",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION=f"Bearer {jeton}",
        )
        self.assertEqual(reponse.status_code, 401)
        self.assertFalse(ModificationHumaine.objects.exists())

    def test_secret_du_front_exige(self):
        reponse = self.post(self.CHEMIN, {"blocs": ["l12"], "contenu": "x"}, self.ada, secret=False)
        self.assertEqual(reponse.status_code, 403)
        self.assertFalse(ModificationHumaine.objects.exists())

    def test_epreuve_inconnue(self):
        reponse = self.post(
            f"{BASE}/epreuves/x-ens_mp_maths-a_1900/modifications/",
            {"blocs": ["l12"], "contenu": "x"},
            self.ada,
        )
        self.assertEqual(reponse.status_code, 404)
        self.assertFalse(ModificationHumaine.objects.exists())

    def test_pas_de_lecture_publique(self):
        self.post(self.CHEMIN, {"blocs": ["l12"], "contenu": "x"}, self.ada)
        self.assertEqual(self.get(self.CHEMIN).status_code, 405)
        self.assertNotIn(b"contenu", self.get(self.CHEMIN).content)

    def test_validation(self):
        for donnees in (
            {"blocs": [], "contenu": "x"},
            {"blocs": "", "contenu": "x"},
            {"contenu": "x"},
            {"blocs": ["l12"], "contenu": "   "},
            {"blocs": ["l0"], "contenu": "x"},
            {"blocs": ["l12", "pas-un-bloc"], "contenu": "x"},
            {"blocs": ["l12"], "contenu": "x" * (CONTENU_MAX + 1)},
            {"blocs": [f"l{i}" for i in range(1, 402)], "contenu": "x"},
        ):
            reponse = self.post(self.CHEMIN, donnees, self.ada)
            self.assertEqual(reponse.status_code, 400, donnees)
        self.assertFalse(ModificationHumaine.objects.exists())


class RedactionIaTests(_Base):
    """Issue #87 : chat écrit, ou texte rédigé par la personne. Pas un fil."""

    CHEMIN = f"{BASE}/epreuves/{SLUG}/redactions-ia/"

    def _ouvrir(self, retour="Symétrique.", **extra):
        donnees = {"blocs": ["l12"], "demande": "Rédige cette étape.", "origine": "Ancien."}
        donnees.update(extra)
        with mock.patch("discussions.views.rediger", return_value=retour) as redacteur:
            reponse = self.post(self.CHEMIN, donnees, self.ada)
        return reponse, redacteur

    def test_le_chat_repond_par_ecrit(self):
        reponse, redacteur = self._ouvrir()
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse["Cache-Control"], "no-store")
        corps = reponse.json()
        self.assertEqual(
            set(corps),
            {"id", "epreuve_slug", "blocs", "messages", "contenu", "auteur_id", "cree_a"},
        )
        self.assertNotIn("ancre_question", corps)
        self.assertNotIn("redacteur", corps)
        self.assertEqual(corps["epreuve_slug"], SLUG)
        self.assertEqual(corps["blocs"], ["l12"])
        self.assertEqual(corps["contenu"], "")
        self.assertEqual(corps["auteur_id"], self.ada.pk)
        self.assertEqual(
            [(m["role"], m["corps"]) for m in corps["messages"]],
            [(ROLE_PERSONNE, "Rédige cette étape."), (ROLE_IA, "Symétrique.")],
        )
        self.assertEqual(set(corps["messages"][0]), {"id", "role", "corps", "cree_a"})
        redacteur.assert_called_once_with(demande="Rédige cette étape.", origine="Ancien.")
        objet = RedactionIa.objects.get()
        self.assertEqual(objet.blocs, "l12")
        self.assertEqual(objet.redacteur, "")
        self.assertEqual(objet.auteur, self.ada)
        self.assertEqual(MessageRedactionIa.objects.count(), 2)
        self.assertFalse(DiscussionThread.objects.exists())
        self.assertFalse(DiscussionMessage.objects.exists())
        self.assertFalse(ModificationHumaine.objects.exists())

    def test_chaine_de_blocs_et_demande_nettoyee(self):
        reponse, redacteur = self._ouvrir(
            blocs="  l20 l12 l20  ",
            demande="  Rends le passage symétrique.  ",
            origine="  ancien  ",
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(reponse.json()["blocs"], ["l20", "l12"])
        redacteur.assert_called_once_with(demande="Rends le passage symétrique.", origine="ancien")

    def test_ne_touche_ni_au_fil_ni_au_markdown(self):
        epreuve = ExamContext.objects.get(slug=SLUG)
        copie = GeneratedCopy.objects.create(
            epreuve=epreuve, provider="opus", model="demo", contenu="SOURCE-MARKDOWN"
        )
        fil = self.creer_fil()
        self.post(
            f"{BASE}/epreuves/{SLUG}/",
            {
                "titre": "Question",
                "corps": "Pourquoi ?",
                "ancre_question": "question-1",
                "blocs": ["l12"],
            },
            self.ada,
        )
        avant = list(
            DiscussionThread.objects.order_by("id").values_list("id", "blocs", "ancre_question")
        )
        messages = DiscussionMessage.objects.count()
        reponse, _redacteur = self._ouvrir(
            blocs=["l15", "l12"],
            ancre_question="question-9",
            redacteur="ia",
            auteur_id=self.bob.pk,
        )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        self.assertEqual(RedactionIa.objects.get().auteur, self.ada)
        self.assertEqual(RedactionIa.objects.get().redacteur, "")
        self.assertEqual(
            list(
                DiscussionThread.objects.order_by("id").values_list("id", "blocs", "ancre_question")
            ),
            avant,
        )
        self.assertEqual(DiscussionMessage.objects.count(), messages)
        self.assertEqual(DiscussionThread.objects.get(pk=fil["id"]).blocs, "")
        self.assertEqual(DiscussionThread.objects.get(pk=fil["id"]).ancre_question, "")
        copie.refresh_from_db()
        self.assertEqual(copie.contenu, "SOURCE-MARKDOWN")

    def test_tour_suivant_puis_soumission(self):
        ouvert, _redacteur = self._ouvrir()
        pk = ouvert.json()["id"]
        with mock.patch("discussions.views.rediger", return_value="Encore plus court.") as suite:
            suite_reponse = self.post(
                f"{self.CHEMIN}{pk}/messages/",
                {
                    "demande": "  Plus court.  ",
                    "origine": "Symétrique.",
                    "blocs": ["l99"],
                    "ancre_question": "question-2",
                },
                self.ada,
            )
        self.assertEqual(suite_reponse.status_code, 201, suite_reponse.content)
        suite.assert_called_once_with(demande="Plus court.", origine="Symétrique.")
        messages = suite_reponse.json()["messages"]
        self.assertEqual(
            [m["corps"] for m in messages],
            ["Rédige cette étape.", "Symétrique.", "Plus court.", "Encore plus court."],
        )
        self.assertEqual(RedactionIa.objects.get().blocs, "l12")
        self.assertFalse(DiscussionThread.objects.filter(ancre_question="question-2").exists())

        depose = self.post(
            f"{self.CHEMIN}{pk}/contenu/", {"contenu": "Encore plus court."}, self.ada
        )
        self.assertEqual(depose.status_code, 200, depose.content)
        self.assertNotIn("redacteur", depose.json())
        self.assertEqual(depose.json()["contenu"], "Encore plus court.")
        self.assertEqual(RedactionIa.objects.get().redacteur, REDACTEUR_IA)

        retouche = self.post(f"{self.CHEMIN}{pk}/contenu/", {"contenu": "Ma phrase."}, self.ada)
        self.assertEqual(retouche.status_code, 200, retouche.content)
        self.assertEqual(RedactionIa.objects.get().contenu, "Ma phrase.")
        self.assertEqual(RedactionIa.objects.get().redacteur, REDACTEUR_PERSONNE)
        self.assertEqual(RedactionIa.objects.count(), 1)

    def test_la_personne_redige_sans_chat(self):
        with mock.patch("discussions.views.rediger") as redacteur:
            reponse = self.post(
                self.CHEMIN, {"blocs": "l12 l15", "contenu": "  Mon texte.  "}, self.ada
            )
        self.assertEqual(reponse.status_code, 201, reponse.content)
        redacteur.assert_not_called()
        corps = reponse.json()
        self.assertEqual(corps["messages"], [])
        self.assertEqual(corps["contenu"], "Mon texte.")
        self.assertEqual(corps["blocs"], ["l12", "l15"])
        self.assertNotIn("redacteur", corps)
        objet = RedactionIa.objects.get()
        self.assertEqual(objet.redacteur, REDACTEUR_PERSONNE)
        self.assertFalse(objet.messages.exists())
        self.assertFalse(DiscussionThread.objects.exists())

    def test_un_autre_compte_ne_voit_pas_le_chat(self):
        ouvert, _redacteur = self._ouvrir()
        pk = ouvert.json()["id"]
        for chemin, donnees in (
            (f"{self.CHEMIN}{pk}/messages/", {"demande": "x"}),
            (f"{self.CHEMIN}{pk}/contenu/", {"contenu": "x"}),
        ):
            reponse = self.post(chemin, donnees, self.bob)
            self.assertEqual(reponse.status_code, 404, chemin)
        self.assertEqual(MessageRedactionIa.objects.count(), 2)
        self.assertEqual(RedactionIa.objects.get().contenu, "")

    def test_echec_du_redacteur_ne_cree_rien(self):
        with mock.patch(
            "discussions.views.rediger",
            side_effect=RedactionImpossible("réseau"),
        ):
            reponse = self.post(self.CHEMIN, {"blocs": ["l12"], "demande": "Rédige."}, self.ada)
        self.assertEqual(reponse.status_code, 400, reponse.content)
        self.assertIn("n'a pas abouti", reponse.json()["demande"][0])
        self.assertFalse(RedactionIa.objects.exists())

        ouvert, _redacteur = self._ouvrir()
        pk = ouvert.json()["id"]
        with mock.patch("discussions.views.rediger", side_effect=RedactionImpossible("réseau")):
            suite = self.post(f"{self.CHEMIN}{pk}/messages/", {"demande": "Encore."}, self.ada)
        self.assertEqual(suite.status_code, 400, suite.content)
        self.assertEqual(MessageRedactionIa.objects.count(), 2)

    def test_reponse_vide_ou_trop_longue(self):
        for retour in ("   ", "x" * (CONTENU_MAX + 1), 12):
            with mock.patch("discussions.views.rediger", return_value=retour):
                reponse = self.post(self.CHEMIN, {"blocs": ["l12"], "demande": "Rédige."}, self.ada)
            self.assertEqual(reponse.status_code, 400, retour)
        self.assertFalse(RedactionIa.objects.exists())

    def test_ecriture_sans_compte_refusee(self):
        reponse = self.post(self.CHEMIN, {"blocs": ["l12"], "demande": "x"})
        self.assertEqual(reponse.status_code, 401)
        self.assertFalse(RedactionIa.objects.exists())

    def test_compte_inactif_refuse(self):
        jeton = AccessToken.for_user(self.bob)
        User.objects.filter(pk=self.bob.pk).update(is_active=False)
        reponse = self.client.post(
            self.CHEMIN,
            {"blocs": ["l12"], "demande": "x"},
            format="json",
            HTTP_X_BELLECOPIE_FRONT=settings.BELLECOPIE_FRONT_SECRET,
            HTTP_AUTHORIZATION=f"Bearer {jeton}",
        )
        self.assertEqual(reponse.status_code, 401)
        self.assertFalse(RedactionIa.objects.exists())

    def test_secret_du_front_exige(self):
        reponse = self.post(self.CHEMIN, {"blocs": ["l12"], "demande": "x"}, self.ada, secret=False)
        self.assertEqual(reponse.status_code, 403)
        self.assertFalse(RedactionIa.objects.exists())

    def test_epreuve_inconnue(self):
        reponse = self.post(
            f"{BASE}/epreuves/x-ens_mp_maths-a_1900/redactions-ia/",
            {"blocs": ["l12"], "demande": "x"},
            self.ada,
        )
        self.assertEqual(reponse.status_code, 404)
        self.assertFalse(RedactionIa.objects.exists())

    def test_pas_de_lecture_publique(self):
        jeton = "ZYX-SECRET-REDACTION"
        self._ouvrir(retour=jeton)
        for chemin in (
            self.CHEMIN,
            f"{self.CHEMIN}{RedactionIa.objects.get().pk}/messages/",
            f"{self.CHEMIN}{RedactionIa.objects.get().pk}/contenu/",
        ):
            lecture = self.get(chemin)
            self.assertEqual(lecture.status_code, 405, chemin)
            self.assertNotIn(jeton.encode(), lecture.content)
            self.assertNotIn(b"redacteur", lecture.content)

    def test_validation(self):
        for donnees in (
            {"blocs": ["l12"]},
            {"blocs": ["l12"], "demande": "x", "contenu": "y"},
            {"blocs": [], "demande": "x"},
            {"blocs": "", "contenu": "x"},
            {"demande": "x"},
            {"blocs": ["l12"], "demande": "   "},
            {"blocs": ["l12"], "contenu": "   "},
            {"blocs": ["l0"], "demande": "x"},
            {"blocs": ["l12", "pas-un-bloc"], "contenu": "x"},
            {"blocs": ["l12"], "demande": "x" * (DEMANDE_MAX + 1)},
            {"blocs": ["l12"], "contenu": "x" * (CONTENU_MAX + 1)},
            {"blocs": ["l12"], "demande": "x", "origine": "y" * (CONTENU_MAX + 1)},
            {"blocs": [f"l{i}" for i in range(1, 402)], "demande": "x"},
        ):
            # Une demande invalide a la forme d'un appel au rédacteur : elle
            # compte dans son plafond (5/min). On isole chaque cas.
            cache.clear()
            with mock.patch("discussions.views.rediger", return_value="texte"):
                reponse = self.post(self.CHEMIN, donnees, self.ada)
            self.assertEqual(reponse.status_code, 400, donnees)
        self.assertFalse(RedactionIa.objects.exists())


class SchemaTests(TestCase):
    def test_tables_dans_le_schema_catalogue(self):
        for modele in (
            DiscussionThread,
            DiscussionMessage,
            ModificationHumaine,
            RedactionIa,
            MessageRedactionIa,
        ):
            self.assertEqual(schema_pour_table(modele._meta.db_table), SCHEMA_CATALOGUE)
        self.assertEqual(DiscussionThread._meta.db_table, "discussion_thread")
        self.assertEqual(DiscussionMessage._meta.db_table, "discussion_message")
        self.assertEqual(ModificationHumaine._meta.db_table, "discussion_modification")
        self.assertEqual(RedactionIa._meta.db_table, "discussion_redaction_ia")
        self.assertEqual(MessageRedactionIa._meta.db_table, "discussion_redaction_message")
