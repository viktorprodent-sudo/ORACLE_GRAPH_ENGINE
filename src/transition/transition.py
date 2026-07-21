from transition.builder import build as build_context
from transition.selector import select_target
from transition.linker import build as build_links
from transition.validator import validate
from transition.rebalance import rebalance
from transition.t_optimizer import optimize
from transition.t_statistics import analyse


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/transition.py
# ==========================================================


class TransitionEngine:

    """
    Orchestrateur du moteur Transition.

    Ce module ne contient aucune logique métier.
    Il coordonne simplement les différents
    sous-modules du moteur.
    """

    def __init__(self):

        self.contexts = {}

        self.statistics = {}

    # ------------------------------------------------------

    def build(self, state):

        self.contexts = build_context(state)

        for tour in sorted(self.contexts):

            self.process_transition(

                self.contexts[tour]

            )

        return state

    # ------------------------------------------------------

    def process_transition(

        self,

        context,

    ):

        # ------------------------------------------
        # Sélection
        # ------------------------------------------

        for source in context.sources:

            select_target(

                source,

                context,

            )

        # ------------------------------------------
        # Création des liens
        # ------------------------------------------

        build_links(

            context,

        )

        print()
        print("=" * 60)
        print(
            f"Après linker T{context.transition.from_tour}"
            f" -> T{context.transition.to_tour}"
        )

        for target in context.targets:

            print(
                f"{target.id:02d} : "
                f"{sorted(target.inputs)} "
                f"({len(target.inputs)}/{target.required_inputs})"
            )

        # ------------------------------------------
        # Validation
        # ------------------------------------------

        validate(

            context,

        )

        # ------------------------------------------
        # Rééquilibrage
        # ------------------------------------------

        rebalance(

            context,

        )

        print()
        print("=" * 60)
        print(
            f"Après rebalance T{context.transition.from_tour}"
            f" -> T{context.transition.to_tour}"
        )

        for target in context.targets:

            print(
                f"{target.id:02d} : "
                f"{sorted(target.inputs)} "
                f"({len(target.inputs)}/{target.required_inputs})"
            )

        # ------------------------------------------
        # Validation finale
        # ------------------------------------------

        validate(

            context,

        )

        # ------------------------------------------
        # Optimisation
        # ------------------------------------------

        optimize(

            context,

        )

        # ------------------------------------------
        # Statistiques
        # ------------------------------------------

        self.statistics[
            context.transition.from_tour
        ] = analyse(

            context,

        )

    # ------------------------------------------------------

    def get_context(

        self,

        tour,

    ):

        return self.contexts[tour]

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("TRANSITION ENGINE")

        print("=" * 50)

        print()

        print(

            f"Transitions : "

            f"{len(self.contexts)}"

        )

        print()

        for tour in sorted(

            self.statistics

        ):

            stats = self.statistics[tour]

            print(

                f"T{tour}"

                f" -> "

                f"T{tour+1}"

            )

            print(

                f"Liens : "

                f"{stats['total_links']}"

            )

            print(

                f"Qualité : "

                f"{stats['quality_score']}"

            )

            print()


# ==========================================================


_engine = TransitionEngine()


def build_transition(state):

    return _engine.build(state)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel
    from allocator import allocate as graph_allocate
    from solver import solve
    from allocation import allocate

    graph = read_excel(
        "../data/oracle_engine.xlsx"
    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    build_transition(state)

    _engine.report()