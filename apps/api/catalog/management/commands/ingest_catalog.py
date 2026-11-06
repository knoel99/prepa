"""Ingestion du catalogue : pousse les copies IA pré-générées hors-ligne en base.

Pont entre le moteur (fichiers `data/generated/copies/`) et le SaaS (Postgres). Lit les
métadonnées jumelles `copie_<slug>_<provider>.meta.json` (et l'ancien préfixe
`corrige_…` pour rétro-compatibilité) au format du contrat `bellecopie.generation.meta`,
rapproche chaque copie de son épreuve via le `slug` canonique (`bellecopie.corpus.index.slug`),
et upsert `ExamContext` + `GeneratedCopy`.

Lit aussi les **corrigés publiés** de `bellecopie.config.CORRIGES_DIR`
(`corrige_<slug>.meta.json`, contrat `docs/CORRIGES.md`) : chaque méta donne deux
lignes, `nature=corrige_brut` et `nature=corrige_guide`, avec `analyse` = la revue
(`revue_<slug>.md`). Le slug est recalculé depuis `epreuve`, jamais lu tel quel.

Figures (docs/CORRIGES.md, « Figures ») : dans le brut et le guidé, chaque
`](figures/<slug source>/<nom>.svg)` devient `](/figures/corriges/<slug source>/<nom>.svg)`
(`catalog.corriges.reecrire_figures`, idempotente) ; la liste `figures` de la méta est
recopiée dans `meta`. Une image hors contrat est laissée telle quelle et signalée.

`--fiches-par-filiere` : un corrigé d'épreuve commune (filière composite `MP-MPI`) est
en plus rattaché à chaque fiche par filière **déjà en base** (`…_mp_…`, `…_mpi_…`),
celles que la sync périodique R2 conserve. Le contenu est le même (URL de figures
indépendantes de la fiche).

Réexécutable : un même (épreuve, provider, nature) est mis à jour, pas dupliqué.

    python manage.py ingest_catalog                 # copies + corrigés (config)
    python manage.py ingest_catalog --dir /chemin   # répertoire des copies explicite
    python manage.py ingest_catalog --corriges-dir /chemin
    python manage.py ingest_catalog --dry-run       # n'écrit rien, affiche le plan
    python manage.py ingest_catalog --corriges-dir /chemin --fiches-par-filiere
"""

from __future__ import annotations

import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from catalog.corpus_v1 import urls_officielles
from catalog.corriges import figures_meta, reecrire_figures, slug_source
from catalog.filieres import LIBELLES, decouper_liste
from catalog.models import ExamContext, GeneratedCopy, NatureCopie

# Contrat docs/CORRIGES.md : clé de `sorties` → nature de la ligne.
_SORTIES_CORRIGE = (
    ("corrige_brut", NatureCopie.CORRIGE_BRUT),
    ("corrige_guide", NatureCopie.CORRIGE_GUIDE),
)


def _est_meta_corrige(path: Path) -> bool:
    """Méta au format des corrigés publiés (et non une ancienne copie `corrige_…`)."""
    try:
        sorties = json.loads(path.read_text(encoding="utf-8")).get("sorties") or {}
    except (OSError, json.JSONDecodeError, AttributeError):
        return False
    return isinstance(sorties, dict) and any(cle in sorties for cle, _ in _SORTIES_CORRIGE)


def _epreuve(ep: dict) -> ExamContext:
    """Upsert de l'épreuve (slug canonique recalculé, URL officielles du manifeste)."""
    from bellecopie.corpus.index import slug as canonical_slug

    slug = canonical_slug(ep["concours"], ep["filiere"], ep["matiere"], ep["annee"])
    sujet_url, rapport_url = urls_officielles(
        ep["concours"], ep["filiere"], ep["matiere"], ep["annee"]
    )
    epreuve, _ = ExamContext.objects.update_or_create(
        slug=slug,
        defaults=dict(
            concours=ep["concours"],
            filiere=ep["filiere"],
            matiere=ep["matiere"],
            annee=ep["annee"],
            has_sujet=bool(sujet_url),
            has_rapport=bool(rapport_url),
            sujet_url=sujet_url,
            rapport_url=rapport_url,
        ),
    )
    return epreuve


def slugs_par_filiere(ep: dict) -> list[str]:
    """Slugs des fiches par filière d'une épreuve commune (vide si filière simple)."""
    from bellecopie.corpus.index import _slugify
    from bellecopie.corpus.index import slug as canonical_slug

    liste = decouper_liste(_slugify(str(ep.get("filiere") or "")))
    if not liste:
        return []
    return [
        canonical_slug(ep["concours"], LIBELLES[f], ep["matiere"], int(ep["annee"])) for f in liste
    ]


