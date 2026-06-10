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
import re
import sys
import time

import anthropic

from .. import config
from .base import Document

# Repérage des questions : en-têtes du corrigé et lignes du tableau d'audit.
_Q_CORRIGE = re.compile(r"##\s*Question\s+([0-9]+[a-zA-Z]?)")
_Q_AUDIT = re.compile(r"(?m)^\|\s*([0-9]+[a-zA-Z]?)\s*\|")

# Tarif USD par million de jetons (entrée, sortie). Cache : écriture 1,25×, lecture 0,1×.
# « opus-fast » = Opus 4.8 en mode priorité (speed="fast"), facturé 2× le standard
# (doc officielle « Fast mode pricing ») ; les multiplicateurs de cache se cumulent par-dessus.
_PRIX = {"opus": (5.0, 25.0), "opus-fast": (10.0, 50.0), "fable": (10.0, 50.0)}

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
                content.append(self._pdf_block(doc.read_bytes()))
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

    def _suivre(self, stream) -> None:
        """Suivi en direct sur stderr : phase de réflexion, puis questions répondues/total.

        Le bloc <analyse_du_rapport>, émis en premier, énumère toutes les questions dans
        un tableau (→ total). Le corrigé qui suit les introduit par « ## Question X »
        (→ répondues). On affiche absolu et pourcentage au fil du flux.
        """
        buf: list[str] = []
        pensee = 0
        phase = None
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
                    print(f"\r[{self.name}] réflexion… {pensee} c.   ",
                          end="", file=sys.stderr, flush=True)
                elif d.type == "text_delta":
                    buf.append(d.text)
                    txt = "".join(buf)
                    total = len(set(_Q_AUDIT.findall(txt)))
                    done = len(set(_Q_CORRIGE.findall(txt)))
                    pct = f"{100 * done / total:.0f}%" if total else "—"
                    print(f"\r[{self.name}] réponses {done}/{total or '?'} ({pct})        ",
                          end="", file=sys.stderr, flush=True)
        print(file=sys.stderr)

    def generate(
        self,
        system: str,
        instructions: str,
        documents: list[Document],
        max_tokens: int = 64000,
        effort: str = "high",
    ) -> str:
        content = self._build_content(documents, instructions)
        system_blocks = [
            {"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}
        ]

        # speed="fast" sert la sortie en mode priorité ; on ne le passe que pour la variante
        # opus-fast afin de garder les requêtes opus/fable inchangées (et leur cache intact).
        extra = {"speed": "fast"} if self.speed == "fast" else {}

        debut = time.monotonic()
        with self._client.messages.stream(
            model=self.model,
            max_tokens=max_tokens,
            system=system_blocks,
            # display="summarized" rend la phase de réflexion visible (suivi en direct).
            thinking={"type": "adaptive", "display": "summarized"},
            output_config={"effort": effort},
            messages=[{"role": "user", "content": content}],
            **extra,
        ) as stream:
            self._suivre(stream)
            message = stream.get_final_message()
        duree = time.monotonic() - debut

        u = message.usage
        inp = getattr(u, "input_tokens", 0) or 0
        cw = getattr(u, "cache_creation_input_tokens", 0) or 0
        cr = getattr(u, "cache_read_input_tokens", 0) or 0
        out = getattr(u, "output_tokens", 0) or 0
        p_in, p_out = _PRIX[self.name]
        cout = (inp * p_in + cw * p_in * 1.25 + cr * p_in * 0.1 + out * p_out) / 1_000_000

        mn, sec = divmod(int(duree), 60)
        print(
            f"[{self.name}] stop={message.stop_reason} | entrée {inp}+{cw}cw+{cr}cr, "
            f"sortie {out} jetons"
        )
        print(f"[{self.name}] durée {mn} min {sec:02d} s — coût ≈ {cout:.2f} $")
        if message.stop_reason == "max_tokens":
            print(f"[{self.name}] Attention : sortie tronquée (max_tokens={max_tokens}).")
        return "".join(b.text for b in message.content if b.type == "text")
