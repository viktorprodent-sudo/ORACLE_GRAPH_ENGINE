from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from transition.builder import TransitionContext


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/validator.py
# ==========================================================


@dataclass(slots=True)
class ValidationError:

    code: str

    message: str

    source: int | None = None

    target: int | None = None


# ==========================================================


class TransitionValidator:

    """
    Valide une transition.

    Ne modifie jamais le graphe.
    """

    def __init__(self):

        self.errors: List[ValidationError] = []

    # ------------------------------------------------------

    def validate(
        self,
        context: TransitionContext,
    ) -> bool:

        self.errors.clear()

        self.validate_sources(context)

        self.validate_targets(context)

        self.validate_duplicates(context)

        self.validate_self_links(context)

        self.validate_reciprocity(context)

        return len(self.errors) == 0

    # ------------------------------------------------------

    def validate_sources(
        self,
        context,
    ):

        for card in context.sources:

            outputs = len(card.outputs)

            if outputs < card.required_outputs:

                self.error(

                    "SOURCE_MIN_OUTPUT",

                    f"Carte {card.id} : "
                    f"{outputs}/{card.required_outputs} sorties",

                    source=card.id,

                )

            if outputs > card.allowed_outputs:

                self.error(

                    "SOURCE_MAX_OUTPUT",

                    f"Carte {card.id} : "
                    f"{outputs}/{card.allowed_outputs} sorties",

                    source=card.id,

                )

    # ------------------------------------------------------

    def validate_targets(
        self,
        context,
    ):

        for card in context.targets:

            inputs = len(card.inputs)

            if inputs < card.required_inputs:

                self.error(

                    "TARGET_MIN_INPUT",

                    f"Carte {card.id} : "
                    f"{inputs}/{card.required_inputs} entrées",

                    target=card.id,

                )

            if inputs > card.allowed_inputs:

                self.error(

                    "TARGET_MAX_INPUT",

                    f"Carte {card.id} : "
                    f"{inputs}/{card.allowed_inputs} entrées",

                    target=card.id,

                )

    # ------------------------------------------------------

    def validate_duplicates(
        self,
        context,
    ):

        for card in context.sources:

            if len(card.outputs) != len(set(card.outputs)):

                self.error(

                    "DUPLICATE_OUTPUT",

                    f"Carte {card.id}"

                )

        for card in context.targets:

            if len(card.inputs) != len(set(card.inputs)):

                self.error(

                    "DUPLICATE_INPUT",

                    f"Carte {card.id}"

                )

    # ------------------------------------------------------

    def validate_self_links(
        self,
        context,
    ):

        for card in context.sources:

            if card.id in card.outputs:

                self.error(

                    "SELF_LINK",

                    f"Carte {card.id}",

                    source=card.id,

                    target=card.id,

                )

    # ------------------------------------------------------

    def validate_reciprocity(
        self,
        context,
    ):

        targets = {

            c.id: c

            for c in context.targets

        }

        for source in context.sources:

            for target_id in source.outputs:

                if target_id not in targets:

                    self.error(

                        "UNKNOWN_TARGET",

                        f"{target_id}",

                        source=source.id,

                    )

                    continue

                target = targets[target_id]

                if source.id not in target.inputs:

                    self.error(

                        "BROKEN_LINK",

                        f"{source.id}->{target.id}",

                        source=source.id,

                        target=target.id,

                    )

        for target in context.targets:

            for source_id in target.inputs:

                source = next(

                    (

                        c

                        for c in context.sources

                        if c.id == source_id

                    ),

                    None,

                )

                if source is None:

                    self.error(

                        "UNKNOWN_SOURCE",

                        f"{source_id}",

                        target=target.id,

                    )

                    continue

                if target.id not in source.outputs:

                    self.error(

                        "BROKEN_LINK",

                        f"{source.id}->{target.id}",

                        source=source.id,

                        target=target.id,

                    )

    # ------------------------------------------------------

    def error(

        self,

        code,

        message,

        source=None,

        target=None,

    ):

        self.errors.append(

            ValidationError(

                code=code,

                message=message,

                source=source,

                target=target,

            )

        )

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("TRANSITION VALIDATOR")

        print("=" * 50)

        print()

        if not self.errors:

            print("✓ Transition valide")

            return

        print(

            f"{len(self.errors)} erreur(s)"

        )

        print()

        for error in self.errors:

            print(

                f"[{error.code}] "

                f"{error.message}"

            )


# ==========================================================


_validator = TransitionValidator()


def validate(context):

    return _validator.validate(context)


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

    validate(context)

    _validator.report()