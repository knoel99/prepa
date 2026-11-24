"""Fournisseurs compatibles OpenAI — OpenAI, Gemini, Mistral, DeepSeek, Z.AI (GLM),
NVIDIA Nemotron, Kimi (Moonshot).

Tous ces fournisseurs exposent une API « chat completions » compatible OpenAI :
une seule classe `OpenAICompatibleProvider`, paramétrée par le registre `VARIANTES`,
les couvre tous — comme `AnthropicProvider` couvre toutes les variantes Claude. On les
atteint via le SDK `openai` (extra `providers`) en changeant `base_url` + clé.

Trois paliers de raisonnement par distributeur (comme Claude haiku/sonnet/opus) :
`<provider>-small | -medium | -large`, le nom nu valant le palier `-large` (flagship).
Chaque palier est un modèle **capable de réflexion maximale** ; on l'active selon le
fournisseur (`reasoning_effort`, mode forcé, ou champ `thinking`/`enable_thinking`).

Différences avec Anthropic, gérées ici :
- pas d'API PDF native universelle → les PDF sont convertis en Markdown (Mistral OCR,
  mémoïsé via `conversion.to_markdown`) puis injectés en texte ; les .md/.txt tels quels ;
- pas de cache de prompt explicite (le `cache_after` des Document est ignoré) ;
- réflexion : `reasoning_effort` (OpenAI/Gemini/Mistral/DeepSeek), borné par `max_effort`
  ou fixé par `force_effort` ; sinon champ `thinking`/`chat_template_kwargs` via `extra_body`
  (GLM, Kimi, Nemotron). `xhigh`/`max` du projet sont ramenés au plafond du modèle ;
- sortie structurée : `response_format` json_schema si supporté, sinon json_object ;
- streaming + boucle de continuation sur troncature (`finish_reason == "length"`).
"""

from __future__ import annotations

import sys
import time
from dataclasses import dataclass

from .. import config
from .base import _MAX_PARTIES, _RELANCE, Document, GenerationResult
from .common import (
    COUT_SOUS_ESTIME,
    Q_AUDIT,
    Q_COPIE,
    construire_meta,
    identite_reponse,
    journal_fin,
    parametres_execution,
    parser_sortie_structuree,
    relancer_api,
)

# Échelle d'effort de réflexion (rang croissant) commune à l'API reasoning_effort.
_RANG = {"minimal": 0, "low": 1, "medium": 2, "high": 3, "xhigh": 4}


@dataclass(frozen=True)
class Variante:
    """Un palier d'un fournisseur compatible OpenAI.

    prix : (USD / million de jetons entrée, sortie) ; None ⇒ tarif inconnu. max_sortie :
    plafond de jetons de sortie (borne `max_tokens`). reasoning_effort : envoie le
    paramètre `reasoning_effort` ; max_effort : plafond auquel l'effort projet est ramené ;
    force_effort : effort imposé quel que soit le réglage CLI (paliers DeepSeek). extra_body :
    corps JSON additionnel (active la réflexion chez GLM/Kimi/Nemotron).
    """

    name: str
    api_key_env: str
    distributeur: str
    model: str
    base_url: str | None = None
    prix: tuple[float, float] | None = None
    max_sortie: int = 32_000
    reasoning_effort: bool = False
    json_schema: bool = False
    max_completion_tokens: bool = False
    max_effort: str = "high"
    force_effort: str | None = None
    extra_body: dict | None = None
    responses_api: bool = False  # passe par l'API Responses non streamée (modèles « pro »)


def _model(prov: str, tier: str, default: str) -> str:
    """Modèle du palier, surchargeable par BELLECOPIE_MODEL_<PROVIDER>_<TIER>."""
    suffixe = f"MODEL_{prov}_{tier}".upper().replace("-", "_")
    return config.env_projet(suffixe, default)


