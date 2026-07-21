# ==========================================================
# ORACLE GRAPH ENGINE V2
# svg/annotations.py
# ==========================================================

from .destiny import VERTICAL_OFFSET


LEFT_MARGIN = 18
TOUR_X = 28
BRACE_X = 70
TITLE_X = 90


def draw_brace(svg, x, y1, y2):

    h = y2 - y1
    c = h * 0.18

    path = (
        f"M{x+18},{y1} "
        f"C{x+6},{y1} {x+6},{y1+c} {x},{y1+c} "
        f"L{x},{y2-c} "
        f"C{x+6},{y2-c} {x+6},{y2} {x+18},{y2}"
    )

    svg.append(

        f'<path '
        f'd="{path}" '
        f'fill="none" '
        f'stroke="#333" '
        f'stroke-width="3"/>'

    )


# ==========================================================


def render_annotations(

    svg,

    layout,

    graph,

):

    positions = layout.positions

    # ------------------------------------------------------
    # Tours
    # ------------------------------------------------------

    for tour in range(1, 11):

        cards = graph.cards_of_tour(tour)

        if not cards:
            continue

        _, y = positions[cards[0].id]

        svg.append(

            f'<text '
            f'x="{TOUR_X}" '
            f'y="{y+5}" '
            f'font-size="16" '
            f'font-weight="bold">'
            f'T{tour}'
            f'</text>'

        )

    # ------------------------------------------------------
    # Destins
    # ------------------------------------------------------

    last_cards = graph.cards_of_tour(10)

    if last_cards:

        _, last_y = positions[last_cards[0].id]

        destiny_y = last_y + VERTICAL_OFFSET

        svg.append(

            f'<text '
            f'x="{LEFT_MARGIN}" '
            f'y="{destiny_y+5}" '
            f'font-size="16" '
            f'font-weight="bold">'
            f'Destins'
            f'</text>'

        )

    # ------------------------------------------------------
    # Phases
    # ------------------------------------------------------

    phases = [

        ("Phase I : Orientation", 1, 3),

        ("Phase II : Basculement", 4, 7),

        ("Phase III : Conséquences", 8, 10),

    ]

    for title, first, last in phases:

        first_cards = graph.cards_of_tour(first)
        last_cards = graph.cards_of_tour(last)

        if not first_cards or not last_cards:
            continue

        _, y1 = positions[first_cards[0].id]
        _, y2 = positions[last_cards[0].id]

        draw_brace(

            svg,

            BRACE_X,

            y1 - 18,

            y2 + 18,

        )

        svg.append(

            f'<text '
            f'x="{TITLE_X}" '
            f'y="{y1-30}" '
            f'font-size="15" '
            f'font-weight="bold">'
            f'{title}'
            f'</text>'

        )