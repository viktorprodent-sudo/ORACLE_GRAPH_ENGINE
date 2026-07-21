from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Set

from model import Graph, Card


# ==========================================================
# ORACLE GRAPH ENGINE V2
# solver/solver.py
# ==========================================================


@dataclass(slots=True)
class SolverCard:
    """
    Copie temporaire d'une carte utilisée par le solveur.

    Le Graph d'origine n'est jamais modifié directement.
    """

    id: int
    tour: int

    ordre: str
    allegeance: str

    required_inputs: int
    allowed_inputs: int

    required_outputs: int
    allowed_outputs: int

    inputs: Set[int] = field(default_factory=set)
    outputs: Set[int] = field(default_factory=set)

    solved: bool = False


# ==========================================================


@dataclass(slots=True)
class TransitionState:

    from_tour: int
    to_tour: int

    sources: List[int] = field(default_factory=list)
    targets: List[int] = field(default_factory=list)

    solved: bool = False


# ==========================================================


@dataclass(slots=True)
class SolverState:

    cards: Dict[int, SolverCard] = field(default_factory=dict)

    transitions: Dict[int, TransitionState] = field(default_factory=dict)

    current_transition: int = 1

    solved: bool = False

    statistics: dict = field(default_factory=dict)


# ==========================================================


class Solver:

    def __init__(self):

        self.state = SolverState()

    # ------------------------------------------------------

    def prepare(self, graph: Graph):

        """
        Création d'un état de résolution indépendant.
        """

        self.state = SolverState()

        # ------------------------------
        # Cartes
        # ------------------------------

        for card in graph.all_cards():

            self.state.cards[card.id] = SolverCard(

                id=card.id,

                tour=card.tour,

                ordre=card.ordre,
                allegeance=card.allegeance,

                required_inputs=card.min_inputs,

                allowed_inputs=card.max_inputs,

                required_outputs=card.min_outputs,

                allowed_outputs=card.max_outputs,

            )

        # ------------------------------
        # Transitions
        # ------------------------------

        max_tour = max(
            c.tour
            for c in graph.all_cards()
        )

        for tour in range(1, max_tour):

            transition = TransitionState(

                from_tour=tour,

                to_tour=tour + 1,

                sources=[
                    c.id
                    for c in graph.cards_of_tour(tour)
                ],

                targets=[
                    c.id
                    for c in graph.cards_of_tour(tour + 1)
                ],

            )

            self.state.transitions[tour] = transition

        return self.state

    # ------------------------------------------------------

    def solve(self, graph: Graph):

        """
        Point d'entrée du solveur.

        Les prochaines versions viendront
        compléter cette méthode.
        """

        self.prepare(graph)

        return self.state

    # ------------------------------------------------------

    def print_summary(self):

        print()

        print("=" * 50)
        print("SOLVER")
        print("=" * 50)

        print()

        print(
            f"Cartes : {len(self.state.cards)}"
        )

        print(
            f"Transitions : {len(self.state.transitions)}"
        )

        print()

        for transition in self.state.transitions.values():

            print(

                f"T{transition.from_tour}"

                f" -> "

                f"T{transition.to_tour}"

                f" | "

                f"{len(transition.sources)}"

                f" -> "

                f"{len(transition.targets)}"

            )


# ==========================================================


_solver = Solver()


def solve(graph: Graph):

    """
    API publique.

    Les autres modules n'utiliseront
    jamais directement Solver().
    """

    return _solver.solve(graph)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate

    graph = read_excel(
        "../data/oracle_engine.xlsx"
    )

    allocate(graph)

    state = solve(graph)

    _solver.print_summary()