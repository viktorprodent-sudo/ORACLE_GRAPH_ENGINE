
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Set


# ==========================================================
# ORACLE GRAPH ENGINE V2
# model.py
# ==========================================================


FIRST_TOUR = 1
LAST_TOUR = 10

MIN_OUTPUTS = 2
MAX_OUTPUTS = 3

MIN_INPUTS = 2
MAX_INPUTS = 5

TOUR2_MIN_INPUTS = 1
TOUR2_MAX_INPUTS = 3


# ==========================================================
# CARD
# ==========================================================


@dataclass(slots=True)
class Card:

    id: int
    tour: int

    ordre: str = ""
    allegeance: str = ""

    titre: str = ""
    texte: str = ""

    tags: List[str] = field(default_factory=list)

    poids_consequence: int = 1

    destin_eligible: bool = False

    inputs: Set[int] = field(default_factory=set)
    outputs: Set[int] = field(default_factory=set)

    # ------------------------------------------------------

    @property
    def min_inputs(self) -> int:

        if self.tour == FIRST_TOUR:
            return 0

        if self.tour == 2:
            return TOUR2_MIN_INPUTS

        return MIN_INPUTS

    @property
    def max_inputs(self) -> int:

        if self.tour == FIRST_TOUR:
            return 0

        if self.tour == 2:
            return TOUR2_MAX_INPUTS

        return MAX_INPUTS

    @property
    def min_outputs(self) -> int:

        if self.tour == LAST_TOUR:
            return 0

        return MIN_OUTPUTS

    @property
    def max_outputs(self) -> int:

        if self.tour == LAST_TOUR:
            return 0

        return MAX_OUTPUTS

    # ------------------------------------------------------

    def input_count(self) -> int:
        return len(self.inputs)

    def output_count(self) -> int:
        return len(self.outputs)

    # ------------------------------------------------------

    def is_first_tour(self) -> bool:
        return self.tour == FIRST_TOUR

    def is_last_tour(self) -> bool:
        return self.tour == LAST_TOUR

    # ------------------------------------------------------

    def can_receive(self) -> bool:
        return self.input_count() < self.max_inputs

    def can_emit(self) -> bool:
        return self.output_count() < self.max_outputs

    # ------------------------------------------------------

    def add_input(self, source_id: int) -> bool:

        if source_id == self.id:
            return False

        if not self.can_receive():
            return False

        self.inputs.add(source_id)

        return True

    # ------------------------------------------------------

    def add_output(self, target_id: int) -> bool:

        if target_id == self.id:
            return False

        if not self.can_emit():
            return False

        self.outputs.add(target_id)

        return True
    @property
    def famille(self) -> str:
        return f"{self.allegeance} · {self.ordre}"

# ==========================================================
# TRANSITION
# ==========================================================


@dataclass(slots=True)
class Transition:

    from_tour: int
    to_tour: int

    sources: List[Card] = field(default_factory=list)
    targets: List[Card] = field(default_factory=list)

    def all_sources(self) -> List[Card]:
        return self.sources

    def all_targets(self) -> List[Card]:
        return self.targets


# ==========================================================
# GRAPH
# ==========================================================


@dataclass(slots=True)
class Graph:

    cards: Dict[int, Card] = field(default_factory=dict)

    transitions: Dict[int, Transition] = field(default_factory=dict)

    tour_order: Dict[int, List[int]] = field(default_factory=dict)

    # ------------------------------------------------------

    def add_card(self, card: Card) -> None:

        self.cards[card.id] = card

        if card.tour not in self.tour_order:

            self.tour_order[card.tour] = []

        self.tour_order[card.tour].append(card.id)

    # ------------------------------------------------------

    def get_card(self, card_id: int) -> Card:

        return self.cards[card_id]

    # ------------------------------------------------------

    def all_cards(self) -> List[Card]:

        return sorted(
            self.cards.values(),
            key=lambda c: c.id
        )

    # ------------------------------------------------------

    def cards_of_tour(self, tour: int) -> List[Card]:

        return [

            self.cards[card_id]

            for card_id

            in self.tour_order.get(tour, [])

        ]

    # ------------------------------------------------------

    def first_tour(self) -> List[Card]:

        return self.cards_of_tour(FIRST_TOUR)

    # ------------------------------------------------------

    def last_tour(self) -> List[Card]:

        return self.cards_of_tour(LAST_TOUR)

    # ------------------------------------------------------

    def add_transition(self, transition: Transition) -> None:

        self.transitions[transition.from_tour] = transition

    # ------------------------------------------------------

    def get_transition(self, from_tour: int) -> Transition:

        return self.transitions[from_tour]

    # ------------------------------------------------------

    def all_transitions(self) -> List[Transition]:

        return [

            self.transitions[k]

            for k in sorted(self.transitions)

        ]