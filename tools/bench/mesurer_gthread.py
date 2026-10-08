#!/usr/bin/env python3
"""Compare 2 workers × 2 threads et 1 × 4, sous un plafond local.

Le banc lance l'API Django avec gunicorn (worker gthread), dans un cgroup
plafonné à 512 Mio et 0,5 CPU, sur une base SQLite et des fichiers locaux.
Il ne contacte ni la base de prod ni le stockage objet : les variables
associées sont retirées de l'environnement du process mesuré.

La commande reprend les drapeaux du service (timeout, keep-alive, recyclage,
répertoire temporaire des battements), `MALLOC_ARENA_MAX=2`, et fait varier
seulement `--workers` et `--threads`.

Sortie : un JSON machine et, avec ``--rapport``, un compte-rendu Markdown.
"""

from __future__ import annotations

import argparse
import contextlib
import http.client
import json
import os
import signal
import socket
import statistics
import subprocess
import sys
import threading
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
API = RACINE / "apps" / "api"

# 512 Mio, même ordre que le plafond de l'instance. Le cgroup compte aussi
# le cache fichier, pas seulement le tas.
MEMOIRE_DEFAUT = 512 * 1024 * 1024
# 50 ms de CPU pour 100 ms : 0,5 CPU.
CPU_MAX_DEFAUT = "50000 100000"
# Corps d'une fiche, proche du million et demi cité pour la sérialisation JSON.
TAILLE_FICHE = 1_572_864
DELAI_REVEIL_FIL_S = 20.0
PHRASES_CHARGE = (
    "/healthz",
    "/api/catalog/epreuves/",
    "/api/catalog/epreuves/{lourd}/",
    "/api/catalog/epreuves/{lourd}/",
    "/api/catalog/documents/{markdown}",
    "/api/catalog/documents/{pdf}",
    "/api/catalog/epreuves/{leger}/",
)


@dataclass
class Echantillon:
    debut: float
    fin: float
    statut: int
    chemin: str

    @property
    def duree(self) -> float:
        return self.fin - self.debut


@dataclass
class PhaseCharge:
    concurrence: int
    n: int
    p50_ms: float
    p95_ms: float
    p99_ms: float
    max_ms: float
    taux_erreur: float
    n_5xx: int
    n_transport: int
    n_sup_1s: int
    n_sup_5s: int
    p95_par_chemin_ms: dict[str, float]


@dataclass
class Memoire:
    repos_mio: float
    repos_anon_mio: float
    repos_rss_mio: float
    apres_reveil_mio: float
    apres_reveil_anon_mio: float
    pic_mio: float
    pic_anon_mio: float
    apres_mio: float
    apres_anon_mio: float
    delta_reveil_mio: float


@dataclass
class Recyclage:
    max_requetes: int
    n_autorestart: int
    n: int
    latence_max_ms: float
    silence_s: float
    n_transport: int
    n_5xx: int
    n_worker_timeout: int


@dataclass
class ResultatConfig:
    nom: str
    workers: int
    threads: int
    max_requetes: int
    jitter: int
    demarrage_s: float
    worker_class: str
    memoire: Memoire
    phases: list[PhaseCharge]
    n_worker_timeout: int
    n_autorestart: int
    n_oom: int
    cpu_nr_throttled: int
    cpu_throttled_usec: int
    healthz_reveil_p95_ms: float | None
    recyclage: Recyclage | None = None
    erreur: str = ""


@dataclass
class Rapport:
    memoire_max_octets: int
    cpu_max: str
    malloc_arena_max: str
    base: str
    stockage: str
    taille_fiche_octets: int
    n_epreuves: int
    duree_s: float
    echauffement_s: float
    gunicorn: str
    django: str
    python: str
    configs: list[ResultatConfig] = field(default_factory=list)


def centile(valeurs: list[float], p: float) -> float:
    """Centile linéaire (même convention que la méthode « linear » de NumPy)."""
    if not valeurs:
        raise ValueError("échantillon vide")
    xs = sorted(valeurs)
    if len(xs) == 1:
        return xs[0]
    rang = (len(xs) - 1) * (p / 100.0)
    bas = int(rang)
    haut = min(bas + 1, len(xs) - 1)
    poids = rang - bas
    return xs[bas] * (1.0 - poids) + xs[haut] * poids


def degradation(nouveau: float, reference: float) -> float:
    """Écart relatif. Positif : le candidat est plus lent que la référence."""
    if reference == 0:
        return float("inf") if nouveau > 0 else 0.0
    return (nouveau - reference) / reference


def mio(octets: float) -> float:
    return octets / (1024 * 1024)


def _sudo_ecrire(chemin: Path, contenu: str) -> None:
    subprocess.run(
        ["sudo", "-n", "tee", str(chemin)],
        input=contenu.encode(),
        stdout=subprocess.DEVNULL,
        check=True,
    )


def cgroup_courant() -> Path:
    for ligne in Path("/proc/self/cgroup").read_text(encoding="utf-8").splitlines():
        if ligne.startswith("0::"):
            return Path("/sys/fs/cgroup") / ligne[3:].lstrip("/")
    raise RuntimeError("cgroup du process introuvable")


def parent_controleurs(depart: Path) -> Path:
    """Plus proche ancêtre dont les enfants reçoivent cpu et memory."""
    courant = depart
    racine = Path("/sys/fs/cgroup")
    while courant != racine:
        parent = courant.parent
        try:
            controle = (parent / "cgroup.subtree_control").read_text(encoding="utf-8").split()
        except OSError:
            courant = parent
            continue
        if "cpu" in controle and "memory" in controle:
            return parent
        courant = parent
    raise RuntimeError("aucun cgroup parent n'expose cpu et memory")


def preparer_cgroup(parent: Path, nom: str, memoire: int, cpu_max: str) -> Path:
    chemin = parent / nom
    subprocess.run(["sudo", "-n", "mkdir", "-p", str(chemin)], check=True)
    _sudo_ecrire(chemin / "memory.max", f"{memoire}\n")
    _sudo_ecrire(chemin / "cpu.max", f"{cpu_max}\n")
    if (chemin / "memory.swap.max").exists():
        with contextlib.suppress(subprocess.CalledProcessError):
            _sudo_ecrire(chemin / "memory.swap.max", "0\n")
    # memory.current est déjà lisible ; on élargit le reste pour la sonde.
    subprocess.run(["sudo", "-n", "chmod", "a+rX", str(chemin)], check=True)
    lu_mem = (chemin / "memory.max").read_text(encoding="utf-8").strip()
    lu_cpu = (chemin / "cpu.max").read_text(encoding="utf-8").strip()
    if lu_mem != str(memoire):
        raise RuntimeError(f"memory.max relu {lu_mem}, attendu {memoire}")
    if lu_cpu != cpu_max:
        raise RuntimeError(f"cpu.max relu {lu_cpu!r}, attendu {cpu_max!r}")
    return chemin


