import sqlite3
from config import DB_NAME


def init_db() -> None:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            temperature REAL NOT NULL,
            vibration REAL NOT NULL,
            production_speed REAL NOT NULL,
            energy_consumption REAL NOT NULL,
            error_code TEXT,
            failure_risk REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            alert_type TEXT NOT NULL,
            severity TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_sensor_data(record: dict) -> None:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO sensor_data (
            machine_id, timestamp, temperature, vibration,
            production_speed, energy_consumption, error_code, failure_risk
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record["machine_id"],
        record["timestamp"],
        record["temperature"],
        record["vibration"],
        record["production_speed"],
        record["energy_consumption"],
        record["error_code"],
        record["failure_risk"]
    ))

    conn.commit()
    conn.close()


def save_alert(alert: dict) -> None:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO alerts (
            machine_id, timestamp, alert_type, severity, message
        ) VALUES (?, ?, ?, ?, ?)
    """, (
        alert["machine_id"],
        alert["timestamp"],
        alert["alert_type"],
        alert["severity"],
        alert["message"]
    ))

    conn.commit()
    conn.close()


def get_alert_count_data() -> dict:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM alerts")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT alert_type, COUNT(*)
        FROM alerts
        GROUP BY alert_type
        ORDER BY COUNT(*) DESC
    """)
    by_type = [{"alert_type": row[0], "count": row[1]} for row in cursor.fetchall()]

    conn.close()

    return {
        "total_alerts": total,
        "alerts_by_type": by_type
    }


def get_stats_data() -> dict:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            AVG(temperature),
            AVG(vibration),
            AVG(production_speed),
            AVG(energy_consumption),
            AVG(failure_risk)
        FROM sensor_data
    """)
    row = cursor.fetchone()

    conn.close()

    if not row or row[0] is None:
        return {"message": "Todavía no hay datos suficientes"}

    return {
        "average_temperature": round(row[0], 2),
        "average_vibration": round(row[1], 2),
        "average_production_speed": round(row[2], 2),
        "average_energy_consumption": round(row[3], 2),
        "average_failure_risk": round(row[4], 2)
    }