from __future__ import annotations

from transition.builder import TransitionContext
from transition.selector import select_target


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/linker.py
# ==========================================================


class TransitionLinker:
    """
    Seul module autorisé à modifier
    les entrées et sorties.
    """

    def __init__(self):

        self.links_created = 0
        self.links_removed = 0
        self.links_swapped = 0

    # ------------------------------------------------------

    def build(self, context: TransitionContext):

        self.links_created = 0

        # ------------------------------
        # Phase 1
        # Garantir les entrées minimales
        # ------------------------------

        changed = True

        while changed:

            changed = False

            targets = sorted(

                context.targets,

                key=lambda c: (

                    len(c.inputs),

                    c.id,

                )

            )

            for target in targets:

                while (

                    len(target.inputs)

                    <

                    target.required_inputs

                ):

                    source = self.find_source(

                        target,

                        context,

                    )

                    if source is None:

                        break

                    self.connect(

                        source,

                        target,

                    )

                    changed = True

        # ------------------------------
        # Phase 2
        # Garantir les sorties minimales
        # ------------------------------

        for source in context.sources:

            while (

                len(source.outputs)

                <

                source.required_outputs

            ):

                target = select_target(

                    source,

                    context,

                )

                if target is None:

                    break

                self.connect(

                    source,

                    target,

                )

        return context

    # ------------------------------------------------------

    def find_source(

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

            if (

                len(source.outputs)

                >=

                source.allowed_outputs

            ):

                continue

            if target.id in source.outputs:

                continue

            return source

        return None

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

            >=

            source.allowed_outputs

        ):

            return False

        if (

            len(target.inputs)

            >=

            target.allowed_inputs

        ):

            return False

        source.outputs.add(

            target.id

        )

        target.inputs.add(

            source.id

        )

        self.links_created += 1

        return True

    # ------------------------------------------------------

    def disconnect(

        self,

        source,

        target,

    ):

        if target.id not in source.outputs:

            return False

        source.outputs.remove(

            target.id

        )

        target.inputs.remove(

            source.id

        )

        self.links_removed += 1

        return True

    # ------------------------------------------------------

    def swap(

        self,

        source_a,

        target_a,

        source_b,

        target_b,

    ):

        if not self.disconnect(

            source_a,

            target_a,

        ):

            return False

        if not self.disconnect(

            source_b,

            target_b,

        ):

            return False

        self.connect(

            source_a,

            target_b,

        )

        self.connect(

            source_b,

            target_a,

        )

        self.links_swapped += 1

        return True

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("TRANSITION LINKER")

        print("=" * 50)

        print()

        print(

            f"Connexions : "

            f"{self.links_created}"

        )

        print(

            f"Suppressions : "

            f"{self.links_removed}"

        )

        print(

            f"Échanges : "

            f"{self.links_swapped}"

        )


# ==========================================================


_linker = TransitionLinker()


def build(context):

    return _linker.build(context)


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel
    from allocator import allocate as graph_allocate
    from solver import solve
    from allocation import allocate
    from builder import build as build_context

    graph = read_excel(

        "../data/oracle_engine.xlsx"

    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    contexts = build_context(state)

    context = contexts[1]

    build(context)

    _linker.report()