from datetime import datetime, timedelta

from config import (
    TEMPERATURE_ALERT,
    VIBRATION_ALERT,
    ENERGY_ALERT,
    LOW_SPEED_ALERT,
    CRITICAL_ERROR_REPEAT,
    FAILURE_RISK_ALERT,
)
from database import save_alert

alerts_buffer = []
machine_error_history = {}


def init_alert_system(machine_ids: list[str]) -> None:
    global machine_error_history
    machine_error_history = {machine_id: [] for machine_id in machine_ids}


def create_alert(machine_id: str, alert_type: str, severity: str, message: str, max_history: int) -> dict:
    alert = {
        "machine_id": machine_id,
        "timestamp": datetime.now().isoformat(),
        "alert_type": alert_type,
        "severity": severity,
        "message": message
    }

    alerts_buffer.append(alert)
    if len(alerts_buffer) > max_history:
        alerts_buffer.pop(0)

    save_alert(alert)
    return alert


def detect_alerts(record: dict, max_history: int) -> list[dict]:
    generated_alerts = []
    machine_id = record["machine_id"]

    if record["temperature"] > TEMPERATURE_ALERT:
        generated_alerts.append(create_alert(
            machine_id,
            "HIGH_TEMPERATURE",
            "high",
            f"Temperatura crítica detectada: {record['temperature']} °C",
            max_history
        ))

    if record["vibration"] > VIBRATION_ALERT:
        generated_alerts.append(create_alert(
            machine_id,
            "ABNORMAL_VIBRATION",
            "high",
            f"Vibración fuera de rango: {record['vibration']} mm/s",
            max_history
        ))

    if record["energy_consumption"] > ENERGY_ALERT:
        generated_alerts.append(create_alert(
            machine_id,
            "HIGH_ENERGY_CONSUMPTION",
            "medium",
            f"Consumo energético elevado: {record['energy_consumption']} kWh",
            max_history
        ))

    if record["production_speed"] < LOW_SPEED_ALERT:
        generated_alerts.append(create_alert(
            machine_id,
            "LOW_PRODUCTION_SPEED",
            "medium",
            f"Velocidad de producción baja: {record['production_speed']} unidades/hora",
            max_history
        ))

    if record["error_code"]:
        machine_error_history[machine_id].append(datetime.now())

        last_10_minutes = datetime.now() - timedelta(minutes=10)
        machine_error_history[machine_id] = [
            ts for ts in machine_error_history[machine_id] if ts > last_10_minutes
        ]

        if len(machine_error_history[machine_id]) >= CRITICAL_ERROR_REPEAT:
            generated_alerts.append(create_alert(
                machine_id,
                "REPEATED_CRITICAL_ERRORS",
                "high",
                f"Se han detectado {len(machine_error_history[machine_id])} errores críticos en menos de 10 minutos",
                max_history
            ))

        generated_alerts.append(create_alert(
            machine_id,
            "ERROR_CODE_DETECTED",
            "medium",
            f"Código de error detectado: {record['error_code']}",
            max_history
        ))

    if record["failure_risk"] >= FAILURE_RISK_ALERT:
        generated_alerts.append(create_alert(
            machine_id,
            "PREDICTED_FAILURE",
            "critical",
            f"Riesgo alto de fallo inminente: {record['failure_risk'] * 100:.0f}%",
            max_history
        ))

    return generated_alerts