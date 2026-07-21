# ==========================================================
# ORACLE GRAPH ENGINE V2
# svg/style.py
# ==========================================================


def svg_style():

    return """
<style>

svg{
background:#f8f8f8;
}

line{
stroke:#8A8A8A;
stroke-width:1.4;
stroke-linecap:round;
opacity:.45;
}

.card{
stroke:#222;
stroke-width:2;
}

.label{
font-family:Arial;
font-size:14px;
font-weight:bold;
text-anchor:middle;
fill:#111;
pointer-events:none;
}

.destin{
fill:#222;
stroke:#FFD54F;
stroke-width:3;
}

.destin_label{
font-family:Arial;
font-size:14px;
font-weight:bold;
text-anchor:middle;
fill:white;
pointer-events:none;
}

</style>
"""