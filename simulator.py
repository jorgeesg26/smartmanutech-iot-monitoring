import random


def calculate_failure_risk(
    temperature: float,
    vibration: float,
    production_speed: float,
    energy_consumption: float,
    error_code: str | None
) -> float:
    risk = 0.0

    risk += min(max((temperature - 60) / 40, 0), 1) * 0.30
    risk += min(max((vibration - 2) / 8, 0), 1) * 0.25
    risk += min(max((100 - production_speed) / 70, 0), 1) * 0.20
    risk += min(max((energy_consumption - 70) / 70, 0), 1) * 0.15

    if error_code:
        risk += 0.20

    return min(risk, 1.0)


def generate_sensor_data(machine_id: str, timestamp: str) -> dict:
    base_temp = random.uniform(60, 80)
    base_vibration = random.uniform(2, 6)
    base_speed = random.uniform(50, 100)
    base_energy = random.uniform(70, 110)

    anomaly_chance = random.random()
    error_code = None

    if anomaly_chance < 0.10:
        base_temp += random.uniform(8, 20)
    if anomaly_chance < 0.08:
        base_vibration += random.uniform(2, 4)
    if anomaly_chance < 0.07:
        base_speed -= random.uniform(15, 30)
    if anomaly_chance < 0.06:
        base_energy += random.uniform(15, 25)
    if anomaly_chance < 0.05:
        error_code = random.choice(["E101", "E202", "E303", "E500"])

    failure_risk = calculate_failure_risk(
        temperature=base_temp,
        vibration=base_vibration,
        production_speed=base_speed,
        energy_consumption=base_energy,
        error_code=error_code
    )

    return {
        "machine_id": machine_id,
        "timestamp": timestamp,
        "temperature": round(base_temp, 2),
        "vibration": round(base_vibration, 2),
        "production_speed": round(base_speed, 2),
        "energy_consumption": round(base_energy, 2),
        "error_code": error_code,
        "failure_risk": round(failure_risk, 2)
    }