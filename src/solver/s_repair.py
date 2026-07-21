from collections import defaultdict

from solver import SolverState


# ==========================================================
# ORACLE GRAPH ENGINE V2
# solver/s_repair.py
# ==========================================================


class SolverRepair:

    """
    Réparation interne du solveur.

    Contrairement au repair.py principal,
    ce module travaille uniquement sur
    SolverState.
    """

    def __init__(self):

        self.repairs = []

        self.modified = False

    # ------------------------------------------------------

    def repair(self, state: SolverState):

        self.repairs.clear()

        self.modified = False

        self.fix_missing_inputs(state)

        self.fix_missing_outputs(state)

        self.fix_over_inputs(state)

        self.fix_over_outputs(state)

        return state

    # ------------------------------------------------------

    def connect(
        self,
        source,
        target,
    ):

        if source.id == target.id:
            return False

        if target.id in source.outputs:
            return False

        if (
            len(source.outputs)
            >= source.allowed_outputs
        ):
            return False

        if (
            len(target.inputs)
            >= target.allowed_inputs
        ):
            return False

        source.outputs.add(target.id)

        target.inputs.add(source.id)

        self.repairs.append(
            f"+ {source.id} -> {target.id}"
        )

        self.modified = True

        return True

    # ------------------------------------------------------

    def disconnect(
        self,
        source,
        target,
    ):

        if target.id not in source.outputs:
            return False

        source.outputs.remove(target.id)

        target.inputs.remove(source.id)

        self.repairs.append(
            f"- {source.id} -> {target.id}"
        )

        self.modified = True

        return True

    # ------------------------------------------------------

    def fix_missing_inputs(
        self,
        state,
    ):

        cards = sorted(
            state.cards.values(),
            key=lambda c: (
                c.tour,
                c.id,
            ),
        )

        for card in cards:

            while (
                len(card.inputs)
                < card.required_inputs
            ):

                candidates = [

                    c

                    for c in state.cards.values()

                    if c.tour == card.tour - 1

                ]

                candidates.sort(

                    key=lambda c: (

                        len(c.outputs),

                        abs(c.id - card.id),

                    )

                )

                repaired = False

                for source in candidates:

                    if self.connect(
                        source,
                        card,
                    ):

                        repaired = True

                        break

                if not repaired:
                    break

    # ------------------------------------------------------

    def fix_missing_outputs(
        self,
        state,
    ):

        cards = sorted(
            state.cards.values(),
            key=lambda c: (
                c.tour,
                c.id,
            ),
        )

        for card in cards:

            while (
                len(card.outputs)
                < card.required_outputs
            ):

                candidates = [

                    c

                    for c in state.cards.values()

                    if c.tour == card.tour + 1

                ]

                candidates.sort(

                    key=lambda c: (

                        len(c.inputs),

                        abs(c.id - card.id),

                    )

                )

                repaired = False

                for target in candidates:

                    if self.connect(
                        card,
                        target,
                    ):

                        repaired = True

                        break

                if not repaired:
                    break

    # ------------------------------------------------------

    def fix_over_inputs(
        self,
        state,
    ):

        for card in state.cards.values():

            while (
                len(card.inputs)
                > card.allowed_inputs
            ):

                source_id = sorted(card.inputs)[-1]

                source = state.cards[source_id]

                self.disconnect(
                    source,
                    card,
                )

    # ------------------------------------------------------

    def fix_over_outputs(
        self,
        state,
    ):

        for card in state.cards.values():

            while (
                len(card.outputs)
                > card.allowed_outputs
            ):

                target_id = sorted(card.outputs)[-1]

                target = state.cards[target_id]

                self.disconnect(
                    card,
                    target,
                )

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)
        print("SOLVER REPAIR")
        print("=" * 50)

        print()

        if not self.repairs:

            print("Aucune réparation")

            return

        for repair in self.repairs:

            print(repair)

        print()

        print(
            f"Réparations : {len(self.repairs)}"
        )


# ==========================================================


_repair = SolverRepair()


def repair(state):

    return _repair.repair(state)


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

    repair(state)

    _repair.report()