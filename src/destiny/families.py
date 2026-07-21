from dataclasses import dataclass


# ==========================================================
# ORACLE GRAPH ENGINE
# Political Families
# ==========================================================


@dataclass(slots=True)
class Family:

    id: int

    ordre: str

    allegeance: str

    destiny_left: int

    destiny_center: int

    destiny_right: int

    opposite: int = 0

    unstable: bool = False

# ==========================================================
# Families
# ==========================================================


FAMILIES = [

    Family(1, "Noblesse",    "Conservateur", 1, 2, 3),

    Family(2, "Chevalerie",  "Conservateur", 2, 3, 4),

    Family(3, "Clergé",      "Conservateur", 3, 4, 5),

    Family(4, "Bourgeoisie", "Conservateur", 4, 5, 6),

    Family(5, "Paysannerie", "Conservateur", 5, 6, 7),

    Family(
    6,
    "Plèbe",
    "Conservateur",
    6,
    7,
    8,
    opposite=7,
    unstable=True,
),

Family(
    7,
    "Plèbe",
    "Réformateur",
    5,
    6,
    7,
    opposite=6,
    unstable=True,
),

    Family(8, "Paysannerie", "Réformateur", 6, 7, 8),

    Family(9, "Bourgeoisie", "Réformateur", 7, 8, 9),

    Family(10, "Clergé",     "Réformateur", 8, 9, 10),

    Family(11, "Chevalerie", "Réformateur", 9, 10, 11),

    Family(12, "Noblesse",   "Réformateur", 10, 11, 12),

]

# ==========================================================
# Helpers
# ==========================================================


def get_family(family_id: int) -> Family:

    return FAMILIES[family_id - 1]


def is_unstable(family_id: int) -> bool:

    return get_family(family_id).unstable

# ==========================================================
# Allegiance Switch
# ==========================================================


def opposite_family(family_id: int) -> int:

    family = get_family(family_id)

    if family.opposite == 0:

        return family.id

    return family.opposite