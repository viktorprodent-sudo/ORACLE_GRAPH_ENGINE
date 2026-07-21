from math import hypot

from solver import SolverState


# ==========================================================
# ORACLE GRAPH ENGINE V2
# solver/optimization.py
# ==========================================================


class OptimizationEngine:

    """
    Optimisation locale du graphe.

    Ce module n'ajoute ni ne supprime de connexions.

    Il tente uniquement d'améliorer
    la qualité du graphe produit
    par le solveur.
    """

    def __init__(self):

        self.swaps = 0

        self.iterations = 0

    # ------------------------------------------------------

    def optimize(
        self,
        state: SolverState,
    ):

        self.swaps = 0

        self.iterations = 0

        improved = True

        while improved:

            improved = False

            self.iterations += 1

            for transition in state.transitions.values():

                if self.optimize_transition(
                    state,
                    transition,
                ):

                    improved = True

        return state

    # ------------------------------------------------------

    def optimize_transition(
        self,
        state,
        transition,
    ):

        modified = False

        sources = [

            state.cards[i]

            for i in transition.sources

        ]

        for source in sources:

            outputs = sorted(source.outputs)

            if len(outputs) < 2:
                continue

            ordered = self.sort_outputs(

                source.id,

                outputs,

            )

            if ordered != outputs:

                source.outputs.clear()

                source.outputs.update(ordered)

                self.swaps += 1

                modified = True

        return modified

    # ------------------------------------------------------

    def sort_outputs(
        self,
        source_id,
        outputs,
    ):

        """
        Première heuristique.

        Les futures versions utiliseront
        les positions calculées
        par layout.py.

        Pour le moment :

        on rapproche les identifiants.
        """

        return sorted(

            outputs,

            key=lambda target: (

                abs(target - source_id),

                target,

            ),

        )

    # ------------------------------------------------------

    def graph_score(
        self,
        state,
    ):

        """
        Score simple.

        Plus le score est faible,

        meilleur est le graphe.
        """

        score = 0

        for card in state.cards.values():

            for target in card.outputs:

                score += abs(

                    target

                    - card.id

                )

        return score

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("OPTIMIZATION")

        print("=" * 50)

        print()

        print(

            f"Itérations : "

            f"{self.iterations}"

        )

        print(

            f"Réorganisations : "

            f"{self.swaps}"

        )


# ==========================================================


_optimizer = OptimizationEngine()


def optimize(state):

    return _optimizer.optimize(state)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate as graph_allocate

    from solver import solve

    from allocation import allocate

    from transition import build

    graph = read_excel(

        "../data/oracle_engine.xlsx"

    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    build(state)

    optimize(state)

    _optimizer.report()