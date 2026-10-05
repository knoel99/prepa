"""Lecture locale d'un PDF de copie LaTeX → Markdown.

Le PDF est lu glyphe par glyphe (polices Computer Modern et T1). Aucun appel
réseau, aucun OCR. On ne fabrique pas de texte qui n'est pas dans le fichier :
un glyphe inconnu reste visible (`\\?nom`) plutôt que d'être deviné.
"""

from __future__ import annotations

import argparse
import re
import statistics
from dataclasses import dataclass, field
from pathlib import Path

# Encodage T1 (Cork) : le corps des copies est en polices Type3 à ce code.
_T1_BAS = {
    0: "",
    1: "\u00b4",
    2: "\u02c6",
    3: "\u02dc",
    4: "\u00a8",
    5: "\u02dd",
    6: "\u02da",
    7: "\u02c7",
    8: "\u02d8",
    9: "\u00af",
    10: "\u02d9",
    11: "\u00b8",
    12: "\u02db",
    13: "\u201a",
    14: "\u2039",
    15: "\u203a",
    16: "\u201c",
    17: "\u201d",
    18: "\u201e",
    19: "\u00ab",
    20: "\u00bb",
    21: "\u2013",
    22: "\u2014",
    23: "",
    24: "\u2030",
    25: "\u0131",
    26: "\u0237",
    27: "ff",
    28: "fi",
    29: "fl",
    30: "ffi",
    31: "ffl",
    127: "-",
    128: "Ă",
    129: "Ą",
    130: "Ć",
    131: "Č",
    132: "Ď",
    133: "Ě",
    134: "Ę",
    135: "Ğ",
    136: "Ĺ",
    137: "Ľ",
    138: "Ł",
    139: "Ń",
    140: "Ň",
    141: "Ŋ",
    142: "Ő",
    143: "Ŕ",
    144: "Ř",
    145: "Ś",
    146: "Š",
    147: "Ş",
    148: "Ť",
    149: "Ţ",
    150: "Ű",
    151: "Ů",
    152: "Ÿ",
    153: "Ź",
    154: "Ž",
    155: "Ż",
    156: "IJ",
    157: "İ",
    158: "đ",
    159: "§",
    160: "ă",
    161: "ą",
    162: "ć",
    163: "č",
    164: "ď",
    165: "ě",
    166: "ę",
    167: "ğ",
    168: "ĺ",
    169: "ľ",
    170: "ł",
    171: "ń",
    172: "ň",
    173: "ŋ",
    174: "ő",
    175: "ŕ",
    176: "ř",
    177: "ś",
    178: "š",
    179: "ş",
    180: "ť",
    181: "ţ",
    182: "ű",
    183: "ů",
    184: "ÿ",
    185: "ź",
    186: "ž",
    187: "ż",
    188: "ij",
    189: "¡",
    190: "¿",
    191: "£",
    215: "Œ",
    223: "SS",
    247: "œ",
    255: "ß",
}

_CHIFFRES = {
    "zero": "0",
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
}

# Noms de glyphes des polices TeX (cmsy, cmex, msam, cmmi, cmr) → LaTeX.
_GLYPHES: dict[str, str] = {
    "alpha": r"\alpha",
    "beta": r"\beta",
    "gamma": r"\gamma",
    "delta": r"\delta",
    "epsilon": r"\epsilon",
    "epsilon1": r"\varepsilon",
    "zeta": r"\zeta",
    "eta": r"\eta",
    "theta": r"\theta",
    "theta1": r"\vartheta",
    "iota": r"\iota",
    "kappa": r"\kappa",
    "lambda": r"\lambda",
    "mu": r"\mu",
    "nu": r"\nu",
    "xi": r"\xi",
    "pi": r"\pi",
    "rho": r"\rho",
    "rho1": r"\varrho",
    "sigma": r"\sigma",
    "tau": r"\tau",
    "upsilon": r"\upsilon",
    "phi": r"\phi",
    "phi1": r"\varphi",
    "chi": r"\chi",
    "psi": r"\psi",
    "omega": r"\omega",
    "Gamma": r"\Gamma",
    "Delta": r"\Delta",
    "Theta": r"\Theta",
    "Lambda": r"\Lambda",
    "Xi": r"\Xi",
    "Pi": r"\Pi",
    "Sigma": r"\Sigma",
    "Upsilon": r"\Upsilon",
    "Phi": r"\Phi",
    "Psi": r"\Psi",
    "Omega": r"\Omega",
    "partialdiff": r"\partial",
    "lscript": r"\ell",
    "dotlessi": r"\imath",
    "dotlessj": r"\jmath",
    "arrowhookleft": r"\hookleftarrow",
    "triangleright": r"\triangleright",
    "minus": "-",
    "periodcentered": r"\cdot",
    "multiply": r"\times",
    "asteriskmath": r"\ast",
    "divide": r"\div",
    "diamondmath": r"\diamond",
    "diamond": r"\diamond",
    "plusminus": r"\pm",
    "minusplus": r"\mp",
    "circleplus": r"\oplus",
    "circleminus": r"\ominus",
    "circlemultiply": r"\otimes",
    "circledot": r"\odot",
    "openbullet": r"\circ",
    "bullet": r"\bullet",
    "equivalence": r"\equiv",
    "reflexsubset": r"\subseteq",
    "reflexsuperset": r"\supseteq",
    "lessequal": r"\leq",
    "greaterequal": r"\geq",
    "lessorequalslant": r"\leqslant",
    "greaterorequalslant": r"\geqslant",
    "lessorsimilar": r"\lesssim",
    "greaterorsimilar": r"\gtrsim",
    "precedesorcurly": r"\preccurlyeq",
    "similar": r"\sim",
    "approxequal": r"\approx",
    "similarequal": r"\simeq",
    "propersubset": r"\subset",
    "propersuperset": r"\supset",
    "lessmuch": r"\ll",
    "greatermuch": r"\gg",
    "muchless": r"\ll",
    "muchgreater": r"\gg",
    "precedes": r"\prec",
    "arrowleft": r"\leftarrow",
    "arrowright": r"\rightarrow",
    "arrowboth": r"\leftrightarrow",
    "arrowdblleft": r"\Leftarrow",
    "arrowdblright": r"\Rightarrow",
    "arrowdblboth": r"\Leftrightarrow",
    "arrowup": r"\uparrow",
    "arrowdown": r"\downarrow",
    "arrownortheast": r"\nearrow",
    "arrowsoutheast": r"\searrow",
    "mapsto": r"\mapstochar",
    "element": r"\in",
    "owner": r"\ni",
    "prime": r"\prime",
    "infinity": r"\infty",
    "universal": r"\forall",
    "existential": r"\exists",
    "negationslash": "/",
    "logicaland": r"\wedge",
    "logicalor": r"\vee",
    "logicalnot": r"\neg",
    "intersection": r"\cap",
    "union": r"\cup",
    "unionsq": r"\sqcup",
    "emptyset": r"\emptyset",
    "nabla": r"\nabla",
    "perp": r"\perp",
    "perpendicular": r"\perp",
    "proportional": r"\propto",
    "angle": r"\angle",
    "bar": r"\vert",
    "vextendsingle": r"\vert",
    "vextenddouble": r"\Vert",
    "star": r"\star",
    "slashbig": "/",
    "arrowvertex": r"\uparrow",
    "arrowbt": r"\downarrow",
    "bardbl": r"\Vert",
    "backslash": r"\backslash",
    "braceleft": r"\{",
    "braceright": r"\}",
    "angbracketleft": r"\langle",
    "angbracketright": r"\rangle",
    "floorleft": r"\lfloor",
    "floorright": r"\rfloor",
    "ceilingleft": r"\lceil",
    "ceilingright": r"\rceil",
    "turnstileleft": r"\dashv",
    "turnstileright": r"\vdash",
    "latticetop": r"\top",
    "dagger": r"\dagger",
    "daggerdbl": r"\ddagger",
    "radical": r"\surd",
    "sharp": r"\#",
    "comma": ",",
    "period": ".",
    "colon": ":",
    "semicolon": ";",
    "equal": "=",
    "plus": "+",
    "slash": "/",
    "less": "<",
    "greater": ">",
    "parenleft": "(",
    "parenright": ")",
    "bracketleft": "[",
    "bracketright": "]",
    "exclam": "!",
    "question": "?",
    "percent": r"\%",
    "ampersand": r"\&",
    "numbersign": r"\#",
    "dollar": r"\$",
    "asterisk": "*",
    "at": "@",
    "hyphen": "-",
    "ff": "ff",
    "fi": "fi",
    "fl": "fl",
    "ffi": "ffi",
    "ffl": "ffl",
    "quotedblleft": "\u201c",
    "quotedblright": "\u201d",
    "quoteleft": "\u2018",
    "quoteright": "\u2019",
    "endash": "\u2013",
    "emdash": "\u2014",
    "integraltext": r"\int",
    "integraldisplay": r"\int",
    "contintegraltext": r"\oint",
    "contintegraldisplay": r"\oint",
    "summationtext": r"\sum",
    "summationdisplay": r"\sum",
    "producttext": r"\prod",
    "productdisplay": r"\prod",
    "uniontext": r"\bigcup",
    "uniondisplay": r"\bigcup",
    "unionsqdisplay": r"\bigsqcup",
    "intersectiontext": r"\bigcap",
    "intersectiondisplay": r"\bigcap",
    "logicalandtext": r"\bigwedge",
    "logicalanddisplay": r"\bigwedge",
    "logicalortext": r"\bigvee",
    "logicalordisplay": r"\bigvee",
    "precedesequal": r"\preceq",
    "anticlockwise": r"\circlearrowleft",
    "notbar": r"\nmid",
    "circleplustext": r"\bigoplus",
    "circleplusdisplay": r"\bigoplus",
    "square": r"\square",
    "squaresolid": r"\blacksquare",
    "squaremultiply": r"\boxtimes",
    "check": r"\checkmark",
    "harpoonleftright": r"\leftrightharpoons",
    "squiggleright": r"\rightsquigarrow",
    "arrowparrrightleft": r"\rightleftarrows",
    "subsetnoteql": r"\subsetneq",
    "planckover2pi1": r"\hslash",
}