def detruire_cgroup(chemin: Path) -> None:
    with contextlib.suppress(OSError):
        subprocess.run(["sudo", "-n", "rmdir", str(chemin)], check=False, capture_output=True)


def lire_memoire(chemin: Path) -> tuple[int, int, int]:
    """(memory.current, anon, somme VmRSS). La somme VmRSS compte deux fois les pages partagées."""
    courant = int((chemin / "memory.current").read_text(encoding="utf-8").strip())
    anon = 0
    for ligne in (chemin / "memory.stat").read_text(encoding="utf-8").splitlines():
        cle, valeur = ligne.split(maxsplit=1)
        if cle == "anon":
            anon = int(valeur)
            break
    rss = 0
    for pid in (chemin / "cgroup.procs").read_text(encoding="utf-8").split():
        try:
            statut = Path(f"/proc/{pid}/status").read_text(encoding="utf-8")
        except OSError:
            continue
        for ligne in statut.splitlines():
            if ligne.startswith("VmRSS:"):
                rss += int(ligne.split()[1]) * 1024
                break
    return courant, anon, rss


def lire_cpu(chemin: Path) -> tuple[int, int]:
    throttled = 0
    usec = 0
    for ligne in (chemin / "cpu.stat").read_text(encoding="utf-8").splitlines():
        cle, valeur = ligne.split(maxsplit=1)
        if cle == "nr_throttled":
            throttled = int(valeur)
        elif cle == "throttled_usec":
            usec = int(valeur)
    return throttled, usec


def lire_oom(chemin: Path) -> int:
    for ligne in (chemin / "memory.events").read_text(encoding="utf-8").splitlines():
        cle, valeur = ligne.split(maxsplit=1)
        if cle == "oom_kill":
            return int(valeur)
    return 0


class SondeMemoire:
    def __init__(self, chemin: Path) -> None:
        self.chemin = chemin
        self.phase = "demarrage"
        self.samples: list[tuple[float, str, int, int, int]] = []
        self._stop = threading.Event()
        self._fil = threading.Thread(target=self._boucle, name="sonde-memoire", daemon=True)
        self.t0 = time.perf_counter()

    def demarrer(self) -> None:
        self.t0 = time.perf_counter()
        self._fil.start()

    def _boucle(self) -> None:
        while not self._stop.is_set():
            try:
                courant, anon, rss = lire_memoire(self.chemin)
            except OSError:
                time.sleep(0.2)
                continue
            self.samples.append((time.perf_counter() - self.t0, self.phase, courant, anon, rss))
            self._stop.wait(0.2)

    def arreter(self) -> None:
        self._stop.set()
        if self._fil.is_alive():
            self._fil.join(timeout=2)

    def _valeurs(self, phase: str, index: int) -> list[int]:
        return [ligne[index] for ligne in self.samples if ligne[1] == phase]

    def mediane(self, phase: str, index: int) -> float:
        valeurs = self._valeurs(phase, index)
        if not valeurs:
            raise RuntimeError(f"aucun relevé mémoire pour la phase {phase}")
        return float(statistics.median(valeurs))

    def maximum(self, phases: set[str], index: int) -> float:
        valeurs = [ligne[index] for ligne in self.samples if ligne[1] in phases]
        if not valeurs:
            raise RuntimeError("aucun relevé mémoire pendant la charge")
        return float(max(valeurs))


def port_libre() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as prise:
        prise.bind(("127.0.0.1", 0))
        return int(prise.getsockname()[1])


def _entetes(secret: str) -> dict[str, str]:
    return {
        "X-Forwarded-Proto": "https",
        "X-Bellecopie-Front": secret,
        "Accept": "*/*",
        "Connection": "keep-alive",
    }


def _une_requete(
    hote: str,
    port: int,
    chemin: str,
    secret: str,
    timeout: float,
) -> tuple[int, float, bytes]:
    debut = time.perf_counter()
    connexion = http.client.HTTPConnection(hote, port, timeout=timeout)
    try:
        connexion.request("GET", chemin, headers=_entetes(secret))
        reponse = connexion.getresponse()
        corps = reponse.read()
        return reponse.status, time.perf_counter() - debut, corps
    finally:
        connexion.close()


def attendre_healthz(port: int, secret: str, t0: float, timeout: float) -> float:
    limite = time.perf_counter() + timeout
    derniere = ""
    while time.perf_counter() < limite:
        try:
            statut, _, corps = _une_requete("127.0.0.1", port, "/healthz", secret, timeout=2)
        except (OSError, http.client.HTTPException) as exc:
            derniere = type(exc).__name__
            time.sleep(0.05)
            continue
        if statut == 200 and b'"ok"' in corps:
            return time.perf_counter() - t0
        derniere = f"HTTP {statut}"
        time.sleep(0.05)
    raise RuntimeError(f"/healthz pas prêt après {timeout:.0f} s ({derniere})")


def boucle_charge(
    arret: threading.Event,
    hote: str,
    port: int,
    secret: str,
    chemins: list[str],
    decalage: int,
    seau: list[Echantillon],
    verrou: threading.Lock,
    timeout: float,
) -> None:
    connexion: http.client.HTTPConnection | None = None
    index = decalage
    while not arret.is_set():
        chemin = chemins[index % len(chemins)]
        index += 1
        if connexion is None:
            connexion = http.client.HTTPConnection(hote, port, timeout=timeout)
        debut = time.perf_counter()
        try:
            connexion.request("GET", chemin, headers=_entetes(secret))
            reponse = connexion.getresponse()
            reponse.read()
            statut = reponse.status
            fermer = reponse.will_close
        except (OSError, http.client.HTTPException):
            statut = 0
            fermer = True
        fin = time.perf_counter()
        if fermer and connexion is not None:
            connexion.close()
            connexion = None
        with verrou:
            seau.append(Echantillon(debut, fin, statut, chemin.split("?")[0]))
    if connexion is not None:
        connexion.close()


def charger(
    port: int,
    secret: str,
    chemins: list[str],
    concurrence: int,
    duree: float,
    timeout: float,
) -> list[Echantillon]:
    arret = threading.Event()
    seau: list[Echantillon] = []
    verrou = threading.Lock()
    fils = [
        threading.Thread(
            target=boucle_charge,
            name=f"charge-{i}",
            args=(arret, "127.0.0.1", port, secret, chemins, i, seau, verrou, timeout),
            daemon=True,
        )
        for i in range(concurrence)
    ]
    for fil in fils:
        fil.start()
    time.sleep(duree)
    arret.set()
    for fil in fils:
        fil.join(timeout=timeout + 2)
    return seau


