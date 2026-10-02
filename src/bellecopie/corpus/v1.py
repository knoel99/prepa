"""Périmètre corpus V1 : Maths A, concours X et X-ENS, filière MP.

Maths A est l'épreuve commune X + ENS. Le catalogue la range sous le concours
« X-ENS » (slug `x-ens_mp_maths-a_<année>`). Le libellé « X » est accepté pour
une ligne historique. Maths B (épreuve X seule) et les autres matières sont
hors de ce périmètre.
"""

from __future__ import annotations

CONCOURS = ("X", "X-ENS")
CONCOURS_CANONIQUE = "X-ENS"
FILIERE = "MP"
MATIERE = "Maths A"