# Le vide de msbm est \varnothing, pas \emptyset.
_GLYPHES_FAMILLE = {
    ("MSBM", "emptyset"): r"\varnothing",
}

_GROS = {
    "integraltext",
    "integraldisplay",
    "contintegraltext",
    "contintegraldisplay",
    "summationtext",
    "summationdisplay",
    "producttext",
    "productdisplay",
    "uniontext",
    "uniondisplay",
    "unionsqdisplay",
    "intersectiontext",
    "intersectiondisplay",
    "logicalandtext",
    "logicalanddisplay",
    "logicalortext",
    "logicalordisplay",
    "circleplustext",
    "circleplusdisplay",
}

_ACCENTS = {
    "hatwide": r"\widehat",
    "hatwidest": r"\widehat",
    "hatwider": r"\widehat",
    "hat": r"\hat",
    "tildewide": r"\widetilde",
    "tildewider": r"\widetilde",
    "tildewidest": r"\widetilde",
    "tilde": r"\tilde",
    "vector": r"\vec",
    "dotaccent": r"\dot",
    "dieresis": r"\ddot",
    "grave": r"\grave",
    "acute": r"\acute",
    "breve": r"\breve",
    "macron": r"\bar",
    "hungarumlaut": r"\H",
    "circumflex": r"\hat",
    "ring": r"\mathring",
}

_TAILLE_DELIM = {
    "big": "big",
    "Big": "Big",
    "bigg": "bigg",
    "Bigg": "Bigg",
}

_PIECES_DELIM = (
    "parenleft",
    "parenright",
    "bracketleft",
    "bracketright",
    "braceleft",
    "braceright",
    "bracehtip",
    "braceex",
    "bracemid",
    "angbracketleft",
    "angbracketright",
    "floorleft",
    "floorright",
    "ceilingleft",
    "ceilingright",
)

_ENC_RE = re.compile(r"dup\s+(\d+)\s+/([A-Za-z0-9.]+)\s+put")
_TITRE_Q = re.compile(r"^Q\d+\b")
_FIN_TRAIT = re.compile(r"-$")
_DEBUT_MINUS = re.compile(r"^[a-zàâäéèêëîïôöùûüçœ]")
_FIN_COMMANDE = re.compile(r"\\[A-Za-z]+$")
_PONCTUATION = set(".,;:!?)]}-–—/'")


def t1_unicode(code: int) -> str:
    """Caractère Unicode d'un octet T1 (ligatures dépliées)."""
    if code in _T1_BAS:
        return _T1_BAS[code]
    if 32 <= code <= 126:
        return chr(code)
    if 192 <= code <= 255 and code not in _T1_BAS:
        return bytes([code]).decode("latin-1")
    return ""


def latex_glyphe(famille: str, nom: str) -> str:
    """Fragment LaTeX d'un glyphe nommé. Inconnu → ``\\?nom`` (rien n'est inventé)."""
    special = _GLYPHES_FAMILLE.get((famille, nom))
    if special:
        return special
    if nom in _CHIFFRES:
        return _CHIFFRES[nom]
    if nom in _GLYPHES and not (len(nom) == 1 and nom.isalpha()):
        return _GLYPHES[nom]
    if len(nom) == 1 and nom.isalpha():
        if famille == "CMSY":
            return rf"\mathcal{{{nom}}}"
        if famille == "MSBM":
            return rf"\mathbb{{{nom}}}"
        if famille == "rsfs":
            return rf"\mathscr{{{nom}}}"
        if famille == "EUFM":
            return rf"\mathfrak{{{nom}}}"
        if famille == "CMBX" or famille == "CMMIB":
            return rf"\mathbf{{{nom}}}"
        if famille == "CMTT":
            return rf"\mathtt{{{nom}}}"
        return nom
    if nom in _GLYPHES:
        return _GLYPHES[nom]
    if nom.startswith("radical"):
        return r"\surd"
    if nom in _ACCENTS:
        return _ACCENTS[nom]
    return rf"\?{nom}"


