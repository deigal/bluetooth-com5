import serial
import time
from datetime import datetime

# === Bluetooth Setup ===
try:
    bt = serial.Serial('COM4', 9600, timeout=1)
    if not bt.is_open:
        print("Error: Failed to open serial port COM4")
        exit(1)
    print("Connected to COM4")
    time.sleep(2)
except serial.SerialException as e:
    print(f"Error: Could not connect to COM4 - {e}")
    exit(1)

# === File Logging Setup ===
log_file = "serial_data_log.txt"
file = open(log_file, 'a')

try:
    while True:
        if bt.in_waiting:
            data = bt.readline().decode().strip()
            #print("Received:", data)

            # Create timestamped blob name
            timestamp = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
            print("Received:", data + " at " + timestamp)
            
            # Write to local file
            file.write(f"{timestamp}: {data}\n")
            file.flush()

        time.sleep(60)  # Wait for next reading (1 minute)
        

except KeyboardInterrupt:
    print("Stopped logging.")
    file.close()
    bt.close() 