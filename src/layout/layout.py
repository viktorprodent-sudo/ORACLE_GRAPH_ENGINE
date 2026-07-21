from .layout_optimizer import optimize as optimize_layout
from .political import reorder_tour

from model import Graph


# ==========================================================
# ORACLE GRAPH ENGINE V2
# layout.py
# ==========================================================


class Layout:

    def __init__(self):

        self.positions = {}

        self.margin_x = 120
        self.margin_y = 120

        self.horizontal_spacing = 120
        self.vertical_spacing = 260

    # ------------------------------------------------------

    def compute(self, graph: Graph):

        self.positions.clear()

        # ------------------------------------------
        # Ordonnancement politique
        # ------------------------------------------

        for tour in range(1, 11):

            cards = graph.cards_of_tour(tour)

            ordered = reorder_tour(cards)

            graph.tour_order[tour] = [

                card.id

                for card in ordered

            ]

        # ------------------------------------------
        # Optimisation des croisements
        # ------------------------------------------

        optimize_layout(graph)

        # ------------------------------------------

        max_cards = max(

            len(graph.cards_of_tour(t))

            for t in range(1, 11)

        )

        board_width = (

            (max_cards - 1)

            * self.horizontal_spacing

        )

        for tour in range(1, 11):

            cards = graph.cards_of_tour(tour)

            count = len(cards)

            if count == 0:
                continue

            row_width = (

                (count - 1)

                * self.horizontal_spacing

            )

            start_x = (

                self.margin_x

                + (board_width - row_width) / 2

            )

            y = (

                self.margin_y

                + (tour - 1)

                * self.vertical_spacing

            )

            for index, card in enumerate(cards):

                x = (

                    start_x

                    + index

                    * self.horizontal_spacing

                )

                self.positions[card.id] = (

                    round(x),

                    round(y),

                )

        return self.positions

    # ------------------------------------------------------

    def position(self, card_id):

        return self.positions[card_id]

    # ------------------------------------------------------

    def x(self, card_id):

        return self.positions[card_id][0]

    # ------------------------------------------------------

    def y(self, card_id):

        return self.positions[card_id][1]

    # ------------------------------------------------------

    def width(self):

        xs = [

            p[0]

            for p in self.positions.values()

        ]

        return max(xs) - min(xs) + self.margin_x * 2

    # ------------------------------------------------------

    def height(self):

        ys = [

            p[1]

            for p in self.positions.values()

        ]

        return max(ys) - min(ys) + self.margin_y * 2

    # ------------------------------------------------------

    def print_layout(self):

        print()

        print("=" * 45)
        print("LAYOUT")
        print("=" * 45)

        print()

        for card_id in sorted(self.positions):

            x, y = self.positions[card_id]

            print(

                f"{card_id:02d}"

                f" -> ({x},{y})"

            )


# ==========================================================