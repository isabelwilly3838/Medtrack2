from datetime import datetime, time

from fastapi import FastAPI

from app.schedule import doses_due

app = FastAPI(title="MedTrack")

# Demo data only: never real patient data
MEDS = [
    {"name": "Metformin", "times": [time(8), time(20)]},
    {"name": "Insulin", "times": [time(14)]},
]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/doses/due")
def due():
    now = datetime.now().time()
    return [{"name": n, "time": t.strftime("%H:%M")} for n, t in doses_due(MEDS, now)]