@dataclass
class Atome:
    x0: float
    y0: float
    x1: float
    y1: float
    base: float
    size: float
    texte: str
    genre: str  # texte | maths | code | gras
    nom: str = ""
    sup: list[Atome] = field(default_factory=list)
    sub: list[Atome] = field(default_factory=list)

    @property
    def cx(self) -> float:
        return (self.x0 + self.x1) / 2


def controler_structure(markdown: str) -> dict[str, int | bool]:
    """Compte titres et formules. Aucun appel externe."""
    titres = len(re.findall(r"^#{1,3} \S", markdown, re.M))
    formules = len(re.findall(r"(?<!\\)\$[^$\n]+\$", markdown))
    formules += len(re.findall(r"\$\$[\s\S]+?\$\$", markdown))
    return {
        "titres": titres,
        "formules": formules,
        "ok": titres >= 1 and (formules >= 1 or titres >= 1 and len(markdown) > 80),
    }


def _decoder_chaine(brut: str) -> bytes:
    sortie = bytearray()
    i = 0
    while i < len(brut):
        car = brut[i]
        if car != "\\" or i + 1 >= len(brut):
            sortie.append(ord(car))
            i += 1
            continue
        n = brut[i + 1]
        if n in "nrtbf":
            sortie.append({"n": 10, "r": 13, "t": 9, "b": 8, "f": 12}[n])
            i += 2
            continue
        if n in "\\()":
            sortie.append(ord(n))
            i += 2
            continue
        if n in "01234567":
            octal = ""
            j = i + 1
            while j < len(brut) and len(octal) < 3 and brut[j] in "01234567":
                octal += brut[j]
                j += 1
            sortie.append(int(octal, 8) & 255)
            i = j
            continue
        if n in "\r\n":
            i += 2
            if n == "\r" and i < len(brut) and brut[i] == "\n":
                i += 1
            continue
        sortie.append(ord(n))
        i += 2
    return bytes(sortie)


def _jetons(raw: str) -> list[tuple[str, object]]:
    toks: list[tuple[str, object]] = []
    i = 0
    n = len(raw)
    while i < n:
        c = raw[i]
        if c.isspace():
            i += 1
            continue
        if c == "%":
            while i < n and raw[i] not in "\r\n":
                i += 1
            continue
        if c == "(":
            i += 1
            buf: list[str] = []
            profondeur = 1
            while i < n and profondeur:
                if raw[i] == "\\":
                    buf.append(raw[i])
                    i += 1
                    if i < n:
                        buf.append(raw[i])
                        i += 1
                    continue
                if raw[i] == "(":
                    profondeur += 1
                elif raw[i] == ")":
                    profondeur -= 1
                    if profondeur == 0:
                        i += 1
                        break
                    buf.append(raw[i])
                    i += 1
                    continue
                buf.append(raw[i])
                i += 1
            toks.append(("str", _decoder_chaine("".join(buf))))
            continue
        if c in "[]":
            toks.append(("op", c))
            i += 1
            continue
        if c == "/":
            j = i + 1
            while j < n and raw[j] not in " \t\n\r[]()/<>{}%":
                j += 1
            toks.append(("name", raw[i + 1 : j]))
            i = j
            continue
        if c == "<":
            j = raw.find(">", i)
            if j < 0:
                break
            hexa = re.sub(r"\s+", "", raw[i + 1 : j])
            try:
                bloc = bytes.fromhex(hexa) if hexa else b""
            except ValueError:
                bloc = b""
            toks.append(("hex", bloc))
            i = j + 1
            continue
        m = re.match(r"[+-]?(?:\d+\.\d*|\.\d+|\d+)", raw[i:])
        if m and (m.group(0)[0].isdigit() or (m.group(0)[0] in "+-" and len(m.group(0)) > 1)):
            toks.append(("num", m.group(0)))
            i += len(m.group(0))
            continue
        m = re.match(r"[A-Za-z*'\"]+", raw[i:])
        if m:
            toks.append(("op", m.group(0)))
            i += len(m.group(0))
            continue
        toks.append(("ch", c))
        i += 1
    return toks


def _codes_contenu(raw: str) -> list[tuple[str, int]]:
    """Codes de caractères dans l'ordre de peinture : (nom de ressource, octet)."""
    police = ""
    tableau = 0
    tampon: bytes | None = None
    sortie: list[tuple[str, int]] = []
    for genre, val in _jetons(raw):
        if genre == "name" and tableau == 0:
            police = str(val)
        elif genre == "op" and val == "[":
            tableau += 1
        elif genre == "op" and val == "]":
            tableau -= 1
        elif genre in ("str", "hex"):
            bloc = val if isinstance(val, bytes) else b""
            if tableau:
                sortie.extend((police, octet) for octet in bloc)
            else:
                tampon = bloc
        elif genre == "op" and val in ("Tj", "'", '"') and tableau == 0 and tampon is not None:
            sortie.extend((police, octet) for octet in tampon)
            tampon = None
    return sortie


def _famille(base: str) -> str:
    nom = base.split("+")[-1]
    return re.sub(r"\d+$", "", nom)


def _encodage(doc, xref: int, cache: dict[int, dict[int, str]]) -> dict[int, str]:
    if xref not in cache:
        data = doc.extract_font(xref)[3] or b""
        texte = data.decode("latin1", "replace")
        cache[xref] = {int(c): n for c, n in _ENC_RE.findall(texte)}
    return cache[xref]


def _aligner(codes, trace, types) -> list[tuple[tuple[str, int] | None, tuple]]:
    if len(codes) == len(trace):
        return list(zip(codes, trace, strict=True))
    i = j = 0
    paires: list[tuple[tuple[str, int] | None, tuple]] = []
    while i < len(codes) and j < len(trace):
        res, code = codes[i]
        uni = trace[j][4]
        if types.get(res) == "Type3" and 32 <= code < 127:
            if uni == code:
                paires.append((codes[i], trace[j]))
                i += 1
                j += 1
            elif j + 1 < len(trace) and trace[j + 1][4] == code:
                paires.append((None, trace[j]))
                j += 1
            else:
                paires.append((codes[i], trace[j]))
                i += 1
                j += 1
        else:
            paires.append((codes[i], trace[j]))
            i += 1
            j += 1
    while j < len(trace):
        paires.append((None, trace[j]))
        j += 1
    return paires


