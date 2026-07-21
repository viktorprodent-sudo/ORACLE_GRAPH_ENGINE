from core.graph import Graph
from core.solver_state import SolverState
from core.layout_state import LayoutState

from stages.reader_stage import ReaderStage
from stages.allocator_stage import AllocatorStage
from stages.solver_stage import SolverStage
from stages.transition_stage import TransitionStage
from stages.synchronizer_stage import SynchronizerStage
from stages.validator_stage import ValidatorStage
from stages.layout_stage import LayoutStage
from stages.svg_stage import SVGStage
from stages.content_stage import ContentStage
from config import GRAPH_SEED

class Pipeline:

    def __init__(self):

        self.graph = Graph()

        self.solver = SolverState()

        self.layout = LayoutState()

        self.stages = [

            ReaderStage(),

            AllocatorStage(),

            SolverStage(),

            TransitionStage(),

            SynchronizerStage(),

            ValidatorStage(),

            LayoutStage(),

            SVGStage(),

            ContentStage(),

        ]

    def execute(self):

        for stage in self.stages:

            stage.execute(self)

        return self