def preparer_corrige(
    meta: dict, lignes: list[tuple[str, str]], slug_recalcule: str, avertir=None
) -> tuple[list[tuple[str, str]], dict]:
    """Réécrit les figures de chaque ligne et recopie `figures` dans la méta (pur)."""
    source = slug_source(meta, slug_recalcule)
    prets = [
        (nature, reecrire_figures(contenu, source, avertir=avertir).contenu)
        for nature, contenu in lignes
    ]
    meta = {**meta, "figures": figures_meta(meta), "slug_source": source}
    return prets, meta


def ecrire_corrige(
    epreuve: ExamContext,
    *,
    provider: str,
    modele: dict,
    lignes: list[tuple[str, str]],
    analyse: str,
    meta: dict,
) -> tuple[int, int]:
    """Upsert des lignes `(nature, contenu)` d'un corrigé sur une fiche. (créés, mis à jour)."""
    crees = maj = 0
    for nature, contenu in lignes:
        _, created = GeneratedCopy.objects.update_or_create(
            epreuve=epreuve,
            provider=provider,
            nature=nature,
            defaults=dict(
                model=str(modele.get("model") or ""),
                contenu=contenu,
                analyse=analyse,
                meta=meta,
                # Provenance : le corrigé relit une copie, il n'injecte pas
                # le rapport 2026 (inexistant). Faux, sauf méta explicite.
                avec_rapport_jury=bool(meta.get("avec_rapport_jury", False)),
                cout_usd=meta.get("cout_usd"),
            ),
        )
        crees += int(created)
        maj += int(not created)
    return crees, maj


