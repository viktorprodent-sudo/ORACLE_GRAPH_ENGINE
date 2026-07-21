from core.interfaces import Stage

from layout import Layout


class LayoutStage(Stage):

    def __init__(self):

        self.layout = Layout()

    def execute(self, pipeline):

        pipeline.layout = self.layout.compute(
            pipeline.graph
        )

        print("[Layout] terminé.")

        return pipeline