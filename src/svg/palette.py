# ==========================================================
# ORACLE GRAPH ENGINE V2
# svg/palette.py
# ==========================================================

ORDER_COLORS = {

    "Noblesse": "#7B3FA1",
    "Chevalerie": "#C0392B",
    "Bourgeoisie": "#D4AC0D",
    "Clergé": "#2E86C1",
    "Paysannerie": "#239B56",
    "Plèbe": "#7F8C8D",

}


def _ordre(obj):

    # Cas Card
    if hasattr(obj, "famille"):

        return obj.famille.split("·")[-1].strip()

    # Cas Destiny
    if hasattr(obj, "ordre"):

        return obj.ordre

    return None


def order_color(obj):

    ordre = _ordre(obj)

    return ORDER_COLORS.get(

        ordre,

        "#FFFFFF",

    )


def is_conservateur(obj):

    # Cas Card
    if hasattr(obj, "famille"):

        return obj.famille.startswith(

            "Conservateur"

        )

    # Cas Destiny
    if hasattr(obj, "allegeance"):

        return obj.allegeance == "Conservateur"

    return False