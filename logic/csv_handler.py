"""
Creacion y gestion de archivos de salida en formato .csv.
"""

import csv
from .config import WORKING_DIR, state

def initialize_csv(filename_base: str) -> str:
    base_path = WORKING_DIR / filename_base
    if filename_base.lower().endswith(".csv"):
        pass
    else:
        base_path = base_path.with_suffix(".csv")

    current = base_path
    counter = 1
    while current.exists():
        current = base_path.with_stem(f"{base_path.stem}_{counter}")
    
    with open(current, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Indice_lectura', 'Tiempo', 'lux_corregido', 'promedio_movil', 'filtro'])
    
    state["current_csv"] = str(current)
    state["writing_enabled"] = True
    print(f"CSV creado: {current.name}")
    return str(current)

def append_to_csv(row):
    if not state["writing_enabled"] or not state["current_csv"]:
        return False
    try:
        with open(state["current_csv"], mode="a", newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(row)
        return True
    except Exception as e:
        print(f"Error al escribir en CSV: {e}")
        return False
