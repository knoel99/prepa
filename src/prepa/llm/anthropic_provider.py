"""Fournisseur Anthropic — Claude Opus 4.8 et Claude Fable 5.

Suit les recommandations de la doc Anthropic :
- documents en tête du message, balisés <document><source>...</source>...</document>,
  la tâche venant après (gain de qualité sur les entrées multi-documents) ;
- prompt système stable mis en cache (cache_control ephemeral) ; second point de cache
  posé après le dernier programme officiel, stable d'un sujet à l'autre ;
- thinking adaptatif + effort (output_config) ;
- streaming obligatoire : à 64k jetons de sortie, un appel non streamé lève une
  ValueError côté SDK (garde anti-timeout). On lit le message final via get_final_message().

La réflexion adaptative émet des blocs de pensée (texte omis par défaut) : on ne
conserve que les blocs de type "text".
"""

from __future__ import annotations

import base64
import json
import re
import sys
import time

import anthropic

from .. import config
from .base import Document, GenerationResult, _MAX_PARTIES, _RELANCE

# Repérage des questions : en-têtes de la copie et lignes du tableau d'audit.
_Q_COPIE = re.compile(r"##\s*Question\s+([0-9]+[a-zA-Z]?)")
_Q_AUDIT = re.compile(r"(?m)^\|\s*([0-9]+[a-zA-Z]?)\s*\|")

# Tarif USD par million de jetons (entrée, sortie). Cache : écriture 1,25×, lecture 0,1×.
# « opus-fast » = Opus 4.8 en mode priorité (speed="fast"), facturé 2× le standard
# (doc officielle « Fast mode pricing ») ; les multiplicateurs de cache se cumulent par-dessus.
_PRIX = {
    "opus": (5.0, 25.0),
    "opus-fast": (10.0, 50.0),
    "fable": (10.0, 50.0),
    "sonnet": (3.0, 15.0),
    "haiku": (1.0, 5.0),
}

# Plafond de sortie par variante (jetons). Opus/Fable : 128K ; Sonnet/Haiku : 64K.
# On y borne max_tokens dans generate() ; la boucle de continuation recoud les copies
# plus longues qu'une seule réponse.
_MAX_SORTIE = {
    "opus": 128_000,
    "opus-fast": 128_000,
    "fable": 128_000,
    "sonnet": 64_000,
    "haiku": 64_000,
}

# Variantes acceptant le paramètre d'effort (output_config.effort) ; Haiku 4.5 ne le
# prend pas (un seul régime de réflexion).
_EFFORT_OK = {"opus", "opus-fast", "fable", "sonnet"}

# Réflexion : Opus/Fable/Sonnet acceptent le mode adaptatif ; Haiku 4.5 ne le supporte
# pas (« adaptive thinking is not supported on this model ») → réflexion à budget fixe.
_THINKING_ADAPTATIF = {"opus", "opus-fast", "fable", "sonnet"}
_HAIKU_BUDGET = 16_000

# Plafonds de l'API PDF d'Anthropic.
MAX_PDF_PAGES = 100
MAX_PDF_BYTES = 32 * 1024 * 1024