def _style_type3(page) -> dict[str, str]:
    """texte, gras ou code, d'après la largeur des glyphes."""
    largeurs: dict[str, list[float]] = {}
    comptes: dict[str, int] = {}
    for span in page.get_texttrace():
        if not span["font"].startswith("F"):
            continue
        comptes[span["font"]] = comptes.get(span["font"], 0) + len(span["chars"])
        for ch in span["chars"]:
            u = ch[0]
            if not (97 <= u <= 122):
                continue
            bb = ch[3]
            largeur = (bb[2] - bb[0]) / span["size"] if span["size"] else 0
            if largeur > 0.05:
                largeurs.setdefault(span["font"], []).append(largeur)
    if not comptes:
        return {}
    corps = max(comptes, key=comptes.get)
    ref = statistics.median(largeurs[corps]) if largeurs.get(corps) else 0.5
    styles = {}
    for nom, vals in largeurs.items():
        med = statistics.median(vals)
        etendue = max(vals) - min(vals) if len(vals) > 4 else 1
        if etendue < 0.08 and len(vals) > 8:
            styles[nom] = "code"
        elif med > ref * 1.12:
            styles[nom] = "gras"
        else:
            styles[nom] = "texte"
    for nom in comptes:
        styles.setdefault(nom, "texte")
    return styles


def _atomes_page(page, doc, cache) -> tuple[list[Atome], list[tuple[float, float, float]]]:
    polices: dict[str, tuple[str, str, int]] = {}
    types: dict[str, str] = {}
    for xref, _ext, typ, base, name, _enc in page.get_fonts():
        polices[name] = (typ, _famille(base), xref)
        types[name] = typ
    styles = _style_type3(page)
    codes = _codes_contenu(page.read_contents().decode("latin1", "replace"))
    trace = []
    for span in page.get_texttrace():
        for ch in span["chars"]:
            u, _gid, origin, bb = ch
            trace.append((bb, origin, span["size"], span["font"], u))
    atomes: list[Atome] = []
    for code_item, tr in _aligner(codes, trace, types):
        bb, origin, size, font_trace, uni = tr
        if code_item is None:
            if uni < 32 or uni == 0xFFFD:
                continue
            texte = chr(uni)
            genre = "texte"
            nom = ""
            base_y = origin[1]
        else:
            res, code = code_item
            typ, fam, xref = polices.get(res, ("Type3", "T3", 0))
            if typ == "Type3":
                texte = t1_unicode(code)
                # Ces copies posent \textbullet (TS1) sur l'octet 136, pas le Ĺ du T1.
                if code == 136:
                    texte = "\u2022"
                if not texte and 32 <= code < 127:
                    texte = chr(code)
                genre = styles.get(font_trace, "texte")
                nom = ""
                base_y = origin[1]
            else:
                nom = _encodage(doc, xref, cache).get(code, "")
                if not nom:
                    if 32 <= uni < 127:
                        nom = chr(uni)
                    elif uni > 127 and uni != 0xFFFD:
                        texte = chr(uni)
                        genre = "maths"
                        nom = ""
                        base_y = bb[3] - 1.2 if fam == "CMEX" else origin[1]
                        if texte.strip():
                            atomes.append(
                                Atome(bb[0], bb[1], bb[2], bb[3], base_y, size, texte, genre, nom)
                            )
                        continue
                    else:
                        continue
                texte = latex_glyphe(fam, nom)
                genre = "maths"
                base_y = bb[3] - 1.2 if fam == "CMEX" else origin[1]
                # PyMuPDF ne cadre que le haut d'un \int display : on le ramène sur la ligne.
                if nom.startswith("integral") and nom.endswith("display"):
                    base_y += 0.53 * size
        if texte == "":
            continue
        atomes.append(Atome(bb[0], bb[1], bb[2], bb[3], base_y, size, texte, genre, nom))
    traits = []
    largeur = page.rect.width
    for dessin in page.get_drawings():
        rect = dessin["rect"]
        if rect.width >= 4 and rect.height <= 1.3 and rect.width < largeur * 0.8:
            traits.append((rect.x0, (rect.y0 + rect.y1) / 2, rect.x1))
    return atomes, traits


def _fusionner_superposes(atomes: list[Atome]) -> list[Atome]:
    """\\mapsto et \\notin sont deux glyphes posés au même endroit."""
    gardes: list[Atome] = []
    sautes: set[int] = set()
    for i, a in enumerate(atomes):
        if i in sautes:
            continue
        for j in range(i + 1, min(i + 4, len(atomes))):
            b = atomes[j]
            if j in sautes:
                continue
            if abs(a.x0 - b.x0) > 1.2 or abs(a.base - b.base) > 1.2:
                continue
            noms = {a.nom, b.nom}
            if noms == {"mapsto", "arrowright"}:
                a.texte = r"\mapsto"
                a.x1 = max(a.x1, b.x1)
                sautes.add(j)
            elif "negationslash" in noms and "element" in noms:
                a.texte = r"\notin"
                a.nom = "element"
                sautes.add(j)
        gardes.append(a)
    return gardes


def _cle_delim(nom: str) -> str:
    """Famille d'un morceau (les pointes d'accolade rejoignent l'accolade)."""
    if nom.startswith(("bracehtip", "braceex", "bracemid")):
        return "braceleft" if "left" in nom else "braceright"
    for prefixe in _PIECES_DELIM:
        if nom.startswith(prefixe):
            return prefixe
    return nom


def _groupe_delim(atomes: list[Atome]) -> list[Atome]:
    """Empile les morceaux d'un grand délimiteur en un seul."""
    restes = []
    utilises: set[int] = set()
    for i, a in enumerate(atomes):
        if i in utilises or not any(a.nom.startswith(p) for p in _PIECES_DELIM):
            continue
        cle = _cle_delim(a.nom)
        pile = [i]
        for j, b in enumerate(atomes):
            if j == i or j in utilises or _cle_delim(b.nom) != cle:
                continue
            proche_x = abs(a.cx - b.cx) < 3 and abs(a.x0 - b.x0) < 4
            proche_y = abs(b.y0 - a.y1) < 3 or abs(a.y0 - b.y1) < 3 or (b.y0 < a.y1 and b.y1 > a.y0)
            if proche_x and proche_y:
                pile.append(j)
        marques = ("big", "Big", "tp", "bt", "ex", "mid", "htip")
        if len(pile) == 1 and not any(s in a.nom for s in marques):
            continue
        membres = [atomes[k] for k in pile]
        for k in pile:
            utilises.add(k)
        nom = membres[0].nom
        cote = "l" if "left" in nom else "r"
        symbole = latex_glyphe("", _cle_delim(nom))
        if symbole.startswith("\\?"):
            symbole = "(" if cote == "l" else ")"
        taille = next((v for s, v in _TAILLE_DELIM.items() if nom.endswith(s) or f"{s}" in nom), "")
        if len(pile) > 1 or any(x in nom for x in ("tp", "bt", "ex", "mid")):
            cmd = r"\left" if cote == "l" else r"\right"
            texte = cmd + symbole if symbole in "()[]|" else cmd + symbole
        elif taille:
            # \bigl( \Biggr] : la taille précède le côté.
            cote_cmd = "l" if cote == "l" else "r"
            texte = "\\" + taille + cote_cmd + symbole
        else:
            texte = symbole
        x0 = min(m.x0 for m in membres)
        y0 = min(m.y0 for m in membres)
        x1 = max(m.x1 for m in membres)
        y1 = max(m.y1 for m in membres)
        restes.append(
            Atome(
                x0,
                y0,
                x1,
                y1,
                (y0 + y1) / 2,
                max(m.size for m in membres),
                texte,
                "maths",
                nom,
            )
        )
    gardes = [a for i, a in enumerate(atomes) if i not in utilises]
    return _groupe_barres_verticales(gardes + restes)


