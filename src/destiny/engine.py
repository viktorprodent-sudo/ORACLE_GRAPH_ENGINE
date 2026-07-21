from .resolver import DestinyResolver
from .destiny import get_destiny


# ==========================================================
# ORACLE GRAPH ENGINE
# Destiny Engine
# ==========================================================


class DestinyEngine:

    def __init__(self):

        self.resolver = DestinyResolver()

    # ------------------------------------------------------

    def resolve(

        self,

        tour10_card,

        final_choice,

    ):

        destiny_id = self.resolver.resolve(

            tour10_card,

            final_choice,

)

return get_destiny(destiny_id)