"""
Configuracion y control de puertos con placa Arduino.
"""

import serial
import serial.tools.list_ports
from .config import BAUD_RATE, READ_TIMEOUT

def find_com_port():
    """Lista puertos y pide al usuario elegir uno manualmente."""
    print("\n Puertos disponibles:")
    for port in serial.tools.list_ports.comports():
        desc = port.description if port.description else "Sin descripción"
        print(f"{port.device} - {desc}")

    choice = input("\n Seleccione un puerto (ej. COM3): ").strip().upper()

    if any(choice == f"COM{i}" for i in range(1,26)):
        return choice

    print("Formato no valido. Elija COM1, COM2, ..., COM25.")
    return None

def open_serial(port: str) -> bool:
    try:
        ser = serial.Serial(port=port, baudrate=BAUD_RATE, timeout=READ_TIMEOUT)
        return ser
    except Exception as e:
        print(f"Error al abrir puerto {port}: {e}")
        return None

def send_command(serial_conn, command):
    cmd = command.strip().upper()
    if not cmd: return
    try:
        serial_conn.write((cmd + '\n').encode())
        print(f"Enviado: {cmd}")
    except Exception as e:
        print(f"Error al enviar comando: {e}")

def read_serial_line(serial_conn):
    try:
        if serial_conn.in_waiting > 0:
            return serial_conn.readline().decode(errors='ignore').strip()
    except Exception as e:
        print(f"Error lectura serial: {e}")
    return None

def reset_buffer(serial_obj):
    if serial_obj and serial_obj.is_open:
        serial_obj.reset_input_buffer()