def _groupe_barres_verticales(atomes: list[Atome]) -> list[Atome]:
    """Une pile de `vextendsingle` est un seul trait vertical."""
    utilises: set[int] = set()
    produits: list[Atome] = []
    for i, a in enumerate(atomes):
        if i in utilises or a.nom not in ("vextendsingle", "vextenddouble"):
            continue
        pile = [i]
        change = True
        while change:
            change = False
            for j, b in enumerate(atomes):
                if j in utilises or j in pile or b.nom != a.nom:
                    continue
                if abs(b.cx - a.cx) > 2.5:
                    continue
                if any(
                    abs(b.y0 - atomes[k].y1) < 4
                    or abs(atomes[k].y0 - b.y1) < 4
                    or (b.y0 < atomes[k].y1 and b.y1 > atomes[k].y0)
                    for k in pile
                ):
                    pile.append(j)
                    change = True
        for k in pile:
            utilises.add(k)
        membres = [atomes[k] for k in pile]
        produits.append(
            Atome(
                min(m.x0 for m in membres),
                min(m.y0 for m in membres),
                max(m.x1 for m in membres),
                max(m.y1 for m in membres),
                (min(m.y0 for m in membres) + max(m.y1 for m in membres)) / 2,
                max(m.size for m in membres),
                r"\Vert" if a.nom == "vextenddouble" else r"\vert",
                "maths",
                "vert",
            )
        )
    return [a for i, a in enumerate(atomes) if i not in utilises] + produits


def _cote_barre(
    atomes: list[Atome],
    utilises: set[int],
    x0: float,
    x1: float,
    y: float,
    au_dessus: bool,
) -> list[int]:
    """Glyphes d'un seul côté de la barre, sur la rangée la plus proche.

    La rangée suivante (exposant de la ligne d'après, filet de figure) reste dehors.
    """
    cands: list[int] = []
    for i, a in enumerate(atomes):
        if i in utilises or a.cx < x0 - 1.5 or a.cx > x1 + 1.5:
            continue
        if au_dessus:
            if a.base < y - 0.4 and a.y1 <= y + 1.8 and y - a.y0 < 16:
                cands.append(i)
        elif a.base > y + 0.3 and a.y0 >= y - 1.5 and a.base - y < 16:
            cands.append(i)
    if not cands:
        return []
    if au_dessus:
        ref = max(atomes[i].base for i in cands)
        return [i for i in cands if ref - atomes[i].base <= 5.2]
    ref = min(atomes[i].base for i in cands)
    return [i for i in cands if atomes[i].base - ref <= 5.5]


def _majorite_texte(atomes: list[Atome], idxs: list[int]) -> bool:
    """Un filet de schéma (mots au-dessus et au-dessous) n'est pas une fraction."""
    lettres = sum(1 for i in idxs if atomes[i].genre == "texte" and not atomes[i].nom)
    maths = len(idxs) - lettres
    return lettres >= 3 and lettres > maths


def _barres_et_operateurs(
    atomes: list[Atome], traits: list[tuple[float, float, float]]
) -> list[Atome]:
    utilises: set[int] = set()
    produits: list[Atome] = []
    for x0, y, x1 in sorted(traits, key=lambda t: t[2] - t[0]):
        dessus = _cote_barre(atomes, utilises, x0, x1, y, True)
        dessous = _cote_barre(atomes, utilises, x0, x1, y, False)
        if not dessus and not dessous:
            continue
        radical = [
            i
            for i, a in enumerate(atomes)
            if i not in utilises
            and a.nom.startswith("radical")
            and a.x1 <= x0 + 2
            and abs(a.base - y) < 12
        ]
        if radical and dessous and not dessus:
            idx = radical[0]
            corps = _maths_de([atomes[i] for i in sorted(dessous, key=lambda k: atomes[k].x0)])
            a = atomes[idx]
            produits.append(
                Atome(
                    min(a.x0, x0),
                    min(a.y0, min(atomes[i].y0 for i in dessous)),
                    max(x1, max(atomes[i].x1 for i in dessous)),
                    max(atomes[i].y1 for i in dessous),
                    y,
                    a.size,
                    rf"\sqrt{{{corps}}}",
                    "maths",
                    "radical",
                )
            )
            utilises.update(dessous)
            utilises.add(idx)
            continue
        if not dessus or not dessous:
            continue
        if _majorite_texte(atomes, dessus + dessous):
            continue
        num = _maths_de([atomes[i] for i in sorted(dessus, key=lambda k: atomes[k].x0)])
        den = _maths_de([atomes[i] for i in sorted(dessous, key=lambda k: atomes[k].x0)])
        ys = [atomes[i] for i in dessus + dessous]
        corps = max(a.size for a in ys)
        # Le contenu textstyle est en corps de script ; la barre est sur l'axe, pas sur la ligne.
        taille = corps / 0.72 if corps < 9.2 else corps
        produits.append(
            Atome(
                min(x0, min(a.x0 for a in ys)),
                min(a.y0 for a in ys),
                max(x1, max(a.x1 for a in ys)),
                max(a.y1 for a in ys),
                y + 0.32 * corps,
                taille,
                rf"\frac{{{num}}}{{{den}}}",
                "maths",
                "frac",
            )
        )
        utilises.update(dessus)
        utilises.update(dessous)
    reste = [a for i, a in enumerate(atomes) if i not in utilises]
    # Limites au-dessus / au-dessous d'un grand opérateur.
    utilises2: set[int] = set()
    encore: list[Atome] = []
    for i, op in enumerate(reste):
        if op.nom not in _GROS or i in utilises2:
            continue
        dessus = _limite_operateur(reste, i, op, True, utilises2)
        dessous = _limite_operateur(reste, i, op, False, utilises2)
        if not dessus and not dessous:
            continue
        haut = _maths_de([reste[k] for k in dessus]) if dessus else ""
        bas = _maths_de([reste[k] for k in dessous]) if dessous else ""
        texte = op.texte
        if bas:
            texte += f"_{{{bas}}}"
        if haut:
            texte += f"^{{{haut}}}"
        membres = [op] + [reste[k] for k in dessus + dessous]
        encore.append(
            Atome(
                min(m.x0 for m in membres),
                min(m.y0 for m in membres),
                max(m.x1 for m in membres),
                max(m.y1 for m in membres),
                op.base,
                op.size,
                texte,
                "maths",
                op.nom,
            )
        )
        utilises2.add(i)
        utilises2.update(dessus)
        utilises2.update(dessous)
    reste = [a for i, a in enumerate(reste) if i not in utilises2] + encore + produits
    return _accents(reste)


