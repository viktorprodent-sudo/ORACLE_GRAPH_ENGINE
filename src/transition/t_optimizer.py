from __future__ import annotations

from transition.builder import TransitionContext


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/t_optimizer.py
# ==========================================================


class TransitionOptimizer:
    """
    Optimisation locale d'une transition.

    Ce module ne crée ni ne supprime de liens.
    Il tente uniquement d'améliorer leur qualité.
    """

    def __init__(self):

        self.iterations = 0
        self.swaps = 0
        self.score_before = 0
        self.score_after = 0

    # ------------------------------------------------------

    def optimize(
        self,
        context: TransitionContext,
    ):

        self.iterations = 0
        self.swaps = 0

        self.score_before = self.score(context)

        improved = True

        while improved:

            improved = False

            self.iterations += 1

            for source in context.sources:

                outputs = sorted(source.outputs)

                if len(outputs) < 2:
                    continue

                best = self.best_order(
                    source.id,
                    outputs,
                )

                if best != outputs:

                    source.outputs.clear()

                    source.outputs.update(best)

                    self.swaps += 1

                    improved = True

        self.score_after = self.score(context)

        return context

    # ------------------------------------------------------

    def best_order(
        self,
        source_id,
        outputs,
    ):

        return sorted(

            outputs,

            key=lambda target: (

                abs(target - source_id),

                target,

            ),

        )

    # ------------------------------------------------------

    def score(
        self,
        context,
    ):

        """
        Score local.

        Plus il est faible,
        meilleure est la transition.
        """

        score = 0

        for source in context.sources:

            for target in source.outputs:

                score += abs(

                    source.id

                    - target

                )

        return score

    # ------------------------------------------------------

    def improvement(self):

        return (

            self.score_before

            - self.score_after

        )

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("TRANSITION OPTIMIZER")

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

        print()

        print(

            f"Score initial : "

            f"{self.score_before}"

        )

        print(

            f"Score final : "

            f"{self.score_after}"

        )

        print(

            f"Gain : "

            f"{self.improvement()}"

        )


# ==========================================================


_optimizer = TransitionOptimizer()


def optimize(context):

    return _optimizer.optimize(context)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate as graph_allocate

    from solver import solve

    from allocation import allocate

    from builder import build as build_context

    from linker import build

    from rebalance import rebalance

    graph = read_excel(

        "../data/oracle_engine.xlsx"

    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    contexts = build_context(state)

    context = contexts[1]

    build(context)

    rebalance(context)

    optimize(context)

    _optimizer.report()