class AnthropicProvider:
    def __init__(self, variant: str = "opus") -> None:
        config.require_env("ANTHROPIC_API_KEY")
        variant = variant.lower()
        if variant == "fable":
            self.name, self.model, self.speed = "fable", config.FABLE_MODEL, "standard"
        elif variant == "opus-fast":
            # Même modèle qu'Opus, mais servi en mode priorité (sortie plus rapide).
            self.name, self.model, self.speed = "opus-fast", config.ANTHROPIC_MODEL, "fast"
        elif variant == "sonnet":
            self.name, self.model, self.speed = "sonnet", config.SONNET_MODEL, "standard"
        elif variant == "haiku":
            self.name, self.model, self.speed = "haiku", config.HAIKU_MODEL, "standard"
        else:
            self.name, self.model, self.speed = "opus", config.ANTHROPIC_MODEL, "standard"
        self._client = anthropic.Anthropic()

    @staticmethod
    def _pdf_block(data: bytes) -> dict:
        return {
            "type": "document",
            "source": {
                "type": "base64",
                "media_type": "application/pdf",
                "data": base64.standard_b64encode(data).decode(),
            },
        }

    def _build_content(self, documents: list[Document], instructions: str) -> list[dict]:
        content: list[dict] = [{"type": "text", "text": "<documents>\n"}]
        for i, doc in enumerate(documents, start=1):
            content.append(
                {"type": "text", "text": f'<document index="{i}">\n<source>{doc.source}</source>\n'}
            )
            # PDF -> bloc document base64 (compte dans le plafond de 100 pages) ;
            # tout autre format (.txt/.md) -> bloc texte (hors plafond, bien moins cher).
            # Les programmes officiels, longs et sans figure, passent donc en texte.
            if doc.path.suffix.lower() == ".pdf":
                content.append(self._pdf_block(doc.path.read_bytes()))
            else:
                content.append(
                    {"type": "text", "text": doc.path.read_text(encoding="utf-8", errors="replace")}
                )
            close: dict = {"type": "text", "text": "\n</document>\n"}
            if doc.cache_after:
                close["cache_control"] = {"type": "ephemeral"}
            content.append(close)
        content.append({"type": "text", "text": "</documents>\n\n" + instructions})
        return content

    def _suivre(self, stream) -> tuple[int, int]:
        """Suivi en direct sur stderr ; renvoie (questions répondues, total) en fin de flux.

        Le bloc <analyse_du_rapport>, émis en premier, énumère toutes les questions dans
        un tableau (→ total). La copie qui suit les introduit par « ## Question X »
        (→ répondues). On affiche absolu et pourcentage au fil du flux.
        """
        buf: list[str] = []
        pensee = 0
        phase = None
        done = total = 0
        for event in stream:
            if event.type == "content_block_start":
                t = event.content_block.type
                if t in ("thinking", "text") and t != phase:
                    phase = t
                    label = "réflexion" if t == "thinking" else "rédaction"
                    print(f"\n[{self.name}] {label}…", end="", file=sys.stderr, flush=True)
            elif event.type == "content_block_delta":
                d = event.delta
                if d.type == "thinking_delta":
                    pensee += len(d.thinking)
                    print(
                        f"\r[{self.name}] réflexion… {pensee} c.   ",
                        end="",
                        file=sys.stderr,
                        flush=True,
                    )
                elif d.type == "text_delta":
                    buf.append(d.text)
                    txt = "".join(buf)
                    total = len(set(_Q_AUDIT.findall(txt)))
                    done = len(set(_Q_COPIE.findall(txt)))
                    pct = f"{100 * done / total:.0f}%" if total else "—"
                    print(
                        f"\r[{self.name}] réponses {done}/{total or '?'} ({pct})        ",
                        end="",
                        file=sys.stderr,
                        flush=True,
                    )
        print(file=sys.stderr)
        return done, total

    def _ouvrir(self, kwargs: dict):
        """Ouvre le flux Messages ; passe par le namespace beta + header si fast mode."""
        if self.speed == "fast":
            # Fast mode : research preview, namespace beta + header dédié + speed="fast"
            # (sortie ~2,5× plus rapide, même modèle).
            return self._client.beta.messages.stream(
                speed="fast", betas=["fast-mode-2026-02-01"], **kwargs
            )
        return self._client.messages.stream(**kwargs)

    def stream_chat(
        self,
        messages: list[dict],
        system: str = "",
        effort: str = "medium",
        max_tokens: int = 4000,
    ):
        """Diffuse une réponse de chat (tuteur) jeton par jeton.

        `messages` est l'historique au format Anthropic (`[{"role", "content"}, …]`).
        Générateur : ne renvoie que les deltas de **texte** (les blocs de réflexion sont
        consommés mais omis). Pas de boucle de continuation — un tour de tuteur tient dans
        une seule réponse bornée par `max_tokens`.
        """
        max_tokens = min(max_tokens, _MAX_SORTIE.get(self.name, 64_000))
        kwargs: dict = dict(model=self.model, max_tokens=max_tokens, messages=messages)
        if self.name in _THINKING_ADAPTATIF:
            kwargs["thinking"] = {"type": "adaptive"}
        else:
            kwargs["thinking"] = {
                "type": "enabled",
                "budget_tokens": min(_HAIKU_BUDGET, max_tokens - 1),
            }
        if self.name in _EFFORT_OK:
            kwargs["output_config"] = {"effort": effort}
        if system:
            kwargs["system"] = [
                {"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}
            ]
        with self._ouvrir(kwargs) as stream:
            for event in stream:
                if event.type == "content_block_delta" and event.delta.type == "text_delta":
                    yield event.delta.text

    def generate(
        self,
        system: str,
        instructions: str,
        documents: list[Document],
        max_tokens: int = 64000,
        effort: str = "high",
        output_schema: dict | None = None,
    ) -> GenerationResult:
        content = self._build_content(documents, instructions)
        # Borne max_tokens au plafond de sortie du modèle (Sonnet/Haiku : 64K).
        max_tokens = min(max_tokens, _MAX_SORTIE.get(self.name, 64_000))
        # output_config porte l'effort (si le modèle le gère) et le format JSON Schema en
        # sortie structurée (juges du benchmark : évaluation /20, comparaison de copies).
        output_config: dict = {}
        if self.name in _EFFORT_OK:
            output_config["effort"] = effort
        if output_schema is not None:
            output_config["format"] = {"type": "json_schema", "schema": output_schema}
        # display="summarized" rend la phase de réflexion visible (suivi en direct).
        if self.name in _THINKING_ADAPTATIF:
            thinking = {"type": "adaptive", "display": "summarized"}
        else:
            # Haiku : pas d'adaptatif → réflexion à budget fixe (< max_tokens).
            thinking = {
                "type": "enabled",
                "display": "summarized",
                "budget_tokens": min(_HAIKU_BUDGET, max_tokens - 1),
            }
        base_kwargs = dict(
            model=self.model,
            max_tokens=max_tokens,
            thinking=thinking,
        )
        if output_config:
            base_kwargs["output_config"] = output_config
        # Prompt système optionnel : absent pour le niveau « brut » (modèle nu, sujet seul).
        if system:
            base_kwargs["system"] = [
                {"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}
            ]

        # Boucle de continuation : si une réponse est tronquée (stop=max_tokens), on
        # repasse ses blocs tels quels (obligatoire même modèle) + une relance, et on
        # recoud les parties — pour une copie plus longue qu'une seule réponse de 128k.
        messages: list[dict] = [{"role": "user", "content": content}]
        parts: list[str] = []
        tot = {"input": 0, "cache_creation": 0, "cache_read": 0, "output": 0}
        n_parties = 0
        stop_reason = None

        debut = time.monotonic()
        while True:
            n_parties += 1
            with self._ouvrir(dict(base_kwargs, messages=messages)) as stream:
                self._suivre(stream)
                message = stream.get_final_message()
            parts.append("".join(b.text for b in message.content if b.type == "text"))
            u = message.usage
            tot["input"] += getattr(u, "input_tokens", 0) or 0
            tot["cache_creation"] += getattr(u, "cache_creation_input_tokens", 0) or 0
            tot["cache_read"] += getattr(u, "cache_read_input_tokens", 0) or 0
            tot["output"] += getattr(u, "output_tokens", 0) or 0
            stop_reason = message.stop_reason
            if stop_reason != "max_tokens" or n_parties >= _MAX_PARTIES:
                break
            messages.append({"role": "assistant", "content": message.content})
            messages.append({"role": "user", "content": _RELANCE})
            print(
                f"\n[{self.name}] partie {n_parties} tronquée → continuation…",
                file=sys.stderr,
                flush=True,
            )
        duree = time.monotonic() - debut

        texte = "".join(parts)
        # Recompte les questions sur le texte recousu (les comptes de _suivre sont par partie).
        total = len(set(_Q_AUDIT.findall(texte)))
        done = len(set(_Q_COPIE.findall(texte)))

        inp, cw, cr, out = (tot["input"], tot["cache_creation"], tot["cache_read"], tot["output"])
        p_in, p_out = _PRIX[self.name]
        cout = (inp * p_in + cw * p_in * 1.25 + cr * p_in * 0.1 + out * p_out) / 1_000_000

        mn, sec = divmod(int(duree), 60)
        print(
            f"[{self.name}] stop={stop_reason} | {n_parties} partie(s) | "
            f"entrée {inp}+{cw}cw+{cr}cr, sortie {out} jetons"
        )
        print(f"[{self.name}] durée {mn} min {sec:02d} s — coût ≈ {cout:.2f} $")
        if stop_reason == "max_tokens":
            print(
                f"[{self.name}] Attention : toujours tronqué après {n_parties} parties "
                f"(garde-fou _MAX_PARTIES={_MAX_PARTIES})."
            )

        meta = {
            "modele": {
                "provider": self.name,
                "model": self.model,
                "speed": self.speed,
                "effort": effort,
                "max_tokens": max_tokens,
            },
            "parties": n_parties,
            "duree_s": round(duree, 1),
            "duree_hms": f"{mn} min {sec:02d} s",
            "usage": {"input": inp, "cache_creation": cw, "cache_read": cr, "output": out},
            "cout_usd": round(cout, 4),
            "stop_reason": stop_reason,
            "questions": {
                "repondues": done,
                "total": total,
                "pourcentage": round(100 * done / total) if total else None,
            },
        }

        data = None
        if output_schema is not None:
            try:
                data = json.loads(texte)
            except json.JSONDecodeError as exc:
                print(
                    f"[{self.name}] sortie structurée non-JSON ({exc}) : data=None.",
                    file=sys.stderr,
                )
        return GenerationResult(texte, meta, data)
