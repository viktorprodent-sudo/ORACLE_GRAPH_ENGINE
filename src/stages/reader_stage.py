from core.interfaces import Stage
from reader import read_excel
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent


class ReaderStage(Stage):

    def execute(self, pipeline):

        excel = BASE_DIR / "data" / "oracle_engine.xlsx"

        pipeline.graph = read_excel(excel)

        print(f"[Reader] {len(pipeline.graph.cards)} cartes chargées.")

        return pipeline