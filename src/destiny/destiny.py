from dataclasses import dataclass


# ==========================================================
# ORACLE GRAPH ENGINE
# Destiny
# ==========================================================


@dataclass(slots=True)
class Destiny:

    id: int

    titre: str

    ordre: str

    allegeance: str

    description: str = ""

    epilogue: str = ""

# ==========================================================
# Destinies
# ==========================================================


DESTINIES = [

    Destiny(1, "Destin 1", "Noblesse", "Conservateur"),
    Destiny(2, "Destin 2", "Chevalerie", "Conservateur"),
    Destiny(3, "Destin 3", "Clergé", "Conservateur"),
    Destiny(4, "Destin 4", "Bourgeoisie", "Conservateur"),
    Destiny(5, "Destin 5", "Paysannerie", "Conservateur"),
    Destiny(6, "Destin 6", "Plèbe", "Conservateur"),

    Destiny(7, "Destin 7", "Noblesse", "Réformateur"),
    Destiny(8, "Destin 8", "Chevalerie", "Réformateur"),
    Destiny(9, "Destin 9", "Clergé", "Réformateur"),
    Destiny(10, "Destin 10", "Bourgeoisie", "Réformateur"),
    Destiny(11, "Destin 11", "Paysannerie", "Réformateur"),
    Destiny(12, "Destin 12", "Plèbe", "Réformateur"),

]

# ==========================================================
# Helpers
# ==========================================================


def get_destiny(destiny_id: int) -> Destiny:

    return DESTINIES[destiny_id - 1]