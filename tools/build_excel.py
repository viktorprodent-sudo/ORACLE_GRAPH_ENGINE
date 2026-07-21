from openpyxl import Workbook


CARDS_PER_TOUR = [
    3,
    5,
    7,
    9,
    11,
    13,
    14,
    12,
    10,
    12,
]

CONSERVATEUR_ORDERS = [
    "Noblesse",
    "Chevalerie",
    "Clergé",
    "Bourgeoisie",
    "Paysannerie",
    "Plèbe",
]

REFORMATEUR_ORDERS = [
    "Plèbe",
    "Paysannerie",
    "Bourgeoisie",
    "Clergé",
    "Chevalerie",
    "Noblesse",
]


wb = Workbook()

ws = wb.active
ws.title = "Cartes"

ws.append([
    "ID",
    "Tour",
    "Position",
    "Ordre",
    "Allégeance",
    "Poids",
    "Titre",
    "Texte",
    "Tags",
    "Destin éligible",
])

card_id = 1

for tour, count in enumerate(CARDS_PER_TOUR, start=1):

    for position in range(1, count + 1):

        # --------------------------------------------------
        # Allégeance
        # --------------------------------------------------

        if position <= count / 2:
            allegeance = "Conservateur"
        else:
            allegeance = "Réformateur"

        # --------------------------------------------------
        # Ordre
        # --------------------------------------------------

        if allegeance == "Conservateur":

            # Plus on est à gauche, plus on est haut dans la hiérarchie
            index = min(position - 1, len(CONSERVATEUR_ORDERS) - 1)
            ordre = CONSERVATEUR_ORDERS[index]

        else:

            # Plus on est à droite, plus on est bas dans la hiérarchie
            index = min(count - position, len(REFORMATEUR_ORDERS) - 1)
            ordre = REFORMATEUR_ORDERS[index]

        # --------------------------------------------------
        # Écriture
        # --------------------------------------------------

        ws.append([
            card_id,
            tour,
            position,
            ordre,
            allegeance,
            1,
            "",
            "",
            "",
            False,
        ])

        card_id += 1

wb.save("data/oracle_engine.xlsx")

print(f"{card_id - 1} cartes générées.")