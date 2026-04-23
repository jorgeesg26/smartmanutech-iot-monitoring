# SmartManuTech - Sistema de monitorización IoT con Python y FastAPI

Este proyecto simula un sistema de monitorización industrial para una empresa ficticia llamada **SmartManuTech**. La idea principal es representar cómo se podrían procesar datos IoT en tiempo real para detectar anomalías en máquinas de producción y facilitar el mantenimiento preventivo.

He desarrollado este proyecto como parte del trabajo de enfoque de la asignatura **Big Data Aplicado** del Curso de Especialización de Inteligencia Artificial y Big Data.

## Objetivo del proyecto

El objetivo es simular un entorno en el que varias máquinas industriales generan datos continuamente, como temperatura, vibración, velocidad de producción, consumo energético y errores. A partir de esos datos, el sistema:

- procesa la información en tiempo real,
- detecta posibles anomalías,
- genera alertas automáticas,
- almacena los datos,
- y los expone mediante una API desarrollada con FastAPI.

## Tecnologías utilizadas

En este proyecto he utilizado las siguientes tecnologías:

- **Python**
- **FastAPI**
- **Uvicorn**
- **SQLite**
- **Pydantic**

## Estructura del proyecto

El código está dividido en varios archivos para que sea más legible y fácil de mantener:

- `app.py` → archivo principal de la API
- `config.py` → configuración general del sistema
- `models.py` → modelos de datos
- `database.py` → gestión de la base de datos
- `simulator.py` → generación de datos simulados
- `alerts.py` → lógica de alertas
- `services.py` → procesamiento de datos en segundo plano

## Funcionamiento del sistema

El sistema simula tres máquinas industriales que generan datos de forma continua. Estos datos se procesan automáticamente y, en función de ciertos umbrales, se generan alertas como:

- temperatura elevada,
- vibración anormal,
- consumo energético alto,
- baja velocidad de producción,
- repetición de errores,
- riesgo de fallo.

Toda esta información se guarda en una base de datos SQLite y puede consultarse desde la API.

## Cómo ejecutar el proyecto

### 1. Instalar dependencias

```bash
pip install fastapi uvicorn pydantic
```
### 2. Ejecutar la aplicación

```bash
python -m uvicorn app:app --reload
```
### 3. Abrir en el navegador

```bash
http://127.0.0.1:8000/docs
```
Desde esta interfaz es posible probar todos los endpoints del sistema de forma sencilla.

---

## Endpoints principales

- `/` → Resumen general del sistema  
- `/machines` → Listado de máquinas  
- `/data/latest` → Últimos datos generados  
- `/alerts/latest` → Últimas alertas generadas  
- `/alerts/count` → Recuento de alertas  
- `/stats` → Estadísticas generales  

---

## Autor

Proyecto realizado por **Jorge Salguero Abad**.