# Registre des paliers. Modèles = flagship raisonneur courant de chaque distributeur
# (instantanés juin 2026), palier inférieur pris dans la génération précédente si la
# génération courante n'a pas la taille (ex. OpenAI : pas de gpt-5.5 mini/nano → gpt-5.4 ;
# GLM : pas de glm-5 air → glm-4.7-flashx ; Kimi : pas de mini → k2.5). Tarifs indicatifs
# (USD/Mtok), à réviser à l'évolution des grilles. Modes de réflexion : voir Variante.
def _registre() -> dict[str, Variante]:
    v: dict[str, Variante] = {}

    def add(prov: str, env: str, base_url: str | None, common: dict, tiers: list[dict]) -> None:
        for t in tiers:
            tier = t["tier"]
            name = f"{prov}-{tier}"
            over = {k: val for k, val in t.items() if k not in ("tier", "model", "prix")}
            params = {
                "distributeur": prov,
                **common,
                **over,
            }  # le réglage du palier l'emporte sur le commun
            v[name] = Variante(
                name=name,
                api_key_env=env,
                model=_model(prov, tier, t["model"]),
                base_url=base_url,
                prix=t["prix"],
                **params,
            )

    # OpenAI — GPT-5.5 (large) ; small/medium repris de GPT-5.4 (pas de mini/nano en 5.5).
    # gpt-5.5 accepte reasoning_effort=xhigh (réflexion max) ; mini/nano plafonnent à high.
    add(
        "openai",
        "OPENAI_API_KEY",
        None,
        dict(
            max_sortie=128_000, reasoning_effort=True, json_schema=True, max_completion_tokens=True
        ),
        [
            dict(tier="small", model="gpt-5.4-nano", prix=(0.20, 1.25)),
            dict(tier="medium", model="gpt-5.4-mini", prix=(0.75, 4.50)),
            dict(tier="large", model="gpt-5.5", prix=(5.0, 30.0), max_effort="xhigh"),
            # gpt-5.5-pro : réflexion maximale fixe, mais API Responses **non streamée**
            # (pas de reasoning_effort, pas de max_completion_tokens) → chemin dédié.
            dict(
                tier="pro",
                model="gpt-5.5-pro",
                prix=(30.0, 180.0),
                responses_api=True,
                reasoning_effort=False,
                max_completion_tokens=False,
            ),
        ],
    )

    # Gemini 3.x — Flash-Lite / Flash / Pro. reasoning_effort mappé sur thinking_level
    # (plafond high) ; sortie 64K (serrée → continuation). JSON schema = sous-ensemble.
    add(
        "gemini",
        "GEMINI_API_KEY",
        "https://generativelanguage.googleapis.com/v1beta/openai/",
        dict(max_sortie=65_536, reasoning_effort=True, json_schema=True),
        [
            dict(tier="small", model="gemini-3.1-flash-lite", prix=(0.25, 1.50)),
            dict(tier="medium", model="gemini-3.5-flash", prix=(1.50, 9.00)),
            dict(tier="large", model="gemini-3.1-pro-preview", prix=(2.0, 12.0)),
        ],
    )

    # Mistral — Small 4 / Medium 3.5 à bascule de réflexion (reasoning_effort, on force high),
    # large = Magistral Medium, raisonneur dédié à CoT toujours active. Français natif.
    add(
        "mistral",
        "MISTRAL_API_KEY",
        "https://api.mistral.ai/v1",
        dict(max_sortie=64_000, json_schema=True),
        [
            dict(
                tier="small",
                model="mistral-small-latest",
                prix=(0.10, 0.30),
                reasoning_effort=True,
                force_effort="high",
            ),
            dict(
                tier="medium",
                model="mistral-medium-latest",
                prix=(1.50, 7.50),
                reasoning_effort=True,
                force_effort="high",
            ),
            dict(tier="large", model="magistral-medium-latest", prix=(2.0, 5.0)),
        ],
    )

    # DeepSeek V4 — n'a que 2 tailles (Flash, Pro) ; le 3e palier vient du mode de réflexion
    # de V4-Pro : medium = effort high, large = effort max. reasoning_effort ∈ {high, max}.
    # JSON objet seul. (L'alias deepseek-reasoner est déprécié au 2026-07-24.)
    add(
        "deepseek",
        "DEEPSEEK_API_KEY",
        "https://api.deepseek.com",
        dict(max_sortie=64_000, reasoning_effort=True),
        [
            dict(tier="small", model="deepseek-v4-flash", prix=(0.14, 0.28), force_effort="high"),
            dict(tier="medium", model="deepseek-v4-pro", prix=(0.435, 0.87), force_effort="high"),
            dict(tier="large", model="deepseek-v4-pro", prix=(0.435, 0.87), force_effort="max"),
        ],
    )

    # DeepSeek R1 (génération précédente) : retiré de l'API officielle — l'alias
    # deepseek-reasoner route désormais vers V4-flash. On l'atteint donc via OpenRouter
    # (poids R1 réels, streaming OK). Clé OPENROUTER_API_KEY.
    add(
        "deepseek",
        "OPENROUTER_API_KEY",
        "https://openrouter.ai/api/v1",
        dict(max_sortie=64_000, distributeur="openrouter"),
        [dict(tier="r1", model="deepseek/deepseek-r1-0528", prix=(0.50, 2.15))],
    )

    # Z.AI GLM — réflexion via champ thinking (activée) ; pas de reasoning_effort ni JSON
    # schema (json_object). Gamme GLM-5.x : turbo / 5.1 / 5.2 (flagship, sorti le 13/06/2026).
    # glm-5.2 est d'abord servi par l'endpoint Coding Plan ; sur l'API standard, repli possible
    # via BELLECOPIE_MODEL_ZAI_LARGE=glm-5.1 (ou glm-5). Tarif 5.2 non publié → estimé ≈ 5.1.
    add(
        "zai",
        "ZAI_API_KEY",
        "https://api.z.ai/api/paas/v4",
        dict(max_sortie=128_000, extra_body={"thinking": {"type": "enabled"}}),
        [
            dict(tier="small", model="glm-5-turbo", prix=(1.20, 4.00)),
            dict(tier="medium", model="glm-5.1", prix=(1.40, 4.40)),
            dict(tier="large", model="glm-5.2", prix=(1.40, 4.40)),
        ],
    )

    # NVIDIA Nemotron 3 — Nano / Super / Ultra. Réflexion via chat_template_kwargs
    # enable_thinking. Hébergé en crédits (pas de facturation au jeton) → prix n/d.
    add(
        "nvidia",
        "NVIDIA_API_KEY",
        "https://integrate.api.nvidia.com/v1",
        dict(max_sortie=32_000, extra_body={"chat_template_kwargs": {"enable_thinking": True}}),
        [
            dict(tier="small", model="nvidia/nemotron-3-nano-30b-a3b", prix=None),
            dict(tier="medium", model="nvidia/nemotron-3-super-120b-a12b", prix=None),
            dict(tier="large", model="nvidia/nemotron-3-ultra-550b-a55b", prix=None),
        ],
    )

    # Kimi (Moonshot) — K2.5 / K2.6 / K2.7-code. Réflexion via champ thinking (activée) ;
    # JSON schema supporté. Pas de mini/flash → le small repli sur K2.5 (génération K2.x).
    add(
        "kimi",
        "MOONSHOT_API_KEY",
        "https://api.moonshot.ai/v1",
        dict(
            max_sortie=64_000,
            json_schema=True,
            distributeur="moonshot",
            extra_body={"thinking": {"type": "enabled"}},
        ),
        [
            dict(tier="small", model="kimi-k2.5", prix=(0.60, 3.00)),
            dict(tier="medium", model="kimi-k2.6", prix=(0.95, 4.00)),
            dict(tier="large", model="kimi-k2.7-code", prix=(0.95, 4.00)),
        ],
    )

    return v


