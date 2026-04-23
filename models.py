from pydantic import BaseModel


class SensorRecord(BaseModel):
    machine_id: str
    timestamp: str
    temperature: float
    vibration: float
    production_speed: float
    energy_consumption: float
    error_code: str | None
    failure_risk: float


class AlertRecord(BaseModel):
    machine_id: str
    timestamp: str
    alert_type: str
    severity: str
    message: str