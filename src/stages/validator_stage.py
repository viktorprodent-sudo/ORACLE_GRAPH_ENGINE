from core.interfaces import Stage
from validator import Validator


class ValidatorStage(Stage):

    def __init__(self):

        self.validator = Validator()

    def execute(self, pipeline):

        self.validator.validate(
            pipeline.graph
        )

        pipeline.validator = self.validator

        print("[Validator] terminé.")

        return pipeline