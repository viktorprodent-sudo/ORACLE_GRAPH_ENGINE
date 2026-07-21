from pathlib import Path

from openpyxl import load_workbook


BASE_DIR = Path(__file__).resolve().parent.parent.parent

EXCEL_PATH = (
    BASE_DIR
    / "data"
    / "oracle_engine.xlsx"
)


HEADERS = [

    "ID",
    "Tour",
    "Position",
    "Ordre",
    "Allégeance",
    "Couleur",
    "Visions précédentes",
    "Vision de l'Oracle",
    "Visions suivantes",
    "Tags",
    "Illustration",
    "Notes",

]


# ==========================================================


def star_color(card):

    if card.tour == 10:
        return "Violette"

    return "Blanche"


# ==========================================================


def export_content(graph):

    wb = load_workbook(EXCEL_PATH)

    if "Contenu" in wb.sheetnames:

        del wb["Contenu"]

    ws = wb.create_sheet("Contenu")

    ws.append(HEADERS)

    # ------------------------------------------------------

    positions = {}

    for tour in range(1, 11):

        for position, card in enumerate(

            graph.cards_of_tour(tour),

            start=1,

        ):

            positions[card.id] = position

    # ------------------------------------------------------

    for card in graph.all_cards():

        previous = ";".join(

            str(i)

            for i in sorted(card.inputs)

        )

        following = ";".join(

            str(i)

            for i in sorted(card.outputs)

        )

        ws.append([

            card.id,

            card.tour,

            positions[card.id],

            card.ordre,

            card.allegeance,

            star_color(card),

            previous,

            "",

            following,

            "",

            "",

            "",

        ])

    wb.save(EXCEL_PATH)