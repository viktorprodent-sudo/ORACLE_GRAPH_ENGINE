from core.interfaces import Stage

from synchronizer import synchronize


class SynchronizerStage(Stage):

    def execute(self, pipeline):

        solver_total = sum(
            len(card.outputs)
            for card in pipeline.solver.cards.values()
        )

        print(f"[Synchronizer] sorties Solver = {solver_total}")

        synchronize(
            pipeline.graph,
            pipeline.solver,
        )

        graph_total = sum(
            len(card.outputs)
            for card in pipeline.graph.all_cards()
        )

        print(f"[Synchronizer] sorties Graph = {graph_total}")

        print("[Synchronizer] terminé.")

        return pipeline