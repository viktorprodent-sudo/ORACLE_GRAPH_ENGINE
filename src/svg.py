from pathlib import Path

from layout import Layout


# ==========================================================
# ORACLE GRAPH ENGINE V2
# svg.py
# ==========================================================


class SVGRenderer:

    def __init__(self):

        self.layout = Layout()

        self.card_radius = 24

        self.destin_radius = 30

        self.margin = 100

    # ------------------------------------------------------

    def render(self, graph, output_file="output/oracle_graph.svg"):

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

        svg.append(self._style())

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
                    f'y2="{y2}" '
                    f'stroke="#ff0000" '
                    f'stroke-width="4" '
                    f'stroke-linecap="round"/>'
                )

        print(f"[SVG] lignes générées = {edge_count}")

        # --------------------------------------------------
        # Cartes
        # --------------------------------------------------

        for card in graph.all_cards():

            x, y = positions[card.id]

            svg.append(
                f'<circle '
                f'cx="{x}" '
                f'cy="{y}" '
                f'r="{self.card_radius}" '
                f'class="card"/>'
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

        last = graph.last_tour()

        if last:

            xs = [
                positions[c.id][0]
                for c in last
            ]

            start = min(xs)
            end = max(xs)

            if len(xs) == 1:
                step = 100
            else:
                step = (end - start) / 11

            y = max(
                p[1]
                for p in positions.values()
            ) + 150

            for i in range(12):

                x = start + i * step

                svg.append(
                    f'<circle '
                    f'cx="{x:.0f}" '
                    f'cy="{y}" '
                    f'r="{self.destin_radius}" '
                    f'class="destin"/>'
                )

                svg.append(
                    f'<text '
                    f'x="{x:.0f}" '
                    f'y="{y+5}" '
                    f'class="destin_label">'
                    f'D{i+1}'
                    f'</text>'
                )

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

    # ------------------------------------------------------

    def _style(self):

        return """
<style>

svg{
background:#f8f8f8;
}

.edge{
stroke:#777;
stroke-width:2;
opacity:.6;
}

.card{
fill:white;
stroke:#222;
stroke-width:2;
}

.destin{
fill:#222;
stroke:#FFD54F;
stroke-width:3;
}

.label{
font-family:Arial;
font-size:14px;
font-weight:bold;
text-anchor:middle;
fill:#222;
}

.destin_label{
font-family:Arial;
font-size:14px;
font-weight:bold;
text-anchor:middle;
fill:white;
}

</style>
"""


# ==========================================================