def _limite_operateur(
    reste: list[Atome],
    i_op: int,
    op: Atome,
    au_dessus: bool,
    utilises: set[int],
) -> list[int]:
    """Indices des glyphes d'une limite, y compris ceux débordant à droite du signe."""
    display = op.nom.endswith("display")
    if au_dessus:
        bas, haut = op.base - (2.6 if display else 1.8) * op.size, op.base - 0.28 * op.size

        def dans_bande(a: Atome) -> bool:
            return bas < a.base < haut
    else:
        # En textstyle, x_A est à peine sous la ligne : 0,4 em le ratait.
        marge = 0.4 if display else 0.2
        bas, haut = op.base + marge * op.size, op.base + (2.5 if display else 1.8) * op.size

        def dans_bande(a: Atome) -> bool:
            return bas < a.base < haut

    portee = op.x1 + (12 if display else 8)

    def candidat(j: int, a: Atome) -> bool:
        return j != i_op and j not in utilises and a.size <= op.size * 0.92 and dans_bande(a)

    graines = [
        j for j, a in enumerate(reste) if candidat(j, a) and a.x1 >= op.x0 - 6 and a.x0 <= portee
    ]
    pris = set(graines)
    change = True
    while change:
        change = False
        for j, a in enumerate(reste):
            if j in pris or not candidat(j, a):
                continue
            for k in list(pris):
                b = reste[k]
                if abs(a.base - b.base) > 2.4:
                    continue
                if -1.5 <= a.x0 - b.x1 <= 3.2 or -1.5 <= b.x0 - a.x1 <= 3.2:
                    pris.add(j)
                    change = True
                    break
    if not pris:
        return []
    # Une seule rangée : la plus proche du signe. La ligne d'au-dessus reste dehors.
    ref = max(reste[j].base for j in pris) if au_dessus else min(reste[j].base for j in pris)
    return sorted(j for j in pris if abs(reste[j].base - ref) <= 5.2)


_ACCENTS_LARGES = ("hatwide", "tildewide")
# Préfixe du nom d'une lettre déjà coiffée : elle peut recevoir un second accent.
_ACCENTUE = "accentue:"
_ACCENTS_POINTS = frozenset({"dotaccent", "dieresis", "macron"})


def _sous_accent(a: Atome, atomes: list[Atome], utilises: set[int]) -> list[int]:
    """Lettre(s) que coiffe l'accent. Le vecteur partage souvent la boîte de la lettre."""
    trouves: list[int] = []
    for j, b in enumerate(atomes):
        if j in utilises or b.nom in _ACCENTS or b.nom.startswith("radical"):
            continue
        if a.nom.startswith(_ACCENTS_LARGES):
            # Accent extensible CMEX (\widehat, \widetilde) : sa ligne de base PDF est
            # *sous* la lettre coiffée (0,4 à 0,85 em). L'ancienne règle cherchait la
            # lettre plus bas et coiffait la ligne suivante (« l'ori $\widehat{gi}$ ne »).
            if not (a.x0 <= b.cx <= a.x1) or b.size < 0.8 * a.size:
                continue
            if not (-0.95 * a.size < b.base - a.base < -0.3 * a.size):
                continue
            trouves.append(j)
            continue
        if b.cx < a.x0 - 1.2 or b.cx > a.x1 + 1.2:
            continue
        if a.nom == "vector":
            # Sur une lettre haute (majuscule, k, f, \delta, chiffre), TeX remonte la
            # flèche de la hauteur au-dessus de l'x (~2,8 pt à 10,9 pt) : sa base PDF
            # est alors au-dessus de celle de la lettre. Sans ce cas, la flèche restait
            # après la lettre (« E\vec(M) »), et KaTeX la posait sur le « ( ».
            if not (-1.8 <= b.base - a.base <= 0.35 * a.size) or b.size < a.size * 0.65:
                continue
        elif a.nom in _ACCENTS_POINTS and abs(b.base - a.base) <= 0.15 * a.size:
            # \dot, \ddot, \bar en mode maths : TeX laisse souvent l'accent sur la
            # ligne de base de la lettre (lettre sans hampe). Sans ce cas, le point
            # restait seul après sa lettre (« r\dot \vec{u}_{r} », refusé par KaTeX).
            if b.size < 0.8 * a.size:
                continue
        elif not (0.3 < b.base - a.base < 0.75 * max(a.size, 8)):
            continue
        if b.y0 > a.y1 + 3:
            continue
        trouves.append(j)
    return trouves


def _accents(atomes: list[Atome]) -> list[Atome]:
    """Coiffe les lettres de leurs accents. Deux passes : un accent posé sur une
    lettre déjà accentuée (``\\vec{\\dot{v}}``) trouve sa cible à la seconde."""
    for _ in range(2):
        avant = len(atomes)
        atomes = _passe_accents(atomes)
        if len(atomes) == avant:
            break
    return atomes


def _passe_accents(atomes: list[Atome]) -> list[Atome]:
    utilises: set[int] = set()
    produits: list[Atome] = []
    for i, a in enumerate(atomes):
        if a.nom not in _ACCENTS:
            continue
        dessous = _sous_accent(a, atomes, utilises)
        if not dessous:
            continue
        corps = _maths_de([atomes[j] for j in dessous])
        membres = [a] + [atomes[j] for j in dessous]
        produits.append(
            Atome(
                min(m.x0 for m in membres),
                min(m.y0 for m in membres),
                max(m.x1 for m in membres),
                max(m.y1 for m in membres),
                max(atomes[j].base for j in dessous),
                max(atomes[j].size for j in dessous),
                _ACCENTS[a.nom] + "{" + corps + "}",
                "maths",
                _ACCENTUE + a.nom,
            )
        )
        utilises.add(i)
        utilises.update(dessous)
    return [a for i, a in enumerate(atomes) if i not in utilises] + produits


def _maths_de(atomes: list[Atome]) -> str:
    if not atomes:
        return ""
    lignes = _lignes(atomes)
    morceaux = []
    for ligne in lignes:
        morceaux.append(_ligne_maths(_attacher(ligne)))
    return " ".join(m for m in morceaux if m)


def _est_delim(a: Atome) -> bool:
    """Pièce *extensible* dont le bbox ne couvre souvent que le sommet.

    Ne pas y mettre ``\\vert``, ``\\left``/``\\right``/``\\big``, ni les glyphes
    ``parenleft``/``parenright`` ordinaires : ils élargissaient le seuil à 14 pt et
    fusionnaient deux lignes de corps (~13,5 pt) → texte entrelacé lettre à lettre.
    Seules les extensions CMEX (braceex, …) justifient ce seuil.
    """
    prefixes = (
        "braceex",
        "bracehtip",
        "bracemid",
        "parenex",
        "bracketex",
        "braceleftmid",
        "bracerightmid",
    )
    return any(a.nom.startswith(p) for p in prefixes)


