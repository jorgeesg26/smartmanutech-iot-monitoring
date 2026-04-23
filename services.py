import threading
import time
from datetime import datetime

from config import MACHINE_IDS, SIMULATION_INTERVAL_SECONDS, MAX_HISTORY_IN_MEMORY
from database import save_sensor_data
from simulator import generate_sensor_data
from alerts import detect_alerts, init_alert_system

data_buffer = []


def get_data_buffer() -> list[dict]:
    return data_buffer


def get_alerts_buffer():
    from alerts import alerts_buffer
    return alerts_buffer


def process_machine_data(machine_id: str) -> None:
    timestamp = datetime.now().isoformat()
    record = generate_sensor_data(machine_id, timestamp)

    data_buffer.append(record)
    if len(data_buffer) > MAX_HISTORY_IN_MEMORY:
        data_buffer.pop(0)

    save_sensor_data(record)
    detect_alerts(record, MAX_HISTORY_IN_MEMORY)

    print(
        f"[{record['timestamp']}] {record['machine_id']} | "
        f"T={record['temperature']}°C | "
        f"Vib={record['vibration']} | "
        f"Speed={record['production_speed']} | "
        f"Energy={record['energy_consumption']} | "
        f"Risk={record['failure_risk']}"
    )


def simulation_loop() -> None:
    while True:
        for machine_id in MACHINE_IDS:
            process_machine_data(machine_id)
        time.sleep(SIMULATION_INTERVAL_SECONDS)


def start_background_simulation() -> None:
    init_alert_system(MACHINE_IDS)
    thread = threading.Thread(target=simulation_loop, daemon=True)
    thread.start()