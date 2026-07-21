from pathlib import Path

from openpyxl import load_workbook


# ==========================================================
# ORACLE GRAPH ENGINE V2
# editor_exporter.py
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent.parent

EXCEL_PATH = (
    BASE_DIR
    / "data"
    / "oracle_engine.xlsx"
)


HEADERS = [
    "ID",
    "Tour",
    "Ordre",
    "Allégeance",
    "Étoile",

    "Cartes précédentes",
    "Vision précédente",

    "Vision",

    "Cartes suivantes",
    "Vision suivante",
]

# ==========================================================


def export_editor(graph):

    wb = load_workbook(EXCEL_PATH)

    # ------------------------------------------------------
    # Création des feuilles manquantes
    # ------------------------------------------------------

    for sheet in (
        "Accueil",
        "Écriture",
        "Éclipses",
        "Destins",
    ):

        if sheet not in wb.sheetnames:

            wb.create_sheet(sheet)

    # ------------------------------------------------------
    # ÉCRITURE
    # ------------------------------------------------------

    if "Écriture" in wb.sheetnames:

        del wb["Écriture"]

    ws = wb.create_sheet("Écriture")

    print("[Editor] Création de la feuille Écriture")

    

    ws.append(HEADERS)

    # ------------------------------------------------------
    # Formules de secours Google Sheets
    # ------------------------------------------------------

    ws["L2"] = "Si erreur colonne G : copier M2, coller en G2 puis dérouler."
    ws["M2"] = """=SI(
F2="";
"";
TEXTJOIN(
CAR(10)&"══════════════════════"&CAR(10);
VRAI;
MAP(
SPLIT(F2;";");
LAMBDA(id;
LET(
vision;RECHERCHEX(id;$A:$A;$H:$H;"");
tour;RECHERCHEX(id;$A:$A;$B:$B;"");
SI(
vision="";
"";
"◆ Carte "&id&" • Tour "&tour&CAR(10)&CAR(10)&vision
))))))"""

    ws["L3"] = "Si erreur colonne J : copier M3, coller en J2 puis dérouler."
    ws["M3"] = """=SI(
I2="";
"";
TEXTJOIN(
CAR(10)&"══════════════════════"&CAR(10);
VRAI;
MAP(
SPLIT(I2;";");
LAMBDA(id;
LET(
vision;RECHERCHEX(id;$A:$A;$H:$H;"");
tour;RECHERCHEX(id;$A:$A;$B:$B;"");
SI(
vision="";
"";
"◆ Carte "&id&" • Tour "&tour&CAR(10)&CAR(10)&vision
))))))"""

    print("[Editor] En-têtes écrits")

    content = wb["Contenu"]

    print("[Editor] Contenu max_row =", content.max_row)
    
    excel_row = 2

    for row in content.iter_rows(min_row=2, values_only=True):

        ws.cell(excel_row, 1).value = row[0]
        ws.cell(excel_row, 2).value = row[1]
        ws.cell(excel_row, 3).value = row[3]
        ws.cell(excel_row, 4).value = row[4]
        ws.cell(excel_row, 5).value = row[5]
        ws.cell(excel_row, 6).value = row[6]
        ws.cell(excel_row, 8).value = ""
        ws.cell(excel_row, 9).value = row[8]
        previous_formula = f'''=IF(F{excel_row}="";"";TEXTJOIN(CHAR(10)&"══════════════════════"&CHAR(10);TRUE;MAP(SPLIT(F{excel_row};";");LAMBDA(id;LET(v;RECHERCHEX(id;$A:$A;$H:$H;"");t;RECHERCHEX(id;$A:$A;$B:$B;"");IF(v="";"";"◆ Carte "&id&" • Tour "&t&CHAR(10)&CHAR(10)&v))))))'''

        next_formula = previous_formula.replace(
            f"F{excel_row}",
            f"I{excel_row}"
        )

        ws.cell(excel_row, 7).value = previous_formula
        ws.cell(excel_row, 10).value = next_formula

        # Les formules viendront ici

        excel_row += 1

    print("[Editor] Cartes copiées =", ws.max_row - 1) 

    from openpyxl.styles import Alignment

    for column in ("F", "G", "H", "I", "J"):
        ws.column_dimensions[column].width = 55

    ws.column_dimensions["L"].width = 55
    ws.column_dimensions["M"].width = 80

    for r in range(2, ws.max_row + 1):
        ws.row_dimensions[r].height = 70

        for column in ("F", "G", "H", "I", "J"):
            ws[f"{column}{r}"].alignment = Alignment(
                wrap_text=True,
                vertical="top",
            )   

    # ------------------------------------------------------
    # ÉCLIPSES
    # ------------------------------------------------------

    e = wb["Éclipses"]

    if e.max_row == 1:

        e.append([

            "ID",
            "Titre",
            "Effet",

        ])

        for i in range(1, 16):

            e.append([

                i,
                "",
                "",

            ])

    # ------------------------------------------------------
    # DESTINS
    # ------------------------------------------------------

    d = wb["Destins"]

    if d.max_row == 1:

        d.append([

            "ID",
            "Ordre",
            "Allégeance",
            "Titre",
            "Description",
            "Épilogue",

        ])

        DESTINS = [

            ("Conservateur", "Noblesse"),
            ("Conservateur", "Chevalerie"),
            ("Conservateur", "Clergé"),
            ("Conservateur", "Bourgeoisie"),
            ("Conservateur", "Paysannerie"),
            ("Conservateur", "Plèbe"),

            ("Réformateur", "Noblesse"),
            ("Réformateur", "Chevalerie"),
            ("Réformateur", "Clergé"),
            ("Réformateur", "Bourgeoisie"),
            ("Réformateur", "Paysannerie"),
            ("Réformateur", "Plèbe"),

        ]

        for i, (allegeance, ordre) in enumerate(DESTINS, start=1):

            d.append([

                i,
                ordre,
                allegeance,
                "",
                "",
                "",

            ])

    # ------------------------------------------------------
    # ACCUEIL
    # ------------------------------------------------------

    a = wb["Accueil"]

    if a["A1"].value is None:

        a["A1"] = "ORACLE - ESPACE D'ÉCRITURE"

        a["A3"] = "Ne remplissez que la colonne 'Vision'."

        a["A4"] = (
            "Les colonnes 'Vision précédente' et "
            "'Vision suivante' seront alimentées "
            "automatiquement."
        )

    print(f"[Editor] Lignes écrites : {ws.max_row}")
    
    wb.save(EXCEL_PATH)