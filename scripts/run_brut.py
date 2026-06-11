"""Run « modèle brut » : le sujet PDF + un prompt minimal, rien d'autre.

But : mesurer la performance du modèle nu (sans prompt système, sans programmes, sans
rapport de jury, sans méthodologie ni format imposé) pour la comparer à la version
« avec environnement » (prompt système + documents) produite par le pipeline.

Le message envoyé = [ PDF du sujet ,  « Résous le sujet suivant. » ]. Effort max,
thinking adaptatif (Opus) / toujours actif (Fable). Continuation auto si tronqué.

Sortie : `corriges/corrige_{slug}_{provider}_brut.md` (+ `.meta.json` jumeau).

Usage :
  python scripts/run_brut.py --provider opus  --sujet <PDF> --slug x-ens_mp_maths-a_2022
  python scripts/run_brut.py --provider fable --sujet <PDF> --slug x-ens_mp_maths-a_2022
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
import time
from datetime import datetime
from pathlib import Path

import anthropic

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from prepa import config  # noqa: E402

PRIX = {"opus": (5.0, 25.0), "fable": (10.0, 50.0)}
PROMPT = "Résous le sujet suivant."
MAX_PARTIES = 6
RELANCE = ("Continue exactement là où tu t'es arrêté — au milieu d'une phrase ou d'une "
           "formule si besoin — sans répéter ni reformuler ce qui précède, jusqu'à la fin.")


def pdf_block(path: Path) -> dict:
    return {"type": "document", "source": {"type": "base64", "media_type": "application/pdf",
            "data": base64.standard_b64encode(path.read_bytes()).decode()}}


def suivre(stream, nom: str) -> None:
    pensee = 0
    phase = None
    for event in stream:
        if event.type == "content_block_start":
            t = event.content_block.type
            if t in ("thinking", "text") and t != phase:
                phase = t
                lib = "réflexion" if t == "thinking" else "rédaction"
                print(f"\n[{nom}] {lib}…", end="", file=sys.stderr, flush=True)
        elif event.type == "content_block_delta":
            d = event.delta
            if d.type == "thinking_delta":
                pensee += len(d.thinking)
                print(f"\r[{nom}] réflexion… {pensee} c.   ", end="", file=sys.stderr, flush=True)
    print(file=sys.stderr)


def generer(provider: str, sujet: Path, effort: str, max_tokens: int) -> tuple[str, dict]:
    config.require_env("ANTHROPIC_API_KEY")
    client = anthropic.Anthropic()
    model = config.FABLE_MODEL if provider == "fable" else config.ANTHROPIC_MODEL

    base = dict(model=model, max_tokens=max_tokens, output_config={"effort": effort})
    # Fable : thinking toujours actif, on n'envoie PAS le paramètre. Opus : adaptatif.
    if provider != "fable":
        base["thinking"] = {"type": "adaptive", "display": "summarized"}

    content = [pdf_block(sujet), {"type": "text", "text": PROMPT}]
    messages = [{"role": "user", "content": content}]
    parts: list[str] = []
    tot = {"input": 0, "cache_creation": 0, "cache_read": 0, "output": 0}
    n = 0
    stop = None
    debut = time.monotonic()
    while True:
        n += 1
        with client.messages.stream(**dict(base, messages=messages)) as stream:
            suivre(stream, provider)
            msg = stream.get_final_message()
        parts.append("".join(b.text for b in msg.content if b.type == "text"))
        u = msg.usage
        tot["input"] += getattr(u, "input_tokens", 0) or 0
        tot["cache_creation"] += getattr(u, "cache_creation_input_tokens", 0) or 0
        tot["cache_read"] += getattr(u, "cache_read_input_tokens", 0) or 0
        tot["output"] += getattr(u, "output_tokens", 0) or 0
        stop = msg.stop_reason
        if stop != "max_tokens" or n >= MAX_PARTIES:
            break
        messages.append({"role": "assistant", "content": msg.content})
        messages.append({"role": "user", "content": RELANCE})
        print(f"\n[{provider}] partie {n} tronquée → continuation…", file=sys.stderr, flush=True)
    duree = time.monotonic() - debut

    inp, cw, cr, out = tot["input"], tot["cache_creation"], tot["cache_read"], tot["output"]
    p_in, p_out = PRIX[provider]
    cout = (inp * p_in + cw * p_in * 1.25 + cr * p_in * 0.1 + out * p_out) / 1_000_000
    mn, sec = divmod(int(duree), 60)
    print(f"\n[{provider}] stop={stop} | {n} partie(s) | entrée {inp}, sortie {out} jetons")
    print(f"[{provider}] durée {mn} min {sec:02d} s — coût ≈ {cout:.2f} $")

    meta = {
        "horodatage": datetime.now().isoformat(timespec="seconds"),
        "mode": "brut",
        "prompt": PROMPT,
        "modele": {"provider": provider, "model": model, "speed": "standard",
                   "effort": effort, "max_tokens": max_tokens},
        "parties": n,
        "duree_s": round(duree, 1),
        "duree_hms": f"{mn} min {sec:02d} s",
        "usage": {"input": inp, "cache_creation": cw, "cache_read": cr, "output": out},
        "cout_usd": round(cout, 4),
        "stop_reason": stop,
    }
    return "".join(parts), meta


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Run modèle brut (sujet seul, prompt minimal).")
    p.add_argument("--provider", choices=["opus", "fable"], required=True)
    p.add_argument("--sujet", type=Path, required=True)
    p.add_argument("--slug", required=True, help="ex. x-ens_mp_maths-a_2022")
    p.add_argument("--effort", default="max", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--max-tokens", type=int, default=128000)
    args = p.parse_args(argv)

    if not args.sujet.exists():
        print(f"Sujet introuvable : {args.sujet}", file=sys.stderr)
        return 2

    print(f"[{args.provider}] BRUT — modèle nu, effort={args.effort} — {args.slug}…")
    texte, meta = generer(args.provider, args.sujet, args.effort, args.max_tokens)

    config.CORRIGES_DIR.mkdir(parents=True, exist_ok=True)
    nom = f"{args.provider}_brut"
    sortie = config.CORRIGES_DIR / f"corrige_{args.slug}_{nom}.md"
    sortie.write_text(texte, encoding="utf-8")
    meta["slug"] = args.slug
    meta["sorties"] = {"corrige": sortie.name, "corrige_caracteres": len(texte)}
    (config.CORRIGES_DIR / f"corrige_{args.slug}_{nom}.meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[{nom}] corrigé : {sortie} ({len(texte)} caractères)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
