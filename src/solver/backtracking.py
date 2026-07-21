from copy import deepcopy

from solver import SolverState


# ==========================================================
# ORACLE GRAPH ENGINE V2
# solver/backtracking.py
# ==========================================================


class BacktrackingEngine:

    """
    Recherche d'une solution valide.

    Ce module n'invente aucune connexion.
    Il revient simplement en arrière lorsqu'une
    branche conduit à une impasse.
    """

    def __init__(self):

        self.snapshots = []

        self.rollback_count = 0

        self.max_depth = 0

    # ------------------------------------------------------

    def push(self, state: SolverState):

        self.snapshots.append(
            deepcopy(state)
        )

        self.max_depth = max(
            self.max_depth,
            len(self.snapshots),
        )

    # ------------------------------------------------------

    def pop(self):

        if not self.snapshots:
            return None

        self.rollback_count += 1

        return self.snapshots.pop()

    # ------------------------------------------------------

    def clear(self):

        self.snapshots.clear()

        self.rollback_count = 0

        self.max_depth = 0

    # ------------------------------------------------------

    def solve(
        self,
        state: SolverState,
        validator,
        transition_engine,
        repair_engine,
    ):

        """
        Pipeline principal du solveur.

        Les futures versions ajouteront
        plusieurs stratégies de recherche.
        """

        self.clear()

        self.push(state)

        transition_engine.build(state)

        repair_engine.repair(state)

        if validator.validate_state(state):

            state.solved = True

            return state

        previous = self.pop()

        if previous is not None:

            state = previous

        return state

    # ------------------------------------------------------

    def statistics(self):

        return {

            "rollback_count":
            self.rollback_count,

            "max_depth":
            self.max_depth,

            "snapshots":
            len(self.snapshots),

        }

    # ------------------------------------------------------

    def print_report(self):

        stats = self.statistics()

        print()

        print("=" * 50)
        print("BACKTRACKING")
        print("=" * 50)

        print()

        print(
            f"Rollbacks : "
            f"{stats['rollback_count']}"
        )

        print(
            f"Profondeur max : "
            f"{stats['max_depth']}"
        )

        print(
            f"Snapshots : "
            f"{stats['snapshots']}"
        )


# ==========================================================


_engine = BacktrackingEngine()


def solve(
    state,
    validator,
    transition_engine,
    repair_engine,
):

    return _engine.solve(

        state,

        validator,

        transition_engine,

        repair_engine,

    )


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import (
        allocate as graph_allocate,
    )

    from solver import solve as prepare

    from allocation import allocate

    from transition import (
        TransitionEngine,
    )

    from s_repair import (
        SolverRepair,
    )

    graph = read_excel(
        "../data/oracle_engine.xlsx"
    )

    graph_allocate(graph)

    state = prepare(graph)

    allocate(state)

    class DummyValidator:

        def validate_state(
            self,
            state,
        ):
            return True

    validator = DummyValidator()

    transition = TransitionEngine()

    repair = SolverRepair()

    solve(

        state,

        validator,

        transition,

        repair,

    )

    _engine.print_report()