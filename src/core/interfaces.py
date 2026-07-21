from abc import ABC, abstractmethod


class Stage(ABC):

    @abstractmethod
    def execute(self, pipeline):
        pass