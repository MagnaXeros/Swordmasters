import csv
import requests
import time
from collections import defaultdict

# ─── CONFIGURACIÓN ────────────────────────────────────────────────
MANABOX_CSV = "manabox_export.csv"

SETS = {
    "fin": "Final Fantasy",
    "fic": "Final Fantasy Commander",
    "fca": "Final Fantasy: Through the Ages",
}

CAMPOS = ["Name","Set code","Set name","Collector number","Foil","Rarity","Quantity",
          "ManaBox ID","Scryfall ID","Purchase price","Misprint","Altered","Condition",
          "Language","Purchase price currency"]

# ─── LEER COLECCIÓN DE MANABOX ────────────────────────────────────
def leer_manabox(path):
    coleccion = defaultdict(int)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            key = (row["Set code"].strip().lower(), row["Collector number"].strip())
            coleccion[key] += int(row["Quantity"])
    return coleccion

# ─── OBTENER CARTAS DE SCRYFALL ───────────────────────────────────
def fetch_set(set_code):
    cartas = []
    url = f"https://api.scryfall.com/cards/search?q=set:{set_code}&unique=prints&order=collector_number"
    while url:
        r = requests.get(url)
        if r.status_code != 200:
            print(f"  Error {set_code}: {r.status_code}")
            break
        data = r.json()
        cartas.extend(data.get("data", []))
        url = data.get("next_page") if data.get("has_more") else None
        time.sleep(0.1)
    return cartas

# ─── ARMAR FILA MANABOX ───────────────────────────────────────────
def hacer_fila(carta, set_code, set_name):
    return {
        "Name":                    carta.get("name", ""),
        "Set code":                set_code.upper(),
        "Set name":                set_name,
        "Collector number":        carta.get("collector_number", ""),
        "Foil":                    "normal",
        "Rarity":                  carta.get("rarity", ""),
        "Quantity":                1,
        "ManaBox ID":              "",
        "Scryfall ID":             carta.get("id", ""),
        "Purchase price":          0,
        "Misprint":                "false",
        "Altered":                 "false",
        "Condition":               "near_mint",
        "Language":                "en",
        "Purchase price currency": "USD",
    }

# ─── MAIN ─────────────────────────────────────────────────────────
def main():
    print("=== Generador de faltantes FF → Manabox format ===\n")
    print(f"Leyendo colección: {MANABOX_CSV}...")
    coleccion = leer_manabox(MANABOX_CSV)
    print(f"  {len(coleccion)} entradas encontradas.\n")

    for set_code, set_name in SETS.items():
        print(f"Consultando Scryfall: {set_code.upper()} ({set_name})...")
        cartas = fetch_set(set_code)
        print(f"  {len(cartas)} cartas en el set.")

        faltantes = [
            hacer_fila(c, set_code, set_name)
            for c in cartas
            if coleccion.get((set_code, c.get("collector_number", "")), 0) == 0
        ]

        output = f"faltantes_{set_code}.csv"
        with open(output, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=CAMPOS)
            w.writeheader()
            w.writerows(faltantes)

        print(f"  {len(faltantes)} faltantes → {output}")

        from collections import Counter
        for rareza, n in sorted(Counter(c["Rarity"] for c in faltantes).items()):
            print(f"    {rareza:<12} {n}")
        print()

    print("✅ ¡Listo! Tres archivos generados.")

if __name__ == "__main__":
    main()