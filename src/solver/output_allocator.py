from config import BRANCHING_RATE


# ==========================================================
# ORACLE GRAPH ENGINE V3
# solver/output_allocator.py
# ==========================================================


class OutputAllocator:

    """
    Détermine quelles cartes auront 2 ou 3 sorties
    en fonction du tour.

    Aucun lien n'est créé ici.
    """

    def allocate(self, state):

        for card in state.cards.values():

            if card.allowed_outputs < 3:
                continue

            rate = BRANCHING_RATE[card.tour]

            print(
                f"[OutputAllocator] "
                f"Carte {card.id} "
                f"T{card.tour} "
                f"rate={rate}"
            )

        return state


# ==========================================================

_allocator = OutputAllocator()


def allocate(state):

    return _allocator.allocate(state)