from collections import defaultdict

from solver import SolverState


# ==========================================================
# ORACLE GRAPH ENGINE V2
# solver/statistics.py
# ==========================================================


class StatisticsEngine:

    """
    Analyse l'état du solveur.

    Aucune modification n'est effectuée.

    Ce module sert uniquement
    à mesurer la qualité du graphe.
    """

    def __init__(self):

        self.reset()

    # ------------------------------------------------------

    def reset(self):

        self.total_cards = 0

        self.total_connections = 0

        self.average_inputs = 0.0

        self.average_outputs = 0.0

        self.cards_per_tour = {}

        self.inputs_distribution = defaultdict(int)

        self.outputs_distribution = defaultdict(int)

        self.transition_statistics = {}

    # ------------------------------------------------------

    def analyse(
        self,
        state: SolverState,
    ):

        self.reset()

        self.total_cards = len(state.cards)

        total_inputs = 0

        total_outputs = 0

        # ---------------------------------------------

        tours = defaultdict(int)

        for card in state.cards.values():

            tours[card.tour] += 1

            inputs = len(card.inputs)

            outputs = len(card.outputs)

            total_inputs += inputs

            total_outputs += outputs

            self.inputs_distribution[
                inputs
            ] += 1

            self.outputs_distribution[
                outputs
            ] += 1

        self.cards_per_tour = dict(tours)

        # ---------------------------------------------

        self.total_connections = total_outputs

        if self.total_cards:

            self.average_inputs = (
                total_inputs
                / self.total_cards
            )

            self.average_outputs = (
                total_outputs
                / self.total_cards
            )

        # ---------------------------------------------

        for transition in state.transitions.values():

            sources = len(
                transition.sources
            )

            targets = len(
                transition.targets
            )

            links = 0

            for source in transition.sources:

                links += len(
                    state.cards[source].outputs
                )

            self.transition_statistics[
                transition.from_tour
            ] = {

                "sources": sources,

                "targets": targets,

                "connections": links,

            }

        state.statistics = self.export()

        return state

    # ------------------------------------------------------

    def export(self):

        return {

            "total_cards":
            self.total_cards,

            "total_connections":
            self.total_connections,

            "average_inputs":
            round(
                self.average_inputs,
                2,
            ),

            "average_outputs":
            round(
                self.average_outputs,
                2,
            ),

            "cards_per_tour":
            self.cards_per_tour,

            "inputs_distribution":
            dict(
                self.inputs_distribution
            ),

            "outputs_distribution":
            dict(
                self.outputs_distribution
            ),

            "transition_statistics":
            self.transition_statistics,

        }

    # ------------------------------------------------------

    def print_report(self):

        print()

        print("=" * 50)

        print("STATISTICS")

        print("=" * 50)

        print()

        print(
            f"Cartes : {self.total_cards}"
        )

        print(
            f"Connexions : {self.total_connections}"
        )

        print()

        print(
            f"Entrées moyennes : "
            f"{self.average_inputs:.2f}"
        )

        print(
            f"Sorties moyennes : "
            f"{self.average_outputs:.2f}"
        )

        print()

        print("Cartes par tour")

        for tour in sorted(
            self.cards_per_tour
        ):

            print(

                f"Tour {tour} : "

                f"{self.cards_per_tour[tour]}"

            )

        print()

        print("Transitions")

        for tour in sorted(
            self.transition_statistics
        ):

            data = self.transition_statistics[
                tour
            ]

            print(

                f"T{tour}"

                f" -> "

                f"T{tour+1}"

                f" : "

                f"{data['connections']}"

                f" liens"

            )


# ==========================================================


_statistics = StatisticsEngine()


def analyse(state):

    return _statistics.analyse(state)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate as graph_allocate

    from solver import solve

    from allocation import allocate

    from transition import build

    from s_repair import repair

    from optimization import optimize

    graph = read_excel(
        "../data/oracle_engine.xlsx"
    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    build(state)

    repair(state)

    optimize(state)

    analyse(state)

    _statistics.print_report()