from core.interfaces import Stage

from solver.solver import solve


class SolverStage(Stage):

    def execute(self, pipeline):

        pipeline.solver = solve(
            pipeline.graph
        )

        print("[Solver] résolution terminée.")

        return pipeline