def resumer_phase(concurrence: int, echantillons: list[Echantillon]) -> PhaseCharge:
    if not echantillons:
        raise RuntimeError(f"aucune requête en concurrence {concurrence}")
    durees = [e.duree for e in echantillons if e.statut != 0]
    if not durees:
        durees = [e.duree for e in echantillons]
    n_5xx = sum(1 for e in echantillons if e.statut >= 500)
    n_transport = sum(1 for e in echantillons if e.statut == 0)
    mauvais = sum(1 for e in echantillons if e.statut < 200 or e.statut >= 400)
    par_chemin: dict[str, list[float]] = {}
    for echantillon in echantillons:
        if echantillon.statut == 0:
            continue
        par_chemin.setdefault(echantillon.chemin, []).append(echantillon.duree)
    return PhaseCharge(
        concurrence=concurrence,
        n=len(echantillons),
        p50_ms=centile(durees, 50) * 1000,
        p95_ms=centile(durees, 95) * 1000,
        p99_ms=centile(durees, 99) * 1000,
        max_ms=max(durees) * 1000,
        taux_erreur=mauvais / len(echantillons),
        n_5xx=n_5xx,
        n_transport=n_transport,
        n_sup_1s=sum(1 for d in durees if d >= 1),
        n_sup_5s=sum(1 for d in durees if d >= 5),
        p95_par_chemin_ms={chemin: centile(vals, 95) * 1000 for chemin, vals in par_chemin.items()},
    )


def sonder_lent(
    port: int,
    secret: str,
    chemin: str,
    n: int,
    ecart: float,
) -> list[Echantillon]:
    """n requêtes espacées. Évite de brûler max-requests pendant un relevé au repos."""
    seau: list[Echantillon] = []
    for _ in range(n):
        debut = time.perf_counter()
        try:
            statut, _, _ = _une_requete("127.0.0.1", port, chemin, secret, timeout=10)
        except (OSError, http.client.HTTPException):
            statut = 0
        seau.append(Echantillon(debut, time.perf_counter(), statut, chemin))
        time.sleep(ecart)
    return seau


def silence_max(echantillons: list[Echantillon]) -> float:
    """Plus long intervalle entre deux réponses 2xx/3xx."""
    fins = sorted(e.fin for e in echantillons if 200 <= e.statut < 400)
    if len(fins) < 2:
        return float("inf")
    return max(b - a for a, b in zip(fins, fins[1:], strict=False))


LANCEUR = """
import os, sys, time
os.setsid()
open(sys.argv[1], "w", encoding="utf-8").write(str(os.getpid()))
while not os.path.exists(sys.argv[2]):
    time.sleep(0.02)
os.chdir(sys.argv[3])
os.execv(sys.argv[4], sys.argv[4:])
"""


class Serveur:
    def __init__(
        self,
        *,
        cgroup: Path,
        port: int,
        env: dict[str, str],
        journal: Path,
        workers: int,
        threads: int,
        max_requetes: int,
        jitter: int,
    ) -> None:
        self.cgroup = cgroup
        self.port = port
        self.env = env
        self.journal = journal
        self.workers = workers
        self.threads = threads
        self.max_requetes = max_requetes
        self.jitter = jitter
        self.pid = 0
        self.demarrage_s = 0.0
        self.worker_class = ""

    def demarrer(self, secret: str) -> None:
        repertoire = Path(self.env["BELLECOPIE_BENCH_TMP"])
        pidfile = repertoire / f"pid-{self.workers}x{self.threads}-{self.max_requetes}"
        gofile = repertoire / f"go-{self.workers}x{self.threads}-{self.max_requetes}"
        pidfile.unlink(missing_ok=True)
        gofile.unlink(missing_ok=True)
        commande = [
            sys.executable,
            "-m",
            "gunicorn",
            "config.wsgi:application",
            "--bind",
            f"127.0.0.1:{self.port}",
            "--workers",
            str(self.workers),
            "--threads",
            str(self.threads),
            "--max-requests",
            str(self.max_requetes),
            "--max-requests-jitter",
            str(self.jitter),
            "--timeout",
            "60",
            "--graceful-timeout",
            "25",
            "--keep-alive",
            "5",
            "--worker-tmp-dir",
            "/dev/shm",
            "--error-logfile",
            "-",
            "--access-logfile",
            "/dev/null",
            "--log-level",
            "info",
        ]
        journal = self.journal.open("w", encoding="utf-8", buffering=1)
        process = subprocess.Popen(
            [sys.executable, "-c", LANCEUR, str(pidfile), str(gofile), str(API), *commande],
            env=self.env,
            stdout=journal,
            stderr=subprocess.STDOUT,
            cwd=str(API),
        )
        del journal
        limite = time.perf_counter() + 10
        while not pidfile.exists():
            if process.poll() is not None:
                raise RuntimeError(f"lanceur terminé ({process.returncode})\n{self._queue()}")
            if time.perf_counter() > limite:
                process.kill()
                raise RuntimeError("le lanceur n'a pas écrit son pid")
            time.sleep(0.02)
        self.pid = int(pidfile.read_text(encoding="utf-8").strip())
        _sudo_ecrire(self.cgroup / "cgroup.procs", f"{self.pid}\n")
        cgroup_pid = Path(f"/proc/{self.pid}/cgroup").read_text(encoding="utf-8")
        if self.cgroup.name not in cgroup_pid:
            raise RuntimeError(f"le process {self.pid} n'est pas dans {self.cgroup}")
        t0 = time.perf_counter()
        gofile.write_text("go", encoding="utf-8")
        try:
            self.demarrage_s = attendre_healthz(self.port, secret, t0, timeout=45)
        except Exception:
            self.arreter()
            raise
        texte = self.journal.read_text(encoding="utf-8", errors="replace")
        for ligne in texte.splitlines():
            if "Using worker:" in ligne:
                self.worker_class = ligne.split("Using worker:", 1)[1].strip()
        if "gthread" not in self.worker_class:
            self.arreter()
            raise RuntimeError(f"worker inattendu : {self.worker_class or '(absent)'}")

    def _queue(self) -> str:
        try:
            return self.journal.read_text(encoding="utf-8", errors="replace")[-4000:]
        except OSError:
            return ""

    def journal_texte(self) -> str:
        return self.journal.read_text(encoding="utf-8", errors="replace")

    def arreter(self) -> None:
        if not self.pid:
            return
        try:
            os.killpg(self.pid, signal.SIGTERM)
        except ProcessLookupError:
            return
        limite = time.perf_counter() + 20
        while time.perf_counter() < limite:
            try:
                os.kill(self.pid, 0)
            except ProcessLookupError:
                self.pid = 0
                return
            time.sleep(0.1)
        with contextlib.suppress(ProcessLookupError):
            os.killpg(self.pid, signal.SIGKILL)
        self.pid = 0


