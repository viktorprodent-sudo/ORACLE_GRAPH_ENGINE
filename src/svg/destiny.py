# ==========================================================
# ORACLE GRAPH ENGINE
# svg/destiny.py
# ==========================================================

from destiny.destiny import DESTINIES
from .palette import order_color


RADIUS = 30
VERTICAL_OFFSET = 220


def render_destinies(

    svg,

    layout,

    graph,

):

    positions = layout.positions

    last_cards = graph.cards_of_tour(10)

    if not last_cards:

        return

    xs = [

        positions[card.id][0]

        for card in last_cards

    ]

    last_y = max(

        p[1]

        for p in positions.values()

    )

    destiny_y = last_y + VERTICAL_OFFSET

    # --------------------------------------------------
    # Connexions
    # --------------------------------------------------

    count = len(xs)

    for i, card in enumerate(last_cards):

        x1, y1 = positions[card.id]

        targets = {i}

        if i > 0:
            targets.add(i - 1)

        if i < count - 1:
            targets.add(i + 1)

        for target in sorted(targets):

            x2 = xs[target]

            svg.append(

                f'<line '
                f'x1="{x1}" '
                f'y1="{y1}" '
                f'x2="{x2}" '
                f'y2="{destiny_y}" '
                f'stroke="#555" '
                f'stroke-width="2"/>'

            )

    # --------------------------------------------------
    # Destins
    # --------------------------------------------------

    for destiny, x in zip(DESTINIES, xs):

        color = order_color(destiny)

        if destiny.allegeance == "Conservateur":

            svg.append(

                f'<circle '
                f'cx="{x}" '
                f'cy="{destiny_y}" '
                f'r="{RADIUS}" '
                f'fill="{color}" '
                f'stroke="#000000" '
                f'stroke-width="2"/>'

            )

        else:

            points = (

                f"{x},{destiny_y-RADIUS} "
                f"{x-RADIUS*0.87},{destiny_y+RADIUS*0.5} "
                f"{x+RADIUS*0.87},{destiny_y+RADIUS*0.5}"

            )

            svg.append(

                f'<polygon '
                f'points="{points}" '
                f'fill="{color}" '
                f'stroke="#000000" '
                f'stroke-width="2"/>'

            )

        svg.append(

            f'<text '
            f'x="{x}" '
            f'y="{destiny_y+5}" '
            f'class="label">'
            f'{destiny.id}'
            f'</text>'

        )