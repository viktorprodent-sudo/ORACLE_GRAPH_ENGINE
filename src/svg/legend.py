# ==========================================================
# ORACLE GRAPH ENGINE V2
# svg/legend.py
# ==========================================================

from .palette import ORDER_COLORS


def render_legend(svg, width):

    x = width - 280
    y = 40

    # --------------------------------------------------
    # ORDRES
    # --------------------------------------------------

    svg.append(
        f'<text x="{x}" y="{y}" '
        f'font-size="24" '
        f'font-weight="bold">'
        f'Ordres'
        f'</text>'
    )

    y += 30

    for order, color in ORDER_COLORS.items():

        svg.append(

            f'<rect '
            f'x="{x}" '
            f'y="{y-12}" '
            f'width="18" '
            f'height="18" '
            f'fill="{color}" '
            f'stroke="#222"/>'

        )

        svg.append(

            f'<text '
            f'x="{x+28}" '
            f'y="{y+2}" '
            f'font-size="18">'
            f'{order}'
            f'</text>'

        )

        y += 24

    # --------------------------------------------------
    # ALLÉGEANCES
    # --------------------------------------------------

    y += 18

    svg.append(
        f'<text x="{x}" y="{y}" '
        f'font-size="24" '
        f'font-weight="bold">'
        f'Allégeances'
        f'</text>'
    )

    y += 30

    # Cercle
    svg.append(

        f'<circle '
        f'cx="{x+9}" '
        f'cy="{y-4}" '
        f'r="9" '
        f'fill="#FFFFFF" '
        f'stroke="#222" '
        f'stroke-width="2"/>'

    )

    svg.append(

        f'<text '
        f'x="{x+28}" '
        f'y="{y+2}" '
        f'font-size="18">'
        f'Conservateur'
        f'</text>'

    )

    y += 24

    # Triangle
    points = (
        f"{x+9},{y-13} "
        f"{x},{y+5} "
        f"{x+18},{y+5}"
    )

    svg.append(

        f'<polygon '
        f'points="{points}" '
        f'fill="#FFFFFF" '
        f'stroke="#222" '
        f'stroke-width="2"/>'

    )

    svg.append(

        f'<text '
        f'x="{x+28}" '
        f'y="{y+2}" '
        f'font-size="18">'
        f'Réformateur'
        f'</text>'

    )