def compter_journal(texte: str, motif: str) -> int:
    return sum(1 for ligne in texte.splitlines() if motif in ligne)


def memoire_depuis(sonde: SondeMemoire) -> Memoire:
    repos = sonde.mediane("repos", 2)
    repos_anon = sonde.mediane("repos", 3)
    repos_rss = sonde.mediane("repos", 4)
    apres = sonde.mediane("apres_reveil", 2)
    apres_anon = sonde.mediane("apres_reveil", 3)
    phases_charge = {nom for _, nom, *_ in sonde.samples if nom.startswith("charge")}
    return Memoire(
        repos_mio=mio(repos),
        repos_anon_mio=mio(repos_anon),
        repos_rss_mio=mio(repos_rss),
        apres_reveil_mio=mio(apres),
        apres_reveil_anon_mio=mio(apres_anon),
        pic_mio=mio(sonde.maximum(phases_charge, 2)),
        pic_anon_mio=mio(sonde.maximum(phases_charge, 3)),
        apres_mio=mio(sonde.mediane("apres", 2)),
        apres_anon_mio=mio(sonde.mediane("apres", 3)),
        delta_reveil_mio=mio(apres - repos),
    )


def verifier_jeu(port: int, secret: str, chemins: dict[str, int]) -> None:
    for chemin, minimum in chemins.items():
        try:
            statut, _, corps = _une_requete("127.0.0.1", port, chemin, secret, timeout=30)
        except (OSError, http.client.HTTPException) as exc:
            raise RuntimeError(f"{chemin} injoignable ({type(exc).__name__})") from exc
        if statut != 200:
            raise RuntimeError(f"{chemin} a répondu {statut}, corps {corps[:180]!r}")
        if len(corps) < minimum:
            raise RuntimeError(f"{chemin} : {len(corps)} octets, minimum {minimum}")


def executer_config(
    *,
    nom: str,
    workers: int,
    threads: int,
    max_requetes: int,
    jitter: int,
    cgroup: Path,
    port: int,
    env: dict[str, str],
    secret: str,
    chemins: list[str],
    controles: dict[str, int],
    concurrences: list[int],
    duree: float,
    echauffement: float,
    journal: Path,
) -> ResultatConfig:
    print(f"\n=== {nom}  workers={workers} threads={threads} ===", flush=True)
    oom_avant = lire_oom(cgroup)
    cpu_avant, usec_avant = lire_cpu(cgroup)
    serveur = Serveur(
        cgroup=cgroup,
        port=port,
        env=env,
        journal=journal,
        workers=workers,
        threads=threads,
        max_requetes=max_requetes,
        jitter=jitter,
    )
    sonde = SondeMemoire(cgroup)
    try:
        serveur.demarrer(secret)
        print(f"  démarrage {serveur.demarrage_s:.2f} s, worker {serveur.worker_class}", flush=True)
        verifier_jeu(port, secret, controles)
        sonde.demarrer()
        # Le fil dort 20 s à partir de l'import du worker, juste avant le premier /healthz.
        t_pret = time.perf_counter()
        sonde.phase = "repos"
        time.sleep(8)
        attente = (t_pret + DELAI_REVEIL_FIL_S + 2) - time.perf_counter()
        if attente > 0:
            sonde.phase = "attente_reveil"
            time.sleep(attente)
        sonde.phase = "apres_reveil"
        # Quelques sondes, pas une rafale : 500 /healthz recycleraient le worker
        # et le relevé « après réveil » ne serait plus le fil de synchro.
        healthz = sonder_lent(port, secret, "/healthz", 8, 0.7)
        sonde.phase = "transition"
        phases: list[PhaseCharge] = []
        for concurrence in concurrences:
            print(f"  échauffement c={concurrence} ({echauffement:.0f} s)", flush=True)
            sonde.phase = f"charge_echauffement_c{concurrence}"
            essai = charger(port, secret, chemins, concurrence, echauffement, timeout=20)
            if essai:
                resume_essai = resumer_phase(concurrence, essai)
                if resume_essai.taux_erreur > 0.02:
                    raise RuntimeError(
                        f"échauffement c={concurrence} : {resume_essai.taux_erreur:.1%} d'erreurs "
                        f"(5xx={resume_essai.n_5xx}, transport={resume_essai.n_transport})"
                    )
            print(f"  mesure c={concurrence} ({duree:.0f} s)", flush=True)
            sonde.phase = f"charge_c{concurrence}"
            echantillons = charger(port, secret, chemins, concurrence, duree, timeout=20)
            phase = resumer_phase(concurrence, echantillons)
            phases.append(phase)
            print(
                f"    n={phase.n} p50={phase.p50_ms:.1f} ms p95={phase.p95_ms:.1f} ms "
                f"p99={phase.p99_ms:.1f} ms err={phase.taux_erreur:.2%} "
                f">5s={phase.n_sup_5s}",
                flush=True,
            )
        sonde.phase = "apres"
        time.sleep(8)
        mem = memoire_depuis(sonde)
        reponses_healthz = [e.duree for e in healthz if e.statut == 200]
        healthz_p95 = centile(reponses_healthz, 95) * 1000 if reponses_healthz else None
        texte = serveur.journal_texte()
        cpu_apres, usec_apres = lire_cpu(cgroup)
        return ResultatConfig(
            nom=nom,
            workers=workers,
            threads=threads,
            max_requetes=max_requetes,
            jitter=jitter,
            demarrage_s=serveur.demarrage_s,
            worker_class=serveur.worker_class,
            memoire=mem,
            phases=phases,
            n_worker_timeout=compter_journal(texte, "WORKER TIMEOUT"),
            n_autorestart=compter_journal(texte, "Autorestarting worker"),
            n_oom=lire_oom(cgroup) - oom_avant,
            cpu_nr_throttled=cpu_apres - cpu_avant,
            cpu_throttled_usec=usec_apres - usec_avant,
            healthz_reveil_p95_ms=healthz_p95,
        )
    finally:
        sonde.arreter()
        serveur.arreter()
        # La socket peut rester en TIME_WAIT ; gunicorn réutilise l'adresse.
        time.sleep(0.5)


