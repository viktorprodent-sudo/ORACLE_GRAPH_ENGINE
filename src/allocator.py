from model import Graph


# ==========================================================
# ORACLE GRAPH ENGINE V2
# allocator.py
# ==========================================================


def allocate(graph: Graph) -> Graph:
    """
    Les contraintes sont directement définies
    par les propriétés de Card.

    Aucune allocation n'est nécessaire.
    """

    return graph


# ==========================================================


def print_summary(graph: Graph):

    print()
    print("=" * 45)
    print("ALLOCATOR")
    print("=" * 45)

    for card in graph.all_cards():

        print(

            f"Carte {card.id:02d}"

            f" | In {card.min_inputs}-{card.max_inputs}"

            f" | Out {card.min_outputs}-{card.max_outputs}"

        )


# ==========================================================


if __name__ == "__main__":

    from reader import read_excel

    graph = read_excel("../data/oracle_engine.xlsx")

    allocate(graph)

    print_summary(graph)