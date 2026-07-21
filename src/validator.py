from model import (
    Graph,
    FIRST_TOUR,
    LAST_TOUR,
)


# ==========================================================
# ORACLE GRAPH ENGINE V2
# validator.py
# ==========================================================


class ValidationError:

    def __init__(self, card_id, message):

        self.card_id = card_id
        self.message = message

    def __str__(self):

        return f"[Carte {self.card_id}] {self.message}"


# ==========================================================


class Validator:

    def __init__(self):

        self.errors = []

    # ------------------------------------------------------

    def add(self, card, message):

        self.errors.append(

            ValidationError(
                card.id,
                message
            )

        )

    # ------------------------------------------------------

    def validate_inputs(self, graph):

        for card in graph.all_cards():

            if card.input_count() < card.min_inputs:

                self.add(
                    card,
                    f"Entrées insuffisantes ({card.input_count()}/{card.min_inputs})"
                )

            if card.input_count() > card.max_inputs:

                self.add(
                    card,
                    f"Trop d'entrées ({card.input_count()}/{card.max_inputs})"
                )

    # ------------------------------------------------------

    def validate_outputs(self, graph):

        for card in graph.all_cards():

            if card.output_count() < card.min_outputs:

                self.add(
                    card,
                    f"Sorties insuffisantes ({card.output_count()}/{card.min_outputs})"
                )

            if card.output_count() > card.max_outputs:

                self.add(
                    card,
                    f"Trop de sorties ({card.output_count()}/{card.max_outputs})"
                )

    # ------------------------------------------------------

    def validate_self_links(self, graph):

        for card in graph.all_cards():

            if card.id in card.outputs:

                self.add(
                    card,
                    "Connexion vers elle-même"
                )

    # ------------------------------------------------------

    def validate_duplicates(self, graph):

        for card in graph.all_cards():

            if len(card.outputs) != len(set(card.outputs)):

                self.add(
                    card,
                    "Sorties dupliquées"
                )

            if len(card.inputs) != len(set(card.inputs)):

                self.add(
                    card,
                    "Entrées dupliquées"
                )

    # ------------------------------------------------------

    def validate_tours(self, graph):

        for card in graph.all_cards():

            for target_id in card.outputs:

                target = graph.get_card(target_id)

                if target.tour != card.tour + 1:

                    self.add(
                        card,
                        f"Connexion illégale vers le tour {target.tour}"
                    )

    # ------------------------------------------------------

    def validate_reciprocity(self, graph):

        for card in graph.all_cards():

            for target_id in card.outputs:

                target = graph.get_card(target_id)

                if card.id not in target.inputs:

                    self.add(
                        card,
                        f"La carte {target.id} ne référence pas cette entrée"
                    )

        for card in graph.all_cards():

            for source_id in card.inputs:

                source = graph.get_card(source_id)

                if card.id not in source.outputs:

                    self.add(
                        card,
                        f"La carte {source.id} ne référence pas cette sortie"
                    )

    # ------------------------------------------------------

    def validate(self, graph: Graph):

        self.errors.clear()

        self.validate_inputs(graph)

        self.validate_outputs(graph)

        self.validate_self_links(graph)

        self.validate_duplicates(graph)

        self.validate_tours(graph)

        self.validate_reciprocity(graph)

        return len(self.errors) == 0

    # ------------------------------------------------------

    def print_report(self):

        print()

        print("=" * 50)
        print("VALIDATOR")
        print("=" * 50)

        if not self.errors:

            print()
            print("✓ Graphe valide")
            return

        print()
        print(f"{len(self.errors)} erreur(s)")
        print()

        for error in self.errors:

            print(error)


# ==========================================================