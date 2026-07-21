from __future__ import annotations

from dataclasses import dataclass
from typing import List
import random

from config import GRAPH_SEED

from transition.builder import TransitionContext
from solver.solver import SolverCard
from config import (
    ALLEGEANCE_WEIGHT,
    ORDER_WEIGHT,
    GEOMETRY_FACTOR,
    POLITICS_FACTOR,
    ID_DISTANCE_WEIGHT,
)

ORDER_INDEX = {
    "Noblesse": 0,
    "Chevalerie": 1,
    "Clergé": 2,
    "Bourgeoisie": 3,
    "Paysannerie": 4,
    "Plèbe": 5,
}

_rng = random.Random(GRAPH_SEED)


# ==========================================================
# ORACLE GRAPH ENGINE V2
# transition/selector.py
# ==========================================================


@dataclass(slots=True)
class Candidate:

    source: SolverCard

    target: SolverCard

    score: float


# ==========================================================


class TransitionSelector:

    """
    Sélectionne le meilleur candidat
    sans créer de connexion.
    """

    def __init__(self):

        self.last_candidates: List[Candidate] = []

    # ------------------------------------------------------

    def select_target(

        self,

        source: SolverCard,

        context: TransitionContext,

    ):

        candidates = []

        for target in context.targets:

            score = self.compute_score(

                source,

                target,

                context,

            )

            if score is None:
                continue

            candidates.append(

                Candidate(

                    source,

                    target,

                    score,

                )

            )

        candidates.sort(

            key=lambda c: (

                c.score,

                c.target.id,

            )

        )

        # --------------------------------------------------
        # DEBUG
        # --------------------------------------------------

        if source.tour == 2:

            print()
            print("=" * 50)
            print(f"SOURCE {source.id}")
            print("=" * 50)

            for candidate in candidates:

                print(
                    f"Cible {candidate.target.id:02d}"
                    f" | score={candidate.score:6.1f}"
                    f" | inputs={len(candidate.target.inputs)}/{candidate.target.required_inputs}"
                    f" | outputs source={len(source.outputs)}/{source.required_outputs}"
                )

            if candidates:

                print()
                print(f"CHOIX -> {candidates[0].target.id}")

        # --------------------------------------------------

        self.last_candidates = candidates

        if not candidates:
            return None

        same, other = self.split_candidates(
            source,
            candidates,
        )

        choose_same = _rng.random() < context.polarization

        preferred = same if choose_same else other
        fallback = other if choose_same else same

        if preferred:
            self.last_candidates = preferred
            return preferred[0].target

        if fallback:
            self.last_candidates = fallback
            return fallback[0].target

        return None


        # ------------------------------------------------------

    def order_distance(self, source, target):

        return abs(
            ORDER_INDEX[source.ordre]
            -
            ORDER_INDEX[target.ordre]
        )

    # ------------------------------------------------------

    def political_score(self, source, target):

        score = 0

        # ---------
        # Allégeance
        # ---------

        if source.allegeance == target.allegeance:

            score += ALLEGEANCE_WEIGHT[source.tour]

        # ---------
        # Ordre
        # ---------

        distance = self.order_distance(

            source,

            target,

        )

        score += (

            5 - distance

        ) * ORDER_WEIGHT[source.tour]

        return score

    # ------------------------------------------------------

        
    def candidate_filter(
        self,
        source: SolverCard,
        target: SolverCard,
    ) -> bool:

        return True

    def split_candidates(
        self,
        source: SolverCard,
        candidates: list[Candidate],
    ):

        same = []
        other = []

        for candidate in candidates:

            if candidate.target.allegeance == source.allegeance:
                same.append(candidate)
            else:
                other.append(candidate)

        return same, other    

    def compute_score(

        self,

        source: SolverCard,

        target: SolverCard,

        context: TransitionContext,

    ):

        # déjà connecté

        if target.id in source.outputs:
            return None

        # capacité sortie

        if len(source.outputs) >= source.allowed_outputs:
            return None

        # capacité entrée

        if len(target.inputs) >= target.allowed_inputs:
            return None

        if not self.candidate_filter(source, target):
            return None    

        geometry_score = 0.0

        # priorité aux cartes avec peu d'entrées
        geometry_score += len(target.inputs) * 100

        # priorité aux cartes avec peu de sorties
        geometry_score += len(source.outputs) * 25

        # proximité des identifiants
        geometry_score += (
            abs(source.id - target.id)
            * ID_DISTANCE_WEIGHT[source.tour]
        )

        # bonus si la carte n'a encore aucune entrée
        if len(target.inputs) == 0:
            geometry_score -= 40

        # bonus si la carte n'a encore aucune sortie
        if len(source.outputs) == 0:
            geometry_score -= 20

        political_score = self.political_score(

            source,

            target,

        )

        score = (
            geometry_score * GEOMETRY_FACTOR
            -
            political_score * POLITICS_FACTOR
        )

        return score
      

    # ------------------------------------------------------

    def rank_targets(

        self,

        source,

        context,

    ):

        self.select_target(

            source,

            context,

        )

        return [

            candidate.target

            for candidate

            in self.last_candidates

        ]

    # ------------------------------------------------------

    def report(self):

        print()

        print("=" * 50)

        print("TRANSITION SELECTOR")

        print("=" * 50)

        print()

        if not self.last_candidates:

            print("Aucun candidat")

            return

        for candidate in self.last_candidates:

            print(

                f"{candidate.source.id}"

                f" -> "

                f"{candidate.target.id}"

                f" | "

                f"{candidate.score:.2f}"

            )


# ==========================================================


_selector = TransitionSelector()


def select_target(

    source,

    context,

):

    return _selector.select_target(

        source,

        context,

    )


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    from allocator import allocate as graph_allocate

    from solver import solve

    from allocation import allocate

    from builder import build

    graph = read_excel(

        "../data/oracle_engine.xlsx"

    )

    graph_allocate(graph)

    state = solve(graph)

    allocate(state)

    contexts = build(state)

    context = contexts[1]

    source = context.sources[0]

    target = select_target(

        source,

        context,

    )

    print()

    print(

        f"Carte sélectionnée : "

        f"{target.id}"

    )

    print()

    _selector.report()