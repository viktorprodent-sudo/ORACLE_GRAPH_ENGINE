from model import Graph
from solver.solver import SolverState


# ==========================================================
# ORACLE GRAPH ENGINE V2
# synchronizer.py
# ==========================================================


def synchronize(
    graph: Graph,
    state: SolverState,
):

    """
    Recopie les liens du SolverState
    vers le Graph.
    """

    # remise à zéro

    for card in graph.all_cards():

        card.inputs.clear()
        card.outputs.clear()

    # copie

    for solver_card in state.cards.values():

        graph_card = graph.get_card(
            solver_card.id
        )

        graph_card.inputs.update(
            solver_card.inputs
        )

        graph_card.outputs.update(
            solver_card.outputs
        )

    return graph