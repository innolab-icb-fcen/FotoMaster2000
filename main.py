import threading
import time
from logic.config import state, CSV_BASE
from logic.serial_utils import find_com_port, open_serial, send_command, read_serial_line, reset_buffer
from logic.csv_handler import initialize_csv, append_to_csv
from logic.parser import parse_line


def serial_reader(ser):
    while True:
        line = read_serial_line(ser)
        if line:
            print(">>", line)
            row = parse_line(line)
            if row and state["writing_enabled"] and state["current_csv"]:
                append_to_csv(row)
        time.sleep(0.1)

def is_valid_command(cmd):
    c = cmd.strip().upper()
    valid = {'S','E','P','C','N','K','L','H'}
    if c in valid: return True
    import re
    if re.fullmatch(r'M[1-9]\d*', c) or re.fullmatch(r'R[0-5]', c):
        return True
    if c in ('T1', 'T2'):
        return True
    return False

def print_local_help():
    print("Comandos:")
    print("  i        -> iniciar nuevo CSV para datos")
    print("  p        -> pausar/reanudar lectura y escritura")
    print("  exit     -> salir")
    print("  Otros: enviar comandos Arduino: S, E, P, C, N/K/L, M<num>, R0-5, T1/T2, H")

def main():
    port = find_com_port()
    if not port:
        return
    
    try:
        ser = open_serial(port)
        if not ser:
            return
    except Exception as e:
        print(f"No se pudo abrir puerto {port}: {e}")
        return

    time.sleep(2)
    reset_buffer(ser)
    
    reader_thread = threading.Thread(target=lambda: serial_reader(ser), daemon=True)
    reader_thread.start()
    send_command(ser, 'h')
    
    try:
        print_local_help()
        while True:
            user_input = input("> ").strip()
            if not user_input: continue
            
            low = user_input.lower()
            
            if low == 'exit':
                state["writing_enabled"] = False
                if state["current_csv"]:
                    print(f"Cerrado CSV: {state['current_csv']}")
                    state["current_csv"] = None
                send_command(ser, 'E')
                break
                
            elif low == 'i':
                initialize_csv(CSV_BASE)
                
            elif low == 'p':
                state["reading_paused"] = not state["reading_paused"]
                print(f"Lectura {'pausada' if state['reading_paused'] else 'reanudada'}.")
                send_command(ser, 'P')
                
            elif is_valid_command(user_input):
                cmd_up = user_input.strip().upper()
                if cmd_up in ('S', 'E') and state["writing_enabled"]:
                    print(f"Cerrado CSV: {state['current_csv']}")
                    state["writing_enabled"] = False
                    state["current_csv"] = None
                send_command(ser, cmd_up)
            else:
                print("Comando no válido. Use 'i', 'p', 'exit' o comandos Arduino.")
                
    except KeyboardInterrupt:
        print("\n Interrupción por teclado.")
    finally:
        state["writing_enabled"] = False
        send_command(ser, 'E')
        # Deterioro seguro del hilo
        reader_thread.join(timeout=1)
        ser.close()
        print("Conexión cerrada.")

if __name__ == '__main__':
    main()