from .final_choice import FinalChoice
from .families import get_family
from .final_choice import FinalChoice
from .families import opposite_family


# ==========================================================
# ORACLE GRAPH ENGINE
# Destiny Resolver
# ==========================================================


class DestinyResolver:

    def resolve(

        self,

        family_id: int,

        final_choice: FinalChoice,

):

        family = get_family(family_id)

        if final_choice == FinalChoice.CONFIRM:

            return int(family.destiny_center)

        if final_choice == FinalChoice.RADICALIZE:

            return int(family.destiny_right)

        if final_choice == FinalChoice.REBEL:

            if family.unstable:

                family = get_family(

                    opposite_family(family.id)

                )

                return int(family.destiny_left)

            return int(family.destiny_center)

        raise ValueError(final_choice) 