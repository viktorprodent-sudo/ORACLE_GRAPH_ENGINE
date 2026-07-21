from pathlib import Path

from core.interfaces import Stage
from svg import SVGRenderer


BASE_DIR = Path(__file__).resolve().parent.parent.parent


class SVGStage(Stage):

    def __init__(self):

        self.renderer = SVGRenderer()

    def execute(self, pipeline):

        output = (
            BASE_DIR
            / "output"
            / "oracle_graph.svg"
        )

        self.renderer.render(
            pipeline.graph,
            output,
        )

        print("[SVG] export terminé.")

        return pipeline