def _lignes(atomes: list[Atome]) -> list[list[Atome]]:
    if not atomes:
        return []
    tries = sorted(atomes, key=lambda a: (a.base, a.x0))
    corps = statistics.median(a.size for a in tries) if tries else 10
    groupes: list[list[Atome]] = []
    courante: list[Atome] = []
    ref = tries[0].base
    for a in tries:
        seuil = max(4.8, 0.46 * corps)
        # Le bbox d'un grand délimiteur ne couvre souvent que son sommet.
        if _est_delim(a) or any(_est_delim(x) for x in courante):
            seuil = max(seuil, 14)
        if (
            not courante
            or abs(a.base - ref) <= seuil
            or (a.size < 0.86 * corps and abs(a.base - ref) <= max(7.0, 0.7 * corps))
        ):
            courante.append(a)
            grands = [x.base for x in courante if x.size >= 0.9 * corps]
            if grands:
                ref = sorted(grands)[len(grands) // 2]
        else:
            groupes.append(courante)
            courante = [a]
            ref = a.base
    if courante:
        groupes.append(courante)
    return [g for groupe in groupes for g in _separer_petit_texte(groupe, corps)]


def _separer_petit_texte(groupe: list[Atome], corps: float) -> list[list[Atome]]:
    """Recoupe en vraies lignes un groupe fait seulement de petit texte.

    La tolérance des indices (7 pt) rattachait entre elles les lignes d'une figure
    TikZ (~6 pt, interligne ~7 pt, ou deux encadrés côte à côte décalés de ~3 pt) :
    triées par x, leurs lettres s'entrelaçaient (« éAleRcNtroapffihonrsèpseur »
    pour « ARN affins purifiés » / « électrophorèse »). On regroupe par ligne de base
    exacte, mais seulement si au moins deux lignes portent chacune un vrai bout de
    texte : un groupe qui contient du texte de taille courante, ou des indices
    isolés (``1``, ``2``, ``\\prime``), n'est jamais touché.
    """
    if len(groupe) < 2 or any(a.size >= 0.86 * corps for a in groupe):
        return [groupe]
    lignes: list[list[Atome]] = []
    for a in sorted(groupe, key=lambda a: (a.base, a.x0)):
        if lignes and a.base - lignes[-1][-1].base <= 1.0:
            lignes[-1].append(a)
        else:
            lignes.append([a])

    def lettres(ligne: list[Atome]) -> int:
        return sum(1 for a in ligne if a.genre in ("texte", "gras") and a.texte.isalpha())

    if sum(1 for ligne in lignes if lettres(ligne) >= _LETTRES_LIGNE_FIGURE) < 2:
        return [groupe]
    # Une ligne de base sans texte (flèche, indice) rejoint la ligne de texte la plus proche.
    texte = [ligne for ligne in lignes if lettres(ligne) >= _LETTRES_LIGNE_FIGURE]
    for ligne in lignes:
        if lettres(ligne) < _LETTRES_LIGNE_FIGURE:
            proche = min(texte, key=lambda t: abs(t[0].base - ligne[0].base))
            proche.extend(ligne)
    return texte


_LETTRES_LIGNE_FIGURE = 6


def _attacher(ligne: list[Atome]) -> list[Atome]:
    if not ligne:
        return []
    dom = max(a.size for a in ligne)
    grands = [a for a in ligne if a.size >= 0.9 * dom]
    base = statistics.median(a.base for a in grands) if grands else ligne[0].base
    ordre = sorted(ligne, key=lambda a: a.x0)
    bases: list[Atome] = []
    for a in ordre:
        ecart = abs(a.base - base)
        script = a.nom not in _GROS and (
            (a.size <= 0.84 * dom and ecart >= 0.14 * dom)
            or (a.nom == "frac" and ecart >= 0.22 * dom)
        )
        if script and bases:
            cible = bases[-1]
            marge = 1.6 if a.nom == "frac" else 0.28 * max(cible.size, 8)
            proche = cible.x0 - 1 <= a.x0 <= cible.x1 + marge
            if proche:
                (cible.sup if a.base < base else cible.sub).append(a)
                cible.x1 = max(cible.x1, a.x1)
                cible.y0 = min(cible.y0, a.y0)
                cible.y1 = max(cible.y1, a.y1)
                continue
        a.sup = []
        a.sub = []
        bases.append(a)
    return bases


def _ligne_maths(bases: list[Atome]) -> str:
    morceaux = []
    for a in bases:
        morceaux.append(_avec_scripts(a))
    return _espacer(bases, morceaux)


def _avec_scripts(a: Atome) -> str:
    texte = a.texte
    if a.sub:
        texte += "_{" + _maths_de(a.sub) + "}"
    if a.sup:
        texte += "^{" + _maths_de(a.sup) + "}"
    return texte


def _tex_concat(gauche: str, droite: str, espace: bool) -> str:
    """Espace obligatoire après une commande en lettres (`\\pi e`, pas `\\pie`)."""
    if not gauche:
        return droite
    if not droite:
        return gauche
    if espace or (_FIN_COMMANDE.search(gauche) and droite[0].isalpha()):
        return gauche + " " + droite
    return gauche + droite


def _espacer(bases: list[Atome], morceaux: list[str]) -> str:
    if not morceaux:
        return ""
    sortie = morceaux[0]
    for prec, suiv, morceau in zip(bases, bases[1:], morceaux[1:], strict=False):
        trou = suiv.x0 - prec.x1
        seuil = 0.2 * max(prec.size, suiv.size)
        sortie = _tex_concat(sortie, morceau, trou > seuil)
    return sortie


def _echapper_texte(texte: str) -> str:
    return texte.replace("\\", "\\\\").replace("*", "\\*").replace("_", "\\_").replace("$", "\\$")


def _genre_atome(a: Atome) -> str:
    if a.genre == "maths" or a.sup or a.sub or a.nom in _GROS or a.nom == "frac":
        return "maths"
    if a.texte.startswith("\\") and a.genre != "texte":
        return "maths"
    return a.genre


def _piece_atome(a: Atome, genre: str) -> str:
    if genre == "maths":
        return _avec_scripts(a)
    if genre == "code":
        return a.texte
    return _echapper_texte(a.texte)


def _rendre_ligne(bases: list[Atome]) -> tuple[str, float]:
    """Une ligne : espaces aux vrais trous, formules et gras regroupés."""
    if not bases:
        return "", 0
    taille = max(a.size for a in bases)
    sortie = ""
    courant = ""
    genre = ""
    for i, a in enumerate(bases):
        g = _genre_atome(a)
        piece = _piece_atome(a, g)
        espace = ""
        if i:
            trou = a.x0 - bases[i - 1].x1
            if trou > 0.18 * max(a.size, bases[i - 1].size, 1):
                espace = " "
        if g != genre:
            if courant:
                sortie += _emballer(genre, courant)
            if (
                sortie
                and not espace
                and piece[:1] not in _PONCTUATION
                and genre in ("texte", "gras", "code", "maths")
                and g in ("texte", "gras", "code", "maths")
            ):
                espace = " "
            if espace and sortie and not sortie.endswith(" "):
                sortie += " "
            courant = piece
            genre = g
        elif g == "maths":
            courant = _tex_concat(courant, piece, bool(espace))
        else:
            courant += espace + piece
    if courant:
        sortie += _emballer(genre, courant)
    return sortie.strip(), taille


def _emballer(genre: str, corps: str) -> str:
    corps = re.sub(r" {2,}", " ", corps).strip()
    if not corps:
        return ""
    if genre == "maths":
        return f"${corps}$"
    if genre == "code":
        return f"`{corps}`"
    if genre == "gras":
        return f"**{corps}**"
    return corps


def _est_numero_page(texte: str, y0: float, hauteur: float) -> bool:
    return y0 > hauteur - 42 and bool(re.fullmatch(r"\d{1,3}", texte.strip("`$* ")))


def markdown_de_page(atomes: list[Atome], traits, hauteur: float) -> str:
    atomes = _fusionner_superposes(atomes)
    atomes = _groupe_delim(atomes)
    atomes = _barres_et_operateurs(atomes, traits)
    groupes = _lignes(atomes)
    lignes_md: list[tuple[str, float, float]] = []
    for groupe in groupes:
        bases = _attacher(sorted(groupe, key=lambda a: a.x0))
        texte, taille = _rendre_ligne(bases)
        if not texte.strip():
            continue
        y0 = min(a.y0 for a in groupe)
        if _est_numero_page(texte, y0, hauteur):
            continue
        lignes_md.append((texte, taille, y0))
    return _assembler_lignes(lignes_md)


def _assembler_lignes(lignes: list[tuple[str, float, float]]) -> str:
    if not lignes:
        return ""
    lignes = sorted(lignes, key=lambda t: t[2])
    blocs: list[str] = []
    i = 0
    while i < len(lignes):
        texte, taille, y = lignes[i]
        nu = _nu(texte)
        if taille >= 16:
            blocs.append(f"# {nu}")
        elif taille >= 13.2:
            blocs.append(f"## {nu}")
        elif _TITRE_Q.match(nu) and taille >= 11.4:
            blocs.append(f"### {nu}")
        elif texte.startswith("`") and texte.endswith("`") and len(nu) > 30:
            code = [nu]
            y_prec = y
            j = i + 1
            while j < len(lignes):
                t2, s2, y2 = lignes[j]
                if t2.startswith("`") and t2.endswith("`") and y2 - y_prec < 20:
                    code.append(_nu(t2))
                    y_prec = y2
                    j += 1
                else:
                    break
            blocs.append("```\n" + "\n".join(code) + "\n```")
            i = j
            continue
        else:
            if (
                blocs
                and not blocs[-1].startswith("#")
                and not blocs[-1].startswith("```")
                and y - lignes[i - 1][2] < 16
                and _FIN_TRAIT.search(_nu(blocs[-1]))
                and _DEBUT_MINUS.match(nu)
            ):
                blocs[-1] = _FIN_TRAIT.sub("", blocs[-1]) + nu
            elif blocs and y - lignes[i - 1][2] > 18 and not blocs[-1].startswith("```"):
                blocs.append("")
                blocs.append(texte)
            else:
                blocs.append(texte)
        i += 1
    return "\n".join(blocs).strip() + "\n"


def _nu(texte: str) -> str:
    if texte.startswith("`") and texte.endswith("`"):
        return texte[1:-1]
    return re.sub(r"[*`]", "", texte)


def lire_pdf(pdf: Path) -> str:
    """Markdown du PDF. Lève si le fichier n'est pas un PDF lisible."""
    import pymupdf

    doc = pymupdf.open(pdf)
    cache: dict[int, dict[int, str]] = {}
    pages = []
    for page in doc:
        atomes, traits = _atomes_page(page, doc, cache)
        pages.append(markdown_de_page(atomes, traits, page.rect.height).rstrip())
    doc.close()
    return "\n\n".join(p for p in pages if p.strip()) + "\n"


def convertir_fichier(pdf: Path, destination: Path | None = None) -> Path:
    """Écrit le `.md` jumeau. N'écrase pas un fichier déjà présent."""
    pdf = Path(pdf)
    sortie = destination or pdf.with_suffix(".md")
    if sortie.exists():
        raise FileExistsError(sortie)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(lire_pdf(pdf), encoding="utf-8")
    return sortie


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="bellecopie convertir-copies",
        description="Lit des PDF de copies LaTeX et écrit le Markdown jumeau, sans API.",
    )
    ap.add_argument("pdfs", nargs="*", type=Path, help="PDF à lire")
    ap.add_argument("--dir", type=Path, help="dossier de PDF copie_*.pdf")
    ap.add_argument(
        "--sortie",
        type=Path,
        help="dossier des .md (défaut : à côté de chaque PDF)",
    )
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="liste les PDF sans Markdown, par concours, sans écrire",
    )
    args = ap.parse_args(argv)
    chemins = list(args.pdfs)
    if args.dir:
        chemins.extend(sorted(args.dir.glob("*.pdf")))
    if not chemins:
        ap.error("Donner des PDF ou --dir.")
    if args.dry_run:
        from collections import Counter

        compte: Counter[str] = Counter()
        for pdf in chemins:
            md = (args.sortie / (pdf.stem + ".md")) if args.sortie else pdf.with_suffix(".md")
            if md.exists():
                continue
            compte[_concours(pdf.name)] += 1
            print(f"  [dry] {_concours(pdf.name)}  {pdf.name}")
        for nom, n in sorted(compte.items()):
            print(f"{nom} : {n} PDF sans Markdown")
        return 0
    erreurs = 0
    for pdf in chemins:
        sortie = (args.sortie / (pdf.stem + ".md")) if args.sortie else pdf.with_suffix(".md")
        if sortie.exists():
            print(f"[skip] {sortie.name} déjà présent")
            continue
        try:
            convertir_fichier(pdf, sortie)
            rapport = controler_structure(sortie.read_text(encoding="utf-8"))
            print(
                f"[écrit] {pdf.name} → {sortie.name} "
                f"({rapport['titres']} titres, {rapport['formules']} formules)"
            )
        except Exception as exc:
            erreurs += 1
            print(f"[erreur] {pdf.name} : {exc}")
    return 1 if erreurs else 0


def _concours(nom: str) -> str:
    morceaux = [m for m in Path(nom).stem.split("_") if m]
    if morceaux and morceaux[0] in ("copie", "corrige"):
        morceaux = morceaux[1:]
    for i, m in enumerate(morceaux):
        if re.fullmatch(r"\d{4}", m) and i >= 3:
            return "_".join(morceaux[: i - 2]) or "?"
    return morceaux[0] if morceaux else "?"


if __name__ == "__main__":
    raise SystemExit(main())
