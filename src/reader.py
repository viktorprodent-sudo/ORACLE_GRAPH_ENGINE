from pathlib import Path

from openpyxl import load_workbook

from model import Graph, Card


# ==========================================================
# ORACLE GRAPH ENGINE V2
# reader.py
# ==========================================================


TRUE_VALUES = {
    "1",
    "true",
    "yes",
    "oui",
    "vrai",
}


# ==========================================================


def _to_bool(value) -> bool:

    if value is None:
        return False

    return str(value).strip().lower() in TRUE_VALUES


# ==========================================================


def _parse_tags(value) -> list[str]:

    if value is None:
        return []

    text = str(value).strip()

    if not text:
        return []

    return [

        tag.strip()

        for tag in text.split(",")

        if tag.strip()

    ]


# ==========================================================


def _to_int(value) -> int:

    if value is None:

        return 0

    try:

        return int(value)

    except Exception:

        return 0


# ==========================================================


def read_excel(path: str | Path) -> Graph:

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(path)

    workbook = load_workbook(path, data_only=True)

    if "Cartes" not in workbook.sheetnames:
        raise ValueError("La feuille 'Cartes' est introuvable.")

    sheet = workbook["Cartes"]

    graph = Graph()

    for row in sheet.iter_rows(min_row=2, values_only=True):

        if row[0] is None:
            continue

        card = Card(

            id=int(row[0]),
            tour=int(row[1]),

            ordre=str(row[3] or ""),
            allegeance=str(row[4] or ""),

            poids_consequence=_to_int(row[5]),

            titre=str(row[6] or ""),
            texte=str(row[7] or ""),

            tags=_parse_tags(row[8]),

            destin_eligible=_to_bool(row[9]),

        )

        print(card.id, "|", card.ordre, "|", card.allegeance)

        graph.add_card(card)

    return graph


# ==========================================================


if __name__ == "__main__":

    graph = read_excel("data/oracle_engine.xlsx")

    print("=" * 40)
    print("ORACLE GRAPH ENGINE V2")
    print("=" * 40)

    print(f"Cartes : {len(graph.cards)}")

    print()

    print("Premier tour :")

    for card in graph.first_tour():
        print(card)

    print()

    print("Dernier tour :")

    for card in graph.last_tour():
        print(card)