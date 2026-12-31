"""
Configuracion de ruta de archivos .csv y estado compartido.
"""

from pathlib import Path

WORKING_DIR = Path(__file__).parent.resolve()
CSV_BASE = "Emisiones.csv"
BAUD_RATE = 9600
READ_TIMEOUT = 1

state = {
    "writing_enabled": False,
    "current_csv": None,
    "reading_paused": False
}