class Command(BaseCommand):
    help = "Ingère les copies IA pré-générées (data/generated/copies) dans le catalogue."

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "--dir",
            type=Path,
            default=None,
            help="répertoire des copies (défaut : bellecopie.config.COPIES_DIR)",
        )
        parser.add_argument(
            "--corriges-dir",
            type=Path,
            default=None,
            help="répertoire des corrigés brut/guidé (défaut : bellecopie.config.CORRIGES_DIR)",
        )
        parser.add_argument(
            "--fiches-par-filiere",
            action="store_true",
            help=(
                "rattache aussi les corrigés d'épreuves communes (MP-MPI…) à chaque "
                "fiche par filière déjà en base"
            ),
        )
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="n'écrit rien en base ; affiche seulement ce qui serait ingéré",
        )

    def handle(self, *args, **options) -> None:
        from bellecopie import config  # import différé : dépend du package moteur installé

        repertoire: Path | None = options["dir"]
        corriges: Path | None = options["corriges_dir"]
        # Un répertoire explicite doit exister, et seuls les répertoires explicites
        # sont lus (`--dir` seul n'ingère pas les corrigés du poste). Sans option, les
        # deux défauts de config sont lus ; un défaut absent est simplement ignoré.
        for explicite in (repertoire, corriges):
            if explicite is not None and not explicite.exists():
                raise CommandError(f"Répertoire introuvable : {explicite}")
        if repertoire is None and corriges is None:
            repertoire, corriges = config.COPIES_DIR, config.CORRIGES_DIR
            if not repertoire.exists() and not corriges.exists():
                raise CommandError(f"Répertoire introuvable : {repertoire} (ni {corriges})")

        if repertoire is not None and repertoire.exists():
            self._copies(repertoire, options["dry_run"])
        if corriges is not None and corriges.exists():
            self._corriges(corriges, options["dry_run"], options["fiches_par_filiere"])

    def _copies(self, repertoire: Path, dry_run: bool) -> None:
        from bellecopie.corpus.index import slug as canonical_slug
        from bellecopie.generation.meta import PREFIXES, lire_meta

        # Préfixes courant + legacy définis par le contrat du format, sans doublon.
        metas, vus = [], set()
        for pfx in PREFIXES:
            for p in sorted(repertoire.glob(f"{pfx}*.meta.json")):
                # Un corrigé publié rangé là par erreur n'est pas une ancienne copie.
                if p.name not in vus and not _est_meta_corrige(p):
                    vus.add(p.name)
                    metas.append(p)
        if not metas:
            self.stdout.write(self.style.WARNING(f"Aucun .meta.json dans {repertoire}"))
            return

        crees = maj = ignores = 0
        for meta_path in metas:
            try:
                meta = lire_meta(meta_path)  # normalise les variantes legacy du format
                ep = meta["epreuve"]
                sorties = meta["sorties"]
                modele = meta.get("modele", {})
            except (json.JSONDecodeError, KeyError) as exc:
                self.stderr.write(f"  [skip] {meta_path.name} : méta illisible ({exc})")
                ignores += 1
                continue

            copie_nom = sorties.get("copie")
            copie_path = repertoire / copie_nom if copie_nom else None
            if not copie_path or not copie_path.exists():
                self.stderr.write(f"  [skip] copie absente : {copie_nom}")
                ignores += 1
                continue
            contenu = copie_path.read_text(encoding="utf-8")

            audit_name = sorties.get("audit")
            analyse = ""
            if audit_name and (repertoire / audit_name).exists():
                analyse = (repertoire / audit_name).read_text(encoding="utf-8")

            # Corrigé ssi le rapport du jury a été injecté (normalisé par lire_meta).
            avec_rapport = meta["est_corrige"]

            slug = canonical_slug(ep["concours"], ep["filiere"], ep["matiere"], ep["annee"])
            provider = modele.get("provider", "opus")

            if dry_run:
                kind = "corrigé" if avec_rapport else "copie IA"
                self.stdout.write(f"  [dry] {slug} / {provider} [{kind}] ({len(contenu)} c.)")
                continue

            with transaction.atomic():
                epreuve = _epreuve(ep)
                _, created = GeneratedCopy.objects.update_or_create(
                    epreuve=epreuve,
                    provider=provider,
                    nature=NatureCopie.COPIE,
                    defaults=dict(
                        model=modele.get("model", ""),
                        contenu=contenu,
                        analyse=analyse,
                        meta=meta,
                        avec_rapport_jury=avec_rapport,
                        cout_usd=meta.get("cout_usd"),
                    ),
                )
            crees += int(created)
            maj += int(not created)

        if dry_run:
            self.stdout.write(self.style.SUCCESS(f"Dry-run : {len(metas)} méta(s) examinée(s)."))
            return
        self.stdout.write(
            self.style.SUCCESS(
                f"Ingestion terminée : {crees} créé(s), {maj} mis à jour, {ignores} ignoré(s)."
            )
        )

    def _corriges(self, repertoire: Path, dry_run: bool, par_filiere: bool = False) -> None:
        """Deux lignes (brut, guidé) par `corrige_<slug>.meta.json` du contrat."""
        from bellecopie.corpus.index import slug as canonical_slug

        metas = [p for p in sorted(repertoire.glob("corrige_*.meta.json")) if p.is_file()]
        if not metas:
            self.stdout.write(self.style.WARNING(f"Aucun corrige_*.meta.json dans {repertoire}"))
            return

        crees = maj = ignores = 0
        for meta_path in metas:
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                ep = meta["epreuve"]
                sorties = meta["sorties"]
                modele = meta.get("modele") or {}
                slug = canonical_slug(
                    ep["concours"], ep["filiere"], ep["matiere"], int(ep["annee"])
                )
            except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
                self.stderr.write(f"  [skip] {meta_path.name} : méta illisible ({exc})")
                ignores += 1
                continue
            if meta.get("slug") and meta["slug"] != slug:
                self.stderr.write(
                    f"  [warn] {meta_path.name} : slug {meta['slug']!r} ≠ {slug!r} "
                    "(recalculé depuis epreuve, c'est lui qui fait foi)"
                )

            revue_nom = sorties.get("revue") or f"revue_{slug}.md"
            revue_path = repertoire / revue_nom
            analyse = revue_path.read_text(encoding="utf-8") if revue_path.is_file() else ""
            provider = str(modele.get("provider") or "claude-code")

            lignes = []
            for cle, nature in _SORTIES_CORRIGE:
                nom = sorties.get(cle)
                chemin = repertoire / nom if nom else None
                if chemin is None or not chemin.is_file():
                    self.stderr.write(f"  [skip] {meta_path.name} : {cle} absent ({nom})")
                    ignores += 1
                    continue
                lignes.append((nature, chemin.read_text(encoding="utf-8")))
            if not lignes:
                continue

            lignes, meta = preparer_corrige(
                meta,
                lignes,
                slug,
                avertir=lambda m, n=meta_path.name: self.stderr.write(f"  [warn] {n} : {m}"),
            )
            cibles = slugs_par_filiere(ep) if par_filiere else []

            if dry_run:
                for nature, contenu in lignes:
                    self.stdout.write(f"  [dry] {slug} / {provider} [{nature}] ({len(contenu)} c.)")
                for autre in cibles:
                    self.stdout.write(f"  [dry]   + rattaché à {autre}")
                continue

            with transaction.atomic():
                epreuve = _epreuve({**ep, "annee": int(ep["annee"])})
                fiches = [epreuve]
                for autre in cibles:
                    fiche = ExamContext.objects.filter(slug=autre).first()
                    if fiche is None:
                        self.stderr.write(f"  [warn] {meta_path.name} : fiche {autre} absente")
                        continue
                    fiches.append(fiche)
                for fiche in fiches:
                    c, m = ecrire_corrige(
                        fiche,
                        provider=provider,
                        modele=modele,
                        lignes=lignes,
                        analyse=analyse,
                        meta=meta,
                    )
                    crees += c
                    maj += m

        if dry_run:
            self.stdout.write(
                self.style.SUCCESS(f"Dry-run corrigés : {len(metas)} méta(s) examinée(s).")
            )
            return
        self.stdout.write(
            self.style.SUCCESS(
                f"Corrigés : {crees} créé(s), {maj} mis à jour, {ignores} ignoré(s)."
            )
        )
