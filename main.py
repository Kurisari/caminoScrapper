import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://www.leercamino.org/camino_punto_a_punto-capitulo_{cap}_{slug}-punto_{punto}.php"

# Diccionario: número de capítulo → slug que aparece en la URL
chapter_slugs = {
    1: "caracter",
    2: "direccion",
    3: "oracion",
    4: "santa_pureza",
    5: "corazon",
    6: "mortificacion",
    7: "penitencia",
    8: "examen",
    9: "propositos",
    10: "escrupulos",
    11: "presencia_de_dios",
    12: "vida_sobrenatural",
    13: "mas_de_vida_interior",
    14: "tibieza",
    15: "estudio",
    16: "formacion",
    17: "el_plano_de_tu_santidad",
    18: "amor_de_dios",
    19: "caridad",
    20: "los_medios",
    21: "la_virgen",
    22: "la_iglesia",
    23: "santa_misa",
    24: "comunion_de_los_santos",
    25: "devociones",
    26: "fe",
    27: "humildad",
    28: "obediencia",
    29: "pobreza",
    30: "discrecion",
    31: "alegria",
    32: "otras_virtudes",
    33: "tribulaciones",
    34: "lucha_interior",
    35: "postrimerias",
    36: "la_voluntad_de_dios",
    37: "la_gloria_de_dios",
    38: "proselitismo",
    39: "cosas_pequenas",
    40: "tactica",
    41: "infancia_espiritual",
    42: "vida_de_infancia",
    43: "llamamiento",
    44: "el_apostol",
    45: "el_apostolado",
    46: "perseverancia"
}

output_file = "camino_completo.csv"
rows = []
session = requests.Session()

# Diccionario: número de capítulo → primer punto correspondiente
chapter_starts = {
    1: 1,
    2: 56,
    3: 81,
    4: 118,
    5: 146,
    6: 172,
    7: 208,
    8: 235,
    9: 247,
    10: 258,
    11: 265,
    12: 279,
    13: 301,
    14: 325,
    15: 332,
    16: 360,
    17: 387,
    18: 417,
    19: 440,
    20: 470,
    21: 492,
    22: 517,
    23: 528,
    24: 544,
    25: 551,
    26: 575,
    27: 589,
    28: 614,
    29: 630,
    30: 639,
    31: 657,
    32: 667,
    33: 685,
    34: 707,
    35: 734,
    36: 754,
    37: 779,
    38: 790,
    39: 813,
    40: 831,
    41: 852,
    42: 875,
    43: 902,
    44: 929,
    45: 960,
    46: 983
}

for cap, slug in chapter_slugs.items():
    punto = chapter_starts[cap]
    while True:
        url = BASE_URL.format(cap=cap, slug=slug, punto=punto)
        resp = session.get(url)
        resp.encoding = "utf-8"
        if resp.status_code != 200:
            break  # no hay más puntos
        soup = BeautifulSoup(resp.text, "html.parser")
        punto_div = soup.find("div", class_="punto")
        if not punto_div:
            break
        texto = punto_div.get_text(" ", strip=True)
        rows.append([cap, punto, texto])
        print(f"Capítulo {cap}, Punto {punto} extraído.")
        punto += 1
        time.sleep(0.3)  # para no saturar el servidor

# Guardar todo en CSV
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Capitulo", "Punto", "Texto"])
    writer.writerows(rows)

print(f"Exportado a {output_file} con {len(rows)} puntos.")