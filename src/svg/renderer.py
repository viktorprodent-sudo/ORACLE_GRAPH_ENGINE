from pathlib import Path

from layout import Layout

from .palette import order_color, is_conservateur
from .style import svg_style
from .legend import render_legend
from .destiny import render_destinies

from .annotations import render_annotations


# ==========================================================
# ORACLE GRAPH ENGINE V2
# svg/renderer.py
# ==========================================================


class SVGRenderer:

    def __init__(self):

        self.layout = Layout()

        self.card_radius = 24

        self.destin_radius = 30

        self.margin = 100

    # ------------------------------------------------------

    def render(

        self,

        graph,

        output_file="output/oracle_graph.svg",

    ):

        positions = self.layout.compute(graph)

        width = self.layout.width() + self.margin
        height = self.layout.height() + 220

        svg = []

        svg.append(
            '<?xml version="1.0" encoding="UTF-8"?>'
        )

        svg.append(

            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{width}" '
            f'height="{height}" '
            f'viewBox="0 0 {width} {height}">'

        )

        svg.append(

            svg_style()

        )

        # --------------------------------------------------
        # Connexions
        # --------------------------------------------------

        edge_count = 0

        for card in graph.all_cards():

            x1, y1 = positions[card.id]

            for target_id in sorted(card.outputs):

                if isinstance(target_id, str):

                    continue

                edge_count += 1

                x2, y2 = positions[target_id]

                svg.append(

                    f'<line '
                    f'x1="{x1}" '
                    f'y1="{y1}" '
                    f'x2="{x2}" '
                    f'y2="{y2}"/>'

                )

        print(

            f"[SVG] lignes générées = {edge_count}"

        )

        # --------------------------------------------------
        # Cartes
        # --------------------------------------------------

        for card in graph.all_cards():

            x, y = positions[card.id]

            color = order_color(card)

            border = 2 + max(0, card.poids_consequence)

            if is_conservateur(card):

                svg.append(

                    f'<circle '
                    f'cx="{x}" '
                    f'cy="{y}" '
                    f'r="{self.card_radius}" '
                    f'fill="{color}" '
                    f'stroke="#222" '
                    f'stroke-width="{border}"/>'

                )

            else:

                r = self.card_radius

                points = (

                    f"{x},{y-r} "
                    f"{x-r*0.87},{y+r*0.5} "
                    f"{x+r*0.87},{y+r*0.5}"

                )

                svg.append(

                    f'<polygon '
                    f'points="{points}" '
                    f'fill="{color}" '
                    f'stroke="#222" '
                    f'stroke-width="{border}"/>'

                )

            svg.append(

                f'<text '
                f'x="{x}" '
                f'y="{y+5}" '
                f'class="label">'
                f'{card.id}'
                f'</text>'

            )

        # --------------------------------------------------
        # Destins
        # --------------------------------------------------

        render_annotations(

            svg,

            self.layout,

            graph,

        )

        render_destinies(

            svg,

            self.layout,

            graph,

        )

        # --------------------------------------------------
        # Légende
        # --------------------------------------------------

        render_legend(

            svg,

            width,

        )

        # --------------------------------------------------
        # Fermeture
        # --------------------------------------------------

        svg.append("</svg>")

        output = Path(output_file)

        output.parent.mkdir(

            parents=True,

            exist_ok=True,

        )

        output.write_text(

            "\n".join(svg),

            encoding="utf-8",

        )

        return output