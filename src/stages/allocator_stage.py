from core.interfaces import Stage
from allocator import allocate


class AllocatorStage(Stage):

    def execute(self, pipeline):

        allocate(pipeline.graph)

        print("[Allocator] contraintes calculées.")

        return pipeline