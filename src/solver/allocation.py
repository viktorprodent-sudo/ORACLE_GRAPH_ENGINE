from collections import defaultdict

from solver import SolverState


# ==========================================================
# ORACLE GRAPH ENGINE V2
# solver/allocation.py
# ==========================================================


class AllocationEngine:

    """
    Détermine les besoins théoriques de chaque transition.

    Aucune connexion n'est créée ici.

    Ce module calcule uniquement les capacités
    nécessaires au solveur.
    """

    def __init__(self):

        self.transition_statistics = {}

    # ------------------------------------------------------

    def allocate(self, state: SolverState):

        self.transition_statistics.clear()

        for transition in state.transitions.values():

            self.allocate_transition(
                state,
                transition,
            )

        return state

    # ------------------------------------------------------

    def allocate_transition(
        self,
        state,
        transition,
    ):

        sources = [
            state.cards[i]
            for i in transition.sources
        ]

        targets = [
            state.cards[i]
            for i in transition.targets
        ]

        min_outputs = sum(
            c.required_outputs
            for c in sources
        )

        max_outputs = sum(
            c.allowed_outputs
            for c in sources
        )

        min_inputs = sum(
            c.required_inputs
            for c in targets
        )

        max_inputs = sum(
            c.allowed_inputs
            for c in targets
        )

        feasible = True

        if max_outputs < min_inputs:
            feasible = False

        if max_inputs < min_outputs:
            feasible = False

        self.transition_statistics[
            transition.from_tour
        ] = {

            "sources": len(sources),

            "targets": len(targets),

            "min_outputs": min_outputs,

            "max_outputs": max_outputs,

            "min_inputs": min_inputs,

            "max_inputs": max_inputs,

            "feasible": feasible,

        }

    # ------------------------------------------------------

    def transition_is_feasible(
        self,
        from_tour,
    ):

        return self.transition_statistics[
            from_tour
        ]["feasible"]

    # ------------------------------------------------------

    def print_report(self):

        print()

        print("=" * 50)
        print("ALLOCATION ENGINE")
        print("=" * 50)

        print()

        for tour in sorted(
            self.transition_statistics
        ):

            stats = self.transition_statistics[
                tour
            ]

            icon = "✓"

            if not stats["feasible"]:
                icon = "✗"

            print(

                f"T{tour}"

                f" -> "

                f"T{tour+1}"

                f" | "

                f"{icon}"

            )

            print(

                f"    Sources : {stats['sources']}"

            )

            print(

                f"    Targets : {stats['targets']}"

            )

            print(

                f"    Sorties : "

                f"{stats['min_outputs']}"

                f" - "

                f"{stats['max_outputs']}"

            )

            print(

                f"    Entrées : "

                f"{stats['min_inputs']}"

                f" - "

                f"{stats['max_inputs']}"

            )

            print()


# ==========================================================


_allocator = AllocationEngine()


def allocate(state: SolverState):

    return _allocator.allocate(state)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate as graph_allocate

    from solver import solve

    graph = read_excel(
        "../data/oracle_engine.xlsx"
    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    _allocator.print_report()