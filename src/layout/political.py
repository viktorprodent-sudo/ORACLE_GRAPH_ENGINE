from .constraints import POLITICAL_PHASE, MAX_SHIFT


# ==========================================================
# ORACLE GRAPH ENGINE
# Political Layout Engine
# ==========================================================


LEFT = "LEFT"
RIGHT = "RIGHT"


def phase(tour: int) -> str:

    return POLITICAL_PHASE[tour]


def max_shift(tour: int) -> int:

    return MAX_SHIFT[phase(tour)]


def preferred_side(card) -> str:

    if card.allegeance.lower() == "conservateur":
        return LEFT

    return RIGHT


def can_swap(card_a, index_a, card_b, index_b):

    # Toujours autorisé si même allégeance

    if preferred_side(card_a) == preferred_side(card_b):

        return True

    shift = abs(index_a - index_b)

    return shift <= max_shift(card_a.tour)


def allowed_interval(card, tour_size):

    side = preferred_side(card)

    middle = (tour_size - 1) / 2

    phase_name = phase(card.tour)

    if phase_name == "EARLY":

        margin = 1

    elif phase_name == "MIDDLE":

        margin = 3

    else:

        margin = 1

    if side == LEFT:

        return (
            0,
            int(middle + margin)
        )

    return (
        int(middle - margin),
        tour_size - 1
    )


def reorder_tour(cards):

    conservateurs = [
        c for c in cards
        if preferred_side(c) == LEFT
    ]

    reformateurs = [
        c for c in cards
        if preferred_side(c) == RIGHT
    ]

    return conservateurs + reformateurs


from .constraints import TARGET_RATIO


def target_ratio(tour: int):

    return TARGET_RATIO[phase(tour)]