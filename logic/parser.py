"""
Estructura y limpia las lecturas provenientes de la placa Arduino.
"""

import re

class DataParser:
    @staticmethod
    def parse_line(line):
        parts = line.split(',')
        if len(parts) != 5:
            return None
        
        try:
            indice = int(parts[0])
        except ValueError:
            return None
            
        tiempo = parts[1]
        if not re.fullmatch(r'\d{2}:\d{2}:\d{2}', tiempo):
            return None
            
        try:
            lux_corr = float(parts[2])
            prom = float(parts[3])
        except ValueError:
            return None
            
        filtro = parts[4]
        if len(filtro) != 1 or not re.fullmatch(r'[A-Z]', filtro):
            return None
            
        return [indice, tiempo, f"{lux_corr:.3f}", f"{prom:.3f}", filtro]

def parse_line(line):
    return DataParser.parse_line(line)