VARIANTES = _registre()

# Distributeurs et alias courants → palier `-large` (nom nu = flagship).
_PROVIDERS = ["openai", "gemini", "mistral", "deepseek", "zai", "nvidia", "kimi"]
ALIASES = {p: f"{p}-large" for p in _PROVIDERS}
ALIASES.update(
    {
        "gpt": "openai-large",
        "chatgpt": "openai-large",
        "pro": "openai-pro",
        "gpt-pro": "openai-pro",
        "google": "gemini-large",
        "mistralai": "mistral-large",
        "glm": "zai-large",
        "zhipu": "zai-large",
        "z.ai": "zai-large",
        "nemotron": "nvidia-large",
        "kimi": "kimi-large",
        "moonshot": "kimi-large",
        "r1": "deepseek-r1",
    }
)


def resoudre(name: str) -> str | None:
    """Nom canonique du palier pour `name` (palier exact ou alias), ou None si inconnu."""
    n = name.lower()
    if n in VARIANTES:
        return n
    return ALIASES.get(n)


def variantes_cli() -> list[str]:
    """Noms exposés en CLI : les 21 paliers + les 7 noms nus (= palier large)."""
    return list(VARIANTES) + _PROVIDERS


class OpenAICompatibleProvider:
    def __init__(self, variant: str) -> None:
        canon = resoudre(variant)
        if canon is None:
            raise ValueError(
                f"Variante compatible OpenAI inconnue : {variant!r} "
                f"(attendu : {', '.join(variantes_cli())})."
            )
        self.cfg = VARIANTES[canon]
        self.name = self.cfg.name
        self.model = self.cfg.model
        self.speed = "standard"
        api_key = config.require_env(self.cfg.api_key_env)
        try:  # import tardif : l'extra `providers` est optionnel.
            from openai import OpenAI
        except ImportError as exc:  # pragma: no cover - dépend de l'install
            raise RuntimeError(
                "Le SDK 'openai' est requis pour les fournisseurs compatibles OpenAI : "
                "pip install -e '.[providers]'."
            ) from exc
        kwargs = {"api_key": api_key}
        if self.cfg.base_url:
            kwargs["base_url"] = self.cfg.base_url
        self._client = OpenAI(**kwargs)

    def _effort(self, effort: str) -> str:
        """Effort de réflexion effectif : imposé (force_effort) ou projet borné à max_effort."""
        cfg = self.cfg
        if cfg.force_effort:
            return cfg.force_effort
        e = (effort or "high").lower()
        e = {"max": "xhigh"}.get(e, e)
        if e not in _RANG:
            e = "medium"
        if _RANG[e] > _RANG.get(cfg.max_effort, 3):
            e = cfg.max_effort
        return e

    @staticmethod
    def _doc_text(doc: Document) -> str:
        """Texte d'un document : .pdf → Markdown (OCR mémoïsé) ; .md/.txt → tel quel."""
        if doc.path.suffix.lower() == ".pdf":
            from ..conversion import to_markdown

            md = to_markdown(doc.path)
            return md.read_text(encoding="utf-8", errors="replace")
        return doc.path.read_text(encoding="utf-8", errors="replace")

    def _build_user(self, documents: list[Document], instructions: str) -> str:
        """Assemble les documents (balisés <document><source>…) puis la tâche, en texte."""
        parts = ["<documents>"]
        for i, doc in enumerate(documents, start=1):
            parts.append(f'<document index="{i}">\n<source>{doc.source}</source>')
            parts.append(self._doc_text(doc))
            parts.append("</document>")
        parts.append("</documents>\n\n" + instructions)
        return "\n".join(parts)

    def _creer(self, kwargs: dict):
        """Ouvre le flux ; retente sans stream_options si le fournisseur le rejette."""
        try:
            return self._client.chat.completions.create(**kwargs)
        except Exception as exc:  # noqa: BLE001 - dépend du fournisseur
            if "stream_options" in kwargs and "stream_options" in str(exc):
                kwargs.pop("stream_options")
                return self._client.chat.completions.create(**kwargs)
            raise

    def _suivre(
        self, stream, identites: list[tuple[str | None, str | None]] | None = None
    ) -> tuple[str, str | None, object | None]:
        """Renvoie le texte, le motif d’arrêt et l’usage ; relève l’identité à la fin du flux.

        Les modèles raisonneurs émettent parfois `reasoning_content` (compté comme
        réflexion, non conservé). Le texte de réponse alimente le comptage des questions.
        """
        buf: list[str] = []
        pensee = 0
        phase = None
        finish = None
        usage = None
        modele_recu = tier_recu = None
        for chunk in stream:
            modele, tier = identite_reponse(chunk)
            modele_recu = modele or modele_recu
            tier_recu = tier or tier_recu
            if getattr(chunk, "usage", None):
                usage = chunk.usage
            for ch in chunk.choices or []:
                delta = getattr(ch, "delta", None)
                if delta is not None:
                    rc = getattr(delta, "reasoning_content", None)
                    if rc:
                        if phase != "thinking":
                            phase = "thinking"
                            print(
                                f"\n[{self.name}] réflexion…", end="", file=sys.stderr, flush=True
                            )
                        pensee += len(rc)
                        print(
                            f"\r[{self.name}] réflexion… {pensee} c.   ",
                            end="",
                            file=sys.stderr,
                            flush=True,
                        )
                    contenu = getattr(delta, "content", None)
                    if isinstance(contenu, list):
                        # Mistral renvoie le delta en blocs typés là où les autres
                        # distributeurs envoient une chaîne : on ne garde que le texte.
                        contenu = "".join(
                            getattr(bloc, "text", "") or "" for bloc in contenu if bloc is not None
                        )
                    if contenu:
                        if phase != "text":
                            phase = "text"
                            print(
                                f"\n[{self.name}] rédaction…", end="", file=sys.stderr, flush=True
                            )
                        buf.append(contenu)
                        txt = "".join(buf)
                        total = len(set(Q_AUDIT.findall(txt)))
                        done = len(set(Q_COPIE.findall(txt)))
                        pct = f"{100 * done / total:.0f}%" if total else "—"
                        print(
                            f"\r[{self.name}] réponses {done}/{total or '?'} ({pct})        ",
                            end="",
                            file=sys.stderr,
                            flush=True,
                        )
                if getattr(ch, "finish_reason", None):
                    finish = ch.finish_reason
        print(file=sys.stderr)
        if identites is not None:
            identites.append((modele_recu, tier_recu))
        return "".join(buf), finish, usage

    def generate(
        self,
        system: str,
        instructions: str,
        documents: list[Document],
        max_tokens: int = 64000,
        effort: str = "high",
        output_schema: dict | None = None,
    ) -> GenerationResult:
        if self.cfg.responses_api:
            return self._generate_responses(
                system, instructions, documents, max_tokens, effort, output_schema
            )
        return self._generate_stream(
            system, instructions, documents, max_tokens, effort, output_schema
        )

    def _generate_stream(self, system, instructions, documents, max_tokens, effort, output_schema):
        """Chemin standard : chat completions en streaming + continuation sur troncature."""
        user = self._build_user(documents, instructions)
        max_tokens = min(max_tokens, self.cfg.max_sortie)
        messages: list[dict] = []
        if system:  # absent au niveau « brut » (modèle nu, sujet seul).
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": user})

        extra: dict = {}
        eff_used = None
        if self.cfg.reasoning_effort:
            eff_used = self._effort(effort)
            extra["reasoning_effort"] = eff_used
        if output_schema is not None:
            if self.cfg.json_schema:
                extra["response_format"] = {
                    "type": "json_schema",
                    "json_schema": {"name": "sortie", "schema": output_schema, "strict": True},
                }
            else:
                extra["response_format"] = {"type": "json_object"}
        tok_key = "max_completion_tokens" if self.cfg.max_completion_tokens else "max_tokens"

        identites = []
        parts: list[str] = []
        tot = {"input": 0, "output": 0}
        n_parties = 0
        finish = None

        debut = time.monotonic()
        while True:
            n_parties += 1
            kwargs = dict(
                model=self.model,
                messages=messages,
                stream=True,
                stream_options={"include_usage": True},
                **extra,
            )
            if self.cfg.extra_body:
                kwargs["extra_body"] = self.cfg.extra_body
            kwargs[tok_key] = max_tokens
            # Relance sur erreur transitoire : la partie entière est rejouée.
            texte, finish, usage = relancer_api(
                lambda kw=kwargs: self._suivre(self._creer(kw), identites),
                nom=self.name,
                avertissement=COUT_SOUS_ESTIME,
            )
            parts.append(texte)
            if usage is not None:
                tot["input"] += getattr(usage, "prompt_tokens", 0) or 0
                tot["output"] += getattr(usage, "completion_tokens", 0) or 0
            if finish != "length" or n_parties >= _MAX_PARTIES:
                break
            messages.append({"role": "assistant", "content": texte})
            messages.append({"role": "user", "content": _RELANCE})
            print(
                f"\n[{self.name}] partie {n_parties} tronquée → continuation…",
                file=sys.stderr,
                flush=True,
            )
        duree = time.monotonic() - debut

        return self._finaliser(
            "".join(parts),
            tot["input"],
            tot["output"],
            n_parties,
            finish,
            duree,
            eff_used,
            identites,
            effort,
            max_tokens,
            output_schema,
            tronque=(finish == "length"),
        )

    def _generate_responses(
        self, system, instructions, documents, max_tokens, effort, output_schema
    ):
        """Chemin API Responses (non streamé) pour les modèles « pro » qui ne streament pas.

        Continuation via `previous_response_id` quand la réponse est incomplète
        (incomplete_details.reason == "max_output_tokens"). Timeout large : ces modèles
        peuvent répondre en plusieurs minutes.
        """
        user = self._build_user(documents, instructions)
        max_tokens = min(max_tokens, self.cfg.max_sortie)
        common: dict = {"model": self.model, "max_output_tokens": max_tokens}
        eff_used = None
        if self.cfg.reasoning_effort:
            eff_used = self._effort(effort)
            common["reasoning"] = {"effort": eff_used}
        if output_schema is not None and self.cfg.json_schema:
            common["text"] = {
                "format": {
                    "type": "json_schema",
                    "name": "sortie",
                    "schema": output_schema,
                    "strict": True,
                }
            }
        client = self._client.with_options(timeout=1800.0)

        identites = []
        parts: list[str] = []
        tot = {"input": 0, "output": 0}
        n_parties = 0
        status = None
        prev_id = None
        print(
            f"[{self.name}] génération (API Responses, non streamé)…", file=sys.stderr, flush=True
        )
        debut = time.monotonic()
        while True:
            n_parties += 1
            kwargs = dict(common)
            if prev_id is None:
                kwargs["input"] = user
                if system:
                    kwargs["instructions"] = system
            else:
                kwargs["previous_response_id"] = prev_id
                kwargs["input"] = _RELANCE
            resp = relancer_api(
                lambda kw=kwargs: client.responses.create(**kw),
                nom=self.name,
                avertissement=COUT_SOUS_ESTIME,
            )
            identites.append(identite_reponse(resp))
            parts.append(getattr(resp, "output_text", "") or "")
            u = getattr(resp, "usage", None)
            if u is not None:
                tot["input"] += getattr(u, "input_tokens", 0) or 0
                tot["output"] += getattr(u, "output_tokens", 0) or 0
            status = getattr(resp, "status", None)
            incomplete = getattr(resp, "incomplete_details", None)
            tronque = (
                status == "incomplete"
                and getattr(incomplete, "reason", None) == "max_output_tokens"
            )
            print(
                f"\r[{self.name}] partie {n_parties} — {len(''.join(parts))} c. "
                f"(status={status})        ",
                end="",
                file=sys.stderr,
                flush=True,
            )
            if not tronque or n_parties >= _MAX_PARTIES:
                break
            prev_id = resp.id
            print(
                f"\n[{self.name}] partie {n_parties} tronquée → continuation…",
                file=sys.stderr,
                flush=True,
            )
        print(file=sys.stderr)
        duree = time.monotonic() - debut

        return self._finaliser(
            "".join(parts),
            tot["input"],
            tot["output"],
            n_parties,
            status,
            duree,
            eff_used,
            identites,
            effort,
            max_tokens,
            output_schema,
            tronque=(status == "incomplete"),
        )

    def _finaliser(
        self,
        texte,
        inp,
        out,
        n_parties,
        finish,
        duree,
        eff_used,
        identites,
        effort,
        max_tokens,
        output_schema,
        tronque,
    ):
        """Coût, journal, méta (comptage des questions inclus) et sortie structurée."""
        cout = None
        if self.cfg.prix is not None and (inp or out):
            p_in, p_out = self.cfg.prix
            cout = (inp * p_in + out * p_out) / 1_000_000

        journal_fin(
            self.name,
            stop=finish,
            parties=n_parties,
            entree_txt=str(inp),
            sortie=out,
            duree_s=duree,
            cout_usd=cout,
            tronque=tronque,
            max_parties=_MAX_PARTIES,
        )
        meta = construire_meta(
            provider=self.name,
            model=self.model,
            speed=self.speed,
            effort=eff_used or effort,
            parametres_effectifs=parametres_execution(
                self.cfg.distributeur, self.model, eff_used, identites
            ),
            max_tokens=max_tokens,
            parties=n_parties,
            duree_s=duree,
            usage={"input": inp, "output": out},
            cout_usd=cout,
            stop_reason=finish,
            texte=texte,
        )
        data = parser_sortie_structuree(texte, output_schema, self.name)
        return GenerationResult(texte, meta, data)
