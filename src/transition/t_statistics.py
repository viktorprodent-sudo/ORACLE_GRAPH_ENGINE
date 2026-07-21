from __future__ import annotations

from collections import defaultdict

from transition.builder import TransitionContext


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/t_statistics.py
# ==========================================================


class TransitionStatistics:

    """
    Analyse une transition.

    Ce module ne modifie jamais les données.
    Il calcule uniquement des indicateurs.
    """

    def __init__(self):

        self.reset()

    # ------------------------------------------------------

    def reset(self):

        self.sources = 0
        self.targets = 0

        self.total_links = 0

        self.average_inputs = 0.0
        self.average_outputs = 0.0

        self.min_inputs = 0
        self.max_inputs = 0

        self.min_outputs = 0
        self.max_outputs = 0

        self.input_distribution = defaultdict(int)
        self.output_distribution = defaultdict(int)

        self.quality_score = 0.0
        self.balance_score = 0.0
        self.readability_score = 0.0

    # ------------------------------------------------------

    def analyse(
        self,
        context: TransitionContext,
    ):

        self.reset()

        self.sources = len(context.sources)
        self.targets = len(context.targets)

        total_inputs = 0
        total_outputs = 0

        input_values = []
        output_values = []

        # --------------------------
        # Targets
        # --------------------------

        for target in context.targets:

            value = len(target.inputs)

            input_values.append(value)

            total_inputs += value

            self.input_distribution[value] += 1

        # --------------------------
        # Sources
        # --------------------------

        for source in context.sources:

            value = len(source.outputs)

            output_values.append(value)

            total_outputs += value

            self.output_distribution[value] += 1

        self.total_links = total_outputs

        if input_values:

            self.min_inputs = min(input_values)
            self.max_inputs = max(input_values)

            self.average_inputs = (

                total_inputs

                / len(input_values)

            )

        if output_values:

            self.min_outputs = min(output_values)
            self.max_outputs = max(output_values)

            self.average_outputs = (

                total_outputs

                / len(output_values)

            )

        self.compute_scores()

        return self.export()

    # ------------------------------------------------------

    def compute_scores(self):

        # ----------------------
        # Balance
        # ----------------------

        delta_inputs = (

            self.max_inputs

            - self.min_inputs

        )

        delta_outputs = (

            self.max_outputs

            - self.min_outputs

        )

        self.balance_score = max(

            0,

            100

            - (

                delta_inputs

                + delta_outputs

            ) * 10,

        )

        # ----------------------
        # Lisibilité
        # ----------------------

        density = 0

        if self.sources:

            density = (

                self.total_links

                / self.sources

            )

        self.readability_score = max(

            0,

            100

            - abs(

                density

                - 2.5

            ) * 20,

        )

        # ----------------------
        # Qualité globale
        # ----------------------

        self.quality_score = round(

            (

                self.balance_score

                + self.readability_score

            )

            / 2,

            2,

        )

    # ------------------------------------------------------

    def export(self):

        return {

            "sources": self.sources,

            "targets": self.targets,

            "total_links": self.total_links,

            "average_inputs": round(

                self.average_inputs,

                2,

            ),

            "average_outputs": round(

                self.average_outputs,

                2,

            ),

            "min_inputs": self.min_inputs,

            "max_inputs": self.max_inputs,

            "min_outputs": self.min_outputs,

            "max_outputs": self.max_outputs,

            "input_distribution": dict(

                self.input_distribution

            ),

            "output_distribution": dict(

                self.output_distribution

            ),

            "balance_score": round(

                self.balance_score,

                2,

            ),

            "readability_score": round(

                self.readability_score,

                2,

            ),

            "quality_score": self.quality_score,

        }

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)
        print("TRANSITION STATISTICS")
        print("=" * 50)

        print()

        print(f"Sources            : {self.sources}")
        print(f"Targets            : {self.targets}")
        print(f"Liens              : {self.total_links}")

        print()

        print(f"Entrées moyennes   : {self.average_inputs:.2f}")
        print(f"Sorties moyennes   : {self.average_outputs:.2f}")

        print()

        print(f"Balance            : {self.balance_score:.2f}")
        print(f"Lisibilité         : {self.readability_score:.2f}")
        print(f"Qualité globale    : {self.quality_score:.2f}")


# ==========================================================


_statistics = TransitionStatistics()


def analyse(context):

    return _statistics.analyse(context)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate as graph_allocate

    from solver import solve

    from allocation import allocate

    from builder import build as build_context

    from linker import build

    from rebalance import rebalance

    from t_optimizer import optimize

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

    analyse(context)

    _statistics.report()