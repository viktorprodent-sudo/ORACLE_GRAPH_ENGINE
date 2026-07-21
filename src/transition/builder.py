from __future__ import annotations
from config import BRANCHING_RATE, POLARIZATION
from dataclasses import dataclass, field
from typing import Dict, List

from solver.solver import SolverState, TransitionState, SolverCard


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/builder.py
# ==========================================================


@dataclass(slots=True)
class TransitionContext:
    """
    Représente une transition entièrement préparée.

    Aucun lien n'est créé ici.
    """

    transition: TransitionState

    sources: List[SolverCard] = field(default_factory=list)
    targets: List[SolverCard] = field(default_factory=list)

    total_required_inputs: int = 0
    total_allowed_inputs: int = 0

    total_required_outputs: int = 0
    total_allowed_outputs: int = 0

    feasible: bool = False

    branching_rate: float = 0.0
    polarization: float = 0.0

# ==========================================================


class TransitionBuilder:

    def __init__(self):

        self.contexts: Dict[int, TransitionContext] = {}

    # ------------------------------------------------------

    def build(self, state: SolverState):

        self.contexts.clear()

        for transition in state.transitions.values():

            context = self.build_transition(

                state,

                transition,

            )

            self.contexts[
                transition.from_tour
            ] = context

        return self.contexts

    # ------------------------------------------------------

    def build_transition(

        self,

        state: SolverState,

        transition: TransitionState,

    ):

        sources = [

            state.cards[i]

            for i in transition.sources

        ]

        targets = [

            state.cards[i]

            for i in transition.targets

        ]

        context = TransitionContext(

            transition=transition,

            sources=sources,

            targets=targets,

            branching_rate=BRANCHING_RATE[transition.from_tour],

            polarization=POLARIZATION[transition.from_tour],

        )

        context.total_required_outputs = sum(

            c.required_outputs

            for c in sources

        )

        context.total_allowed_outputs = sum(

            c.allowed_outputs

            for c in sources

        )

        context.total_required_inputs = sum(

            c.required_inputs

            for c in targets

        )

        context.total_allowed_inputs = sum(

            c.allowed_inputs

            for c in targets

        )

        context.feasible = self.is_feasible(

            context

        )

        return context

    # ------------------------------------------------------

    def is_feasible(

        self,

        context: TransitionContext,

    ) -> bool:

        if (

            context.total_allowed_outputs

            <

            context.total_required_inputs

        ):

            return False

        if (

            context.total_allowed_inputs

            <

            context.total_required_outputs

        ):

            return False

        return True

    # ------------------------------------------------------

    def get(

        self,

        from_tour: int,

    ) -> TransitionContext:

        return self.contexts[from_tour]

    # ------------------------------------------------------

    def all(self):

        return list(

            self.contexts.values()

        )

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("TRANSITION BUILDER")

        print("=" * 50)

        print()

        for context in self.all():

            icon = "✓"

            if not context.feasible:

                icon = "✗"

            print(

                f"T{context.transition.from_tour}"

                f" -> "

                f"T{context.transition.to_tour}"

                f" {icon}"

            )

            print(

                f"Sources : "

                f"{len(context.sources)}"

            )

            print(

                f"Targets : "

                f"{len(context.targets)}"

            )

            print(

                f"Outputs : "

                f"{context.total_required_outputs}"

                f"/"

                f"{context.total_allowed_outputs}"

            )

            print(

                f"Inputs : "

                f"{context.total_required_inputs}"

                f"/"

                f"{context.total_allowed_inputs}"

            )

            print()


# ==========================================================


_builder = TransitionBuilder()


def build(state):

    return _builder.build(state)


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

    build(state)

    _builder.report()