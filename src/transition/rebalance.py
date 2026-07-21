from __future__ import annotations

from transition.builder import TransitionContext
from transition.validator import validate


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/rebalance.py
# ==========================================================


class TransitionRebalance:

    """
    Rééquilibrage local d'une transition.

    Ne travaille jamais en dehors
    de la transition courante.
    """

    def __init__(self):

        self.moves = 0
        self.additions = 0
        self.removals = 0

    # ------------------------------------------------------

    def rebalance(
        self,
        context: TransitionContext,
    ):

        self.moves = 0
        self.additions = 0
        self.removals = 0

        improved = True

        while improved:

            improved = False

            if self.fix_missing_inputs(context):
                improved = True

            if self.fix_missing_outputs(context):
                improved = True

            if self.fix_overloaded_inputs(context):
                improved = True

            if self.fix_overloaded_outputs(context):
                improved = True

        return context

    # ------------------------------------------------------

    def fix_missing_inputs(
        self,
        context,
    ):

        modified = False

        for target in context.targets:

            while len(target.inputs) < target.required_inputs:

                source = self.best_source(
                    target,
                    context,
                )

                if source is None:

                    if not self.move_input(
                        target,
                        context,
                    ):
                        break

                    modified = True
                    continue

                source.outputs.add(target.id)
                target.inputs.add(source.id)

                self.additions += 1
                modified = True

        return modified

    # ------------------------------------------------------

    def fix_missing_outputs(
        self,
        context,
    ):

        modified = False

        for source in context.sources:

            while len(source.outputs) < source.required_outputs:

                target = self.best_target(
                    source,
                    context,
                )

                if target is None:
                    break

                source.outputs.add(target.id)
                target.inputs.add(source.id)

                self.additions += 1
                modified = True

        return modified

    # ------------------------------------------------------

    def fix_overloaded_inputs(
        self,
        context,
    ):

        modified = False

        for target in context.targets:

            while len(target.inputs) > target.allowed_inputs:

                source_id = sorted(target.inputs)[-1]

                source = self.find_source(
                    source_id,
                    context,
                )

                source.outputs.remove(target.id)
                target.inputs.remove(source.id)

                self.removals += 1
                modified = True

        return modified

    # ------------------------------------------------------

    def fix_overloaded_outputs(
        self,
        context,
    ):

        modified = False

        for source in context.sources:

            while len(source.outputs) > source.allowed_outputs:

                target_id = sorted(source.outputs)[-1]

                target = self.find_target(
                    target_id,
                    context,
                )

                source.outputs.remove(target.id)
                target.inputs.remove(source.id)

                self.removals += 1
                modified = True

        return modified

    # ------------------------------------------------------

    def best_source(
        self,
        target,
        context,
    ):

        candidates = sorted(

            context.sources,

            key=lambda c: (

                len(c.outputs),

                c.id,

            )

        )

        for source in candidates:

            if len(source.outputs) >= source.allowed_outputs:
                continue

            if target.id in source.outputs:
                continue

            return source

        return None

    # ------------------------------------------------------

    def move_input(
        self,
        target,
        context,
    ):

        for source in sorted(
            context.sources,
            key=lambda c: c.id,
        ):

            for old_target_id in sorted(source.outputs):

                old_target = self.find_target(
                    old_target_id,
                    context,
                )

                if old_target is None:
                    continue

                if old_target.id == target.id:
                    continue

                if len(old_target.inputs) <= old_target.required_inputs:
                    continue

                source.outputs.remove(old_target.id)
                old_target.inputs.remove(source.id)

                source.outputs.add(target.id)
                target.inputs.add(source.id)

                self.moves += 1

                return True

        return False

    # ------------------------------------------------------

    def best_target(
        self,
        source,
        context,
    ):

        candidates = sorted(

            context.targets,

            key=lambda c: (

                len(c.inputs),

                c.id,

            )

        )

        for target in candidates:

            if len(target.inputs) >= target.allowed_inputs:
                continue

            if target.id in source.outputs:
                continue

            return target

        return None

    # ------------------------------------------------------

    def find_source(
        self,
        source_id,
        context,
    ):

        for source in context.sources:

            if source.id == source_id:
                return source

        return None

    # ------------------------------------------------------

    def find_target(
        self,
        target_id,
        context,
    ):

        for target in context.targets:

            if target.id == target_id:
                return target

        return None

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)
        print("TRANSITION REBALANCE")
        print("=" * 50)

        print()

        print(f"Ajouts      : {self.additions}")
        print(f"Suppressions: {self.removals}")
        print(f"Déplacements: {self.moves}")


# ==========================================================


_rebalance = TransitionRebalance()


def rebalance(context):

    return _rebalance.rebalance(context)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel
    from allocator import allocate as graph_allocate
    from solver import solve
    from allocation import allocate
    from builder import build as build_context
    from linker import build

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

    validate(context)

    _rebalance.report()