from __future__ import annotations


# ==========================================================
# ORACLE GRAPH ENGINE V2
# layout_optimizer.py
# ==========================================================


class LayoutOptimizer:

    def __init__(self):

        self.iterations = 0

    # ------------------------------------------------------

    def optimize(self, graph):

        self.iterations = 0

        improved = True

        while improved:

            improved = False

            self.iterations += 1

            for tour in range(1, 10):

                upper = graph.cards_of_tour(tour)

                lower = graph.cards_of_tour(tour + 1)

                if self.improve_layer(

                    graph,

                    tour + 1,

                    upper,

                    lower,

                ):

                    improved = True

        return graph

    # ------------------------------------------------------

    def improve_layer(

        self,

        graph,

        lower_tour,

        upper_cards,

        lower_cards,

    ):

        improved = False

        current = self.count_crossings(

            upper_cards,

            lower_cards,

        )

        ids = graph.tour_order[lower_tour]

        changed = True

        

        while changed:

            changed = False

            for i in range(len(ids) - 1):

                lower_cards = graph.cards_of_tour(lower_tour)

                card_a = lower_cards[i]
                card_b = lower_cards[i + 1]

                if card_a.allegeance != card_b.allegeance:
                    continue

                ids[i], ids[i + 1] = ids[i + 1], ids[i]

                lower_cards = graph.cards_of_tour(lower_tour)

                new = self.count_crossings(

                    upper_cards,

                    lower_cards,

                )

                if new < current:

                    current = new

                    improved = True

                    changed = True

                else:

                    ids[i], ids[i + 1] = ids[i + 1], ids[i]

        return improved

    # ------------------------------------------------------

    def count_crossings(

        self,

        upper_cards,

        lower_cards,

    ):

        upper_order = {

            c.id: i

            for i, c

            in enumerate(upper_cards)

        }

        lower_order = {

            c.id: i

            for i, c

            in enumerate(lower_cards)

        }

        edges = []

        for source in upper_cards:

            for target in source.outputs:

                if target not in lower_order:

                    continue

                edges.append(

                    (

                        upper_order[source.id],

                        lower_order[target],

                    )

                )

        crossings = 0

        for i in range(len(edges)):

            a1, b1 = edges[i]

            for j in range(i + 1, len(edges)):

                a2, b2 = edges[j]

                if (a1 - a2) * (b1 - b2) < 0:

                    crossings += 1

        return crossings

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("LAYOUT OPTIMIZER")

        print("=" * 50)

        print()

        print(f"Iterations : {self.iterations}")


# ==========================================================


_optimizer = LayoutOptimizer()


def optimize(graph):

    return _optimizer.optimize(graph)