def executer_recyclage(
    *,
    workers: int,
    threads: int,
    cgroup: Path,
    port: int,
    env: dict[str, str],
    secret: str,
    chemins: list[str],
    journal: Path,
    max_requetes: int,
    duree: float,
) -> Recyclage:
    print(
        f"\n=== recyclage {workers}×{threads}  max-requests={max_requetes} ===",
        flush=True,
    )
    serveur = Serveur(
        cgroup=cgroup,
        port=port,
        env=env,
        journal=journal,
        workers=workers,
        threads=threads,
        max_requetes=max_requetes,
        jitter=0,
    )
    try:
        serveur.demarrer(secret)
        echantillons = charger(port, secret, chemins, 4, duree, timeout=20)
        texte = serveur.journal_texte()
        if not echantillons:
            raise RuntimeError("recyclage : aucune requête")
        durees = [e.duree for e in echantillons]
        resultat = Recyclage(
            max_requetes=max_requetes,
            n_autorestart=compter_journal(texte, "Autorestarting worker"),
            n=len(echantillons),
            latence_max_ms=max(durees) * 1000,
            silence_s=silence_max(echantillons),
            n_transport=sum(1 for e in echantillons if e.statut == 0),
            n_5xx=sum(1 for e in echantillons if e.statut >= 500),
            n_worker_timeout=compter_journal(texte, "WORKER TIMEOUT"),
        )
        print(
            f"  redémarrages={resultat.n_autorestart} silence={resultat.silence_s:.2f} s "
            f"max={resultat.latence_max_ms:.0f} ms transport={resultat.n_transport} "
            f"5xx={resultat.n_5xx}",
            flush=True,
        )
        return resultat
    finally:
        serveur.arreter()
        time.sleep(0.5)


def semer(env: dict[str, str]) -> tuple[list[str], dict[str, int], int]:
    for cle, valeur in env.items():
        if cle == "BELLECOPIE_BENCH_TMP":
            continue
        os.environ[cle] = valeur
    for cle in list(os.environ):
        if cle.startswith(("R2_", "AWS_", "RENDER_")) or cle in {
            "DATABASE_URL_RUNTIME",
            "BELLECOPIE_DB_RUNTIME",
        }:
            os.environ.pop(cle, None)
    sys.path.insert(0, str(API))
    os.chdir(API)
    import django

    django.setup()
    from catalog.cles import cle_annale, cle_copie, segments_epreuve
    from catalog.models import ExamContext, GeneratedCopy
    from django.core.management import call_command
    from django.db import connections

    call_command("migrate", interactive=False, verbosity=1)
    call_command("seed_demo", verbosity=1)

    docs = Path(env["BELLECOPIE_DOCUMENTS_DIR"])
    segments = segments_epreuve("Banc", "MP", "Maths A", 2024)
    cle_sujet_md = cle_annale(segments, "sujet", "md")
    cle_sujet_pdf = cle_annale(segments, "sujet", "pdf")
    cle_copie_md = cle_copie(segments, "banc", "md")
    for cle, contenu in (
        (cle_sujet_md, b"# Sujet de banc\n\nEnonce court, fichier local.\n"),
        (cle_sujet_pdf, b"%PDF-1.1\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF\n"),
        (cle_copie_md, b"# Copie de banc\n\nCorps court pour la route document.\n"),
    ):
        destination = docs / cle
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(contenu)

    filler = b"Soit f un endomorphisme. On raisonne par recurrence. "
    corps = b"Fiche de banc, corps local.\n\n"
    while len(corps) < TAILLE_FICHE:
        corps += filler
    corps = corps[:TAILLE_FICHE]

    epreuve, _ = ExamContext.objects.update_or_create(
        slug="banc-lourd-mp-maths-a-2024",
        defaults={
            "concours": "Banc",
            "filiere": "MP",
            "matiere": "Maths A",
            "annee": 2024,
            "has_sujet": True,
            "has_rapport": False,
            "chemin_sujet_md": cle_sujet_md,
            "cles_annales": [cle_sujet_md, cle_sujet_pdf],
            "cles_copies": [cle_copie_md],
        },
    )
    GeneratedCopy.objects.update_or_create(
        epreuve=epreuve,
        provider="banc",
        defaults={
            "model": "banc",
            "contenu": corps.decode("ascii"),
            "analyse": "",
            "avec_rapport_jury": True,
            "meta": {"banc": True},
            "published": True,
        },
    )
    for indice in range(24):
        annee = 2000 + indice
        ExamContext.objects.update_or_create(
            slug=f"banc-leger-mp-maths-a-{annee}",
            defaults={
                "concours": "Banc",
                "filiere": "MP",
                "matiere": "Maths A",
                "annee": annee,
                "has_sujet": False,
                "has_rapport": False,
            },
        )
    n = ExamContext.objects.count()
    connections.close_all()
    # WAL : les threads du worker lisent pendant que rien n'écrit.
    import sqlite3

    base = env["DATABASE_URL"].removeprefix("sqlite:///")
    with sqlite3.connect(base) as con:
        con.execute("PRAGMA journal_mode=WAL")
        con.execute("PRAGMA busy_timeout=5000")

    lourd = "banc-lourd-mp-maths-a-2024"
    leger = "demo_mp_maths-a_2024"
    chemins = [
        modele.format(lourd=lourd, leger=leger, markdown=cle_copie_md, pdf=cle_sujet_pdf)
        for modele in PHRASES_CHARGE
    ]
    controles = {
        "/healthz": 10,
        "/api/catalog/epreuves/": 100,
        f"/api/catalog/epreuves/{lourd}/": TAILLE_FICHE,
        f"/api/catalog/documents/{cle_copie_md}": 10,
        f"/api/catalog/documents/{cle_sujet_pdf}": 8,
    }
    return chemins, controles, n


def environnement(secret: str, base: Path, docs: Path, tmp: Path) -> dict[str, str]:
    return {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
        "LANG": os.environ.get("LANG", "C.UTF-8"),
        "LC_ALL": os.environ.get("LC_ALL", "C.UTF-8"),
        "USER": os.environ.get("USER", ""),
        "VIRTUAL_ENV": os.environ.get("VIRTUAL_ENV", ""),
        "PYTHONUNBUFFERED": "1",
        "PYTHONDONTWRITEBYTECODE": "1",
        "DJANGO_SETTINGS_MODULE": "config.settings",
        "DJANGO_DEBUG": "false",
        "DJANGO_SECRET_KEY": secret,
        "DJANGO_ALLOWED_HOSTS": "localhost,127.0.0.1",
        "BELLECOPIE_FRONT_SECRET": secret,
        "DOCUMENT_STORAGE": "local",
        "BELLECOPIE_DOCUMENTS_DIR": str(docs),
        "DATABASE_URL": f"sqlite:///{base}",
        "API_THROTTLE_ANON": "1000000/min",
        "MALLOC_ARENA_MAX": "2",
        "BELLECOPIE_BENCH_TMP": str(tmp),
    }


