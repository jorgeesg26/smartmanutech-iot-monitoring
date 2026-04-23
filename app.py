from fastapi import FastAPI

from config import MACHINE_IDS
from database import init_db, get_alert_count_data, get_stats_data
from models import SensorRecord, AlertRecord
from services import start_background_simulation, get_data_buffer, get_alerts_buffer

app = FastAPI(
    title="SmartManuTech IoT Monitoring API",
    description="Sistema de monitorización y detección de anomalías para manufactura avanzada",
    version="1.0.0"
)


@app.on_event("startup")
def on_startup():
    init_db()
    start_background_simulation()
    print("Sistema SmartManuTech iniciado correctamente.")


@app.get("/")
def root():
    return {
        "message": "API de SmartManuTech funcionando correctamente",
        "machines": MACHINE_IDS,
        "endpoints": [
            "/machines",
            "/data/latest",
            "/alerts/latest",
            "/alerts/count",
            "/stats"
        ]
    }


@app.get("/machines")
def get_machines():
    return {"machines": MACHINE_IDS}


@app.get("/data/latest", response_model=list[SensorRecord])
def get_latest_data():
    return get_data_buffer()[-20:]


@app.get("/alerts/latest", response_model=list[AlertRecord])
def get_latest_alerts():
    return get_alerts_buffer()[-20:]


@app.get("/alerts/count")
def get_alert_count():
    return get_alert_count_data()


@app.get("/stats")
def get_stats():
    return get_stats_data()