from core.interfaces import Stage

from transition.transition import build_transition


class TransitionStage(Stage):

    def execute(self, pipeline):

        build_transition(
            pipeline.solver
        )

        print("[Transition] terminé.")

        return pipeline