def _nb(valeur: float, decimales: int = 1) -> str:
    texte = f"{valeur:.{decimales}f}".replace(".", ",")
    return texte


def _phase(config: ResultatConfig, concurrence: int) -> PhaseCharge:
    for phase in config.phases:
        if phase.concurrence == concurrence:
            return phase
    raise KeyError(concurrence)


def rediger(rapport: Rapport) -> str:
    par_nom = {config.nom: config for config in rapport.configs}
    ref = par_nom.get("2x2")
    alt = par_nom.get("1x4")
    lignes = [
        "# Banc local : 2×2 contre 1×4 (gthread)",
        "",
        "Mesure sur cette machine seulement. Ni la base de prod ni le stockage objet",
        "ne sont contactés. Plafond du cgroup : "
        f"{rapport.memoire_max_octets // (1024 * 1024)} Mio, CPU `{rapport.cpu_max}` "
        f"(0,5 CPU), `MALLOC_ARENA_MAX={rapport.malloc_arena_max}`.",
        "",
        f"Python {rapport.python}, Django {rapport.django}, gunicorn {rapport.gunicorn}.",
        f"Base SQLite, stockage fichiers local, {rapport.n_epreuves} épreuves dont une fiche "
        f"de {_nb(rapport.taille_fiche_octets / (1024 * 1024))} Mio. "
        f"Échauffement {_nb(rapport.echauffement_s, 0)} s puis "
        f"{_nb(rapport.duree_s, 0)} s par palier de concurrence.",
        "",
        "Le fil de synchro démarre avec gunicorn, dort 20 s, puis ne lance pas la commande :",
        "sans Postgres le verrou n'existe pas, et les variables du seau sont absentes.",
        "Aucun objet distant n'est lu, écrit, déplacé ou supprimé.",
        "",
    ]
    if ref is None or alt is None or ref.erreur or alt.erreur:
        lignes.append("La comparaison est incomplète.")
        for config in rapport.configs:
            if config.erreur:
                lignes.append(f"- {config.nom} : {config.erreur}")
        lignes.append("")
        return "\n".join(lignes)

    lignes.extend(
        [
            "## Mémoire",
            "",
            "Mémoire du cgroup (`memory.current`, cache fichier compris) et mémoire anonyme.",
            "La somme VmRSS compte les pages partagées dans chaque process.",
            "",
            "| | 2×2 | 1×4 | écart (2×2 − 1×4) |",
            "|---|---:|---:|---:|",
        ]
    )
    couples = [
        ("Repos (Mio)", ref.memoire.repos_mio, alt.memoire.repos_mio),
        ("Repos anonyme (Mio)", ref.memoire.repos_anon_mio, alt.memoire.repos_anon_mio),
        ("Repos, somme VmRSS (Mio)", ref.memoire.repos_rss_mio, alt.memoire.repos_rss_mio),
        (
            "Après le réveil du fil (Mio)",
            ref.memoire.apres_reveil_mio,
            alt.memoire.apres_reveil_mio,
        ),
        ("Pic pendant la charge (Mio)", ref.memoire.pic_mio, alt.memoire.pic_mio),
        ("Pic anonyme (Mio)", ref.memoire.pic_anon_mio, alt.memoire.pic_anon_mio),
        ("Après la charge (Mio)", ref.memoire.apres_mio, alt.memoire.apres_mio),
        ("Delta réveil du fil (Mio)", ref.memoire.delta_reveil_mio, alt.memoire.delta_reveil_mio),
    ]
    for libelle, gauche, droite in couples:
        lignes.append(f"| {libelle} | {_nb(gauche)} | {_nb(droite)} | {_nb(gauche - droite)} |")
    lignes.extend(
        [
            "",
            "## Latence",
            "",
            "Même mélange : `/healthz`, liste du catalogue, fiche lourde (deux fois),",
            "Markdown, PDF, fiche légère. Centiles sur les requêtes qui ont obtenu une réponse.",
            "Les deux configs utilisent `--max-requests 500 --max-requests-jitter 100`.",
            "",
            "| Palier | | p50 (ms) | p95 (ms) | p99 (ms) | max (ms) | erreurs | > 5 s |",
            "|---|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for concurrence in sorted({p.concurrence for p in ref.phases}):
        for config in (ref, alt):
            phase = _phase(config, concurrence)
            lignes.append(
                f"| {concurrence} | {config.nom} | {_nb(phase.p50_ms)} | {_nb(phase.p95_ms)} | "
                f"{_nb(phase.p99_ms)} | {_nb(phase.max_ms, 0)} | "
                f"{_nb(100 * phase.taux_erreur, 2)} % | {phase.n_sup_5s} |"
            )
    if any(phase.concurrence == 4 for phase in ref.phases):
        p50 = degradation(_phase(alt, 4).p50_ms, _phase(ref, 4).p50_ms)
        p95 = degradation(_phase(alt, 4).p95_ms, _phase(ref, 4).p95_ms)
        lignes.extend(
            [
                "",
                "En concurrence 4, écart relatif 1×4 contre 2×2 : "
                f"p50 {_nb(100 * p50, 1)} %, p95 {_nb(100 * p95, 1)} % "
                "(positif : 1×4 plus lent).",
                "",
            ]
        )
    else:
        lignes.extend(["", "Pas de palier en concurrence 4 dans cette exécution.", ""])
    lignes.extend(
        [
            "## Démarrage, plafond, réveil du fil",
            "",
            "| | 2×2 | 1×4 |",
            "|---|---:|---:|",
            f"| Démarrage jusqu'au premier /healthz 200 (s) | {_nb(ref.demarrage_s, 2)} | "
            f"{_nb(alt.demarrage_s, 2)} |",
            f"| WORKER TIMEOUT | {ref.n_worker_timeout} | {alt.n_worker_timeout} |",
            f"| Recyclages max-requests pendant la mesure | {ref.n_autorestart} | "
            f"{alt.n_autorestart} |",
            f"| oom_kill du cgroup | {ref.n_oom} | {alt.n_oom} |",
            f"| Périodes CPU throttled | {ref.cpu_nr_throttled} | {alt.cpu_nr_throttled} |",
            f"| Temps CPU throttled (ms) | {_nb(ref.cpu_throttled_usec / 1000, 0)} | "
            f"{_nb(alt.cpu_throttled_usec / 1000, 0)} |",
            f"| p95 /healthz autour du réveil (ms) | "
            f"{_nb(ref.healthz_reveil_p95_ms or 0)} | {_nb(alt.healthz_reveil_p95_ms or 0)} |",
            "",
            "Le p95 de `/healthz` ci-dessus couvre la fenêtre où le fil se réveille.",
            "Il ne couvre pas un passage de synchro : la commande n'est pas lancée.",
            "",
            "## Recyclage forcé",
            "",
            "Seuil abaissé (`--max-requests` petit, jitter 0) pour observer le trou "
            "sans attendre 500 requêtes. Le mécanisme est le même qu'en service : "
            "le worker finit, sort, le maître en relance un.",
            "",
            "| | redémarrages | silence (s) | latence max (ms) | erreurs transport | 5xx | "
            "WORKER TIMEOUT |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for config in (ref, alt):
        recyclage = config.recyclage
        if recyclage is None:
            lignes.append(f"| {config.nom} |  |  |  |  |  |  |")
            continue
        silence = "∞" if recyclage.silence_s == float("inf") else _nb(recyclage.silence_s, 2)
        lignes.append(
            f"| {config.nom} | {recyclage.n_autorestart} | {silence} | "
            f"{_nb(recyclage.latence_max_ms, 0)} | {recyclage.n_transport} | "
            f"{recyclage.n_5xx} | {recyclage.n_worker_timeout} |"
        )
    lignes.extend(["", "## Critères", ""])
    lignes.extend(_criteres(ref, alt))
    lignes.extend(["", "## Limites par rapport à la prod", ""])
    lignes.extend(
        [
            "- La base est un SQLite local, pas le Postgres du service. Les lectures "
            "n'attendent presque pas le réseau, donc le GIL pèse plus ici "
            "que devant une base distante.",
            "- Le catalogue est un semis local (fixtures de démo, épreuves synthétiques, "
            "une fiche de 1,5 Mio). Il est bien plus petit que le catalogue publié.",
            "- Les PDF et Markdown viennent du disque. Le client du stockage objet "
            "n'est pas chargé, et le cache Markdown distant reste vide.",
            "- Le fil de synchro se réveille mais ne fait rien. Le critère « /healthz sous 1 s "
            "pendant la synchro » et l'absence de WORKER TIMEOUT *pendant* cette synchro "
            "ne sont pas établis.",
            "- Il n'y a pas de proxy devant gunicorn. Un échec de transport ici est ce qu'un proxy "
            "pourrait transformer en 502 ; un 200 lent n'est pas un 502.",
            "- Le plafond 0,5 CPU est celui du cgroup (colonne throttled). "
            "La charge est une rafale de quelques minutes, pas le débit d'une journée.",
            "- `--max-requests 500` avec ce débit recycle bien plus souvent qu'au trafic réel. "
            "Les centiles p50/p95 bougent peu pour quelques trous ; le p99, le maximum et "
            "l'essai de recyclage forcé portent ce risque.",
            "",
        ]
    )
    return "\n".join(lignes)


def _criteres(ref: ResultatConfig, alt: ResultatConfig) -> list[str]:
    gain = ref.memoire.repos_mio - alt.memoire.repos_mio
    pic_ok = alt.memoire.pic_mio < 450
    mem_ok = gain >= 50 and pic_ok
    try:
        p50 = degradation(_phase(alt, 4).p50_ms, _phase(ref, 4).p50_ms)
        p95 = degradation(_phase(alt, 4).p95_ms, _phase(ref, 4).p95_ms)
        latence_ok = p50 <= 0.10 and p95 <= 0.20
        latence_texte = f"p50 {_nb(100 * p50, 1)} %, p95 {_nb(100 * p95, 1)} %"
    except KeyError:
        latence_ok = False
        latence_texte = "palier concurrence 4 absent"
    timeout_ok = (
        ref.n_worker_timeout == 0
        and alt.n_worker_timeout == 0
        and (ref.recyclage is None or ref.recyclage.n_worker_timeout == 0)
        and (alt.recyclage is None or alt.recyclage.n_worker_timeout == 0)
    )
    cinq = sum(phase.n_5xx for phase in ref.phases + alt.phases)
    if ref.recyclage:
        cinq += ref.recyclage.n_5xx
    if alt.recyclage:
        cinq += alt.recyclage.n_5xx
    cinq_ok = cinq == 0 and ref.n_oom == 0 and alt.n_oom == 0
    recyclage = alt.recyclage
    if recyclage is None:
        rec_ok = False
        rec_texte = "essai de recyclage absent"
    else:
        rec_ok = (
            recyclage.silence_s < 5
            and recyclage.n_5xx == 0
            and recyclage.n_transport == 0
            and recyclage.n_autorestart >= 1
        )
        rec_texte = (
            f"silence {_nb(recyclage.silence_s, 2)} s, "
            f"transport {recyclage.n_transport}, 5xx {recyclage.n_5xx}, "
            f"redémarrages {recyclage.n_autorestart}"
        )
    lignes = [
        f"- Repos inférieur d'au moins 50 Mio et pic sous 450 Mio : "
        f"{'tenu' if mem_ok else 'non tenu'} "
        f"(gain repos {_nb(gain)} Mio, pic 1×4 {_nb(alt.memoire.pic_mio)} Mio).",
        f"- p50 ≤ +10 % et p95 ≤ +20 % en concurrence 4 : "
        f"{'tenu' if latence_ok else 'non tenu'} ({latence_texte}).",
        "- `/healthz` sous 1 s pendant la synchro : non établi (commande non lancée).",
        f"- Aucun WORKER TIMEOUT au démarrage : {'tenu' if timeout_ok else 'non tenu'}.",
        f"- Recyclage 1×4 : moins de 5 s sans réponse, aucun échec : "
        f"{'tenu' if rec_ok else 'non tenu'} ({rec_texte}).",
        f"- Zéro erreur 5xx et zéro oom_kill : "
        f"{'tenu' if cinq_ok else 'non tenu'} ({cinq} réponses 5xx).",
    ]
    mesures_ok = mem_ok and latence_ok and timeout_ok and rec_ok and cinq_ok
    if mesures_ok:
        decision = (
            "Recommandation : passer à 1×4 au vu des critères mesurés sur ce banc. "
            "Le critère de synchro reste ouvert : ne pas traiter ce résultat comme un feu vert "
            "tant que ce passage n'a pas été observé sans écriture distante."
        )
    else:
        decision = (
            "Recommandation : rester en 2×2. Au moins un critère mesuré n'est pas tenu, "
            "ou le recyclage du seul worker n'est pas dans la limite."
        )
    return [decision, "", *lignes]


def ecrire_json(chemin: Path, rapport: Rapport) -> None:
    chemin.write_text(
        json.dumps(asdict(rapport), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def verifier_calculs() -> None:
    valeurs = [float(i) for i in range(1, 101)]
    if abs(centile(valeurs, 50) - 50.5) > 1e-9:
        raise SystemExit("centile p50 inattendu")
    if abs(centile(valeurs, 95) - 95.05) > 1e-6:
        raise SystemExit("centile p95 inattendu")
    if abs(degradation(110, 100) - 0.10) > 1e-9:
        raise SystemExit("dégradation inattendue")
    silence = silence_max(
        [
            Echantillon(0, 1, 200, "/healthz"),
            Echantillon(1, 1.2, 200, "/healthz"),
            Echantillon(1.2, 4.0, 200, "/healthz"),
        ]
    )
    if abs(silence - 2.8) > 1e-9:
        raise SystemExit("silence inattendu")


def main(argv: list[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(description=__doc__)
    analyseur.add_argument("--sortie", type=Path, help="JSON des mesures")
    analyseur.add_argument("--rapport", type=Path, help="compte-rendu Markdown")
    analyseur.add_argument("--duree", type=float, default=120, help="secondes de mesure par palier")
    analyseur.add_argument("--echauffement", type=float, default=15)
    analyseur.add_argument("--concurrences", default="1,4,8")
    analyseur.add_argument("--memoire-octets", type=int, default=MEMOIRE_DEFAUT)
    analyseur.add_argument("--cpu-max", default=CPU_MAX_DEFAUT)
    analyseur.add_argument("--recyclage-requetes", type=int, default=40)
    analyseur.add_argument("--recyclage-duree", type=float, default=45)
    analyseur.add_argument("--sans-recyclage", action="store_true")
    analyseur.add_argument(
        "--configs",
        default="2x2,1x4",
        help="sous-ensemble parmi 2x2 et 1x4",
    )
    analyseur.add_argument("--verifier-calculs", action="store_true")
    args = analyseur.parse_args(argv)
    if args.verifier_calculs:
        verifier_calculs()
        print("calculs ok")
        return 0

    if args.sortie is None:
        analyseur.error("--sortie est requis hors --verifier-calculs")

    import django
    import gunicorn

    concurrences = [int(morceau) for morceau in args.concurrences.split(",") if morceau]
    demandes = [morceau.strip() for morceau in args.configs.split(",") if morceau.strip()]
    grilles = {"2x2": (2, 2), "1x4": (1, 4)}
    for nom in demandes:
        if nom not in grilles:
            analyseur.error(f"config inconnue : {nom}")

    tmp = Path(os.environ.get("BELLECOPIE_BENCH_TMP", "/tmp/bench-gthread"))
    tmp.mkdir(parents=True, exist_ok=True)
    base = tmp / "banc.sqlite3"
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    for residu in tmp.glob("banc.sqlite3*"):
        residu.unlink()

    secret = os.urandom(16).hex()
    env = environnement(secret, base, docs, tmp)
    print("semis local…", flush=True)
    chemins, controles, n_epreuves = semer(env)
    print(f"  {n_epreuves} épreuves, fiche {TAILLE_FICHE} octets", flush=True)

    parent = parent_controleurs(cgroup_courant())
    cgroup = preparer_cgroup(
        parent, f"bench-gthread-{os.getpid()}", args.memoire_octets, args.cpu_max
    )
    print(f"cgroup {cgroup} memory.max={args.memoire_octets} cpu.max={args.cpu_max}", flush=True)
    port = port_libre()
    rapport = Rapport(
        memoire_max_octets=args.memoire_octets,
        cpu_max=args.cpu_max,
        malloc_arena_max="2",
        base="sqlite",
        stockage="local",
        taille_fiche_octets=TAILLE_FICHE,
        n_epreuves=n_epreuves,
        duree_s=args.duree,
        echauffement_s=args.echauffement,
        gunicorn=gunicorn.__version__,
        django=django.get_version(),
        python=sys.version.split()[0],
        configs=[],
    )
    try:
        for nom in demandes:
            workers, threads = grilles[nom]
            journal = tmp / f"gunicorn-{nom}.log"
            try:
                config = executer_config(
                    nom=nom,
                    workers=workers,
                    threads=threads,
                    max_requetes=500,
                    jitter=100,
                    cgroup=cgroup,
                    port=port,
                    env=env,
                    secret=secret,
                    chemins=chemins,
                    controles=controles,
                    concurrences=concurrences,
                    duree=args.duree,
                    echauffement=args.echauffement,
                    journal=journal,
                )
            except Exception as exc:
                config = ResultatConfig(
                    nom=nom,
                    workers=workers,
                    threads=threads,
                    max_requetes=500,
                    jitter=100,
                    demarrage_s=0,
                    worker_class="",
                    memoire=Memoire(0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                    phases=[],
                    n_worker_timeout=0,
                    n_autorestart=0,
                    n_oom=0,
                    cpu_nr_throttled=0,
                    cpu_throttled_usec=0,
                    healthz_reveil_p95_ms=None,
                    erreur=str(exc),
                )
                print(f"  échec {nom} : {exc}", flush=True)
                journal_texte = journal.read_text(encoding="utf-8", errors="replace")[-2000:]
                if journal_texte:
                    print(journal_texte, flush=True)
            if not args.sans_recyclage and not config.erreur:
                journal_r = tmp / f"gunicorn-{nom}-recyclage.log"
                try:
                    config.recyclage = executer_recyclage(
                        workers=workers,
                        threads=threads,
                        cgroup=cgroup,
                        port=port,
                        env=env,
                        secret=secret,
                        chemins=chemins,
                        journal=journal_r,
                        max_requetes=args.recyclage_requetes,
                        duree=args.recyclage_duree,
                    )
                except Exception as exc:
                    config.erreur = f"recyclage : {exc}"
                    print(f"  échec recyclage {nom} : {exc}", flush=True)
            rapport.configs.append(config)
            ecrire_json(args.sortie, rapport)
    finally:
        detruire_cgroup(cgroup)

    ecrire_json(args.sortie, rapport)
    if args.rapport:
        args.rapport.parent.mkdir(parents=True, exist_ok=True)
        args.rapport.write_text(rediger(rapport), encoding="utf-8")
        print(f"rapport {args.rapport}", flush=True)
    print(f"json {args.sortie}", flush=True)
    return 0 if all(not config.erreur for config in rapport.configs) else 1


if __name__ == "__main__":
    sys.exit(main())
