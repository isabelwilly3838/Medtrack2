from datetime import datetime, time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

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


class Medication(BaseModel):
    name: str = Field(min_length=1)
    times: list[time]


@app.get("/medications")
def list_medications():
    return MEDS


@app.post("/medications", status_code=201)
def add_medication(med: Medication):
    MEDS.append({"name": med.name, "times": med.times})
    return med


@app.delete("/medications/{name}", status_code=204)
def remove_medication(name: str):
    for med in MEDS:
        if med["name"] == name:
            MEDS.remove(med)
            return
    raise HTTPException(status_code=404, detail="Medication not found")


@app.delete("/medications/{name}", status_code=204)
def remove_medication(name: str):
    for med in MEDS:
        if med["name"] == name:
            MEDS.remove(med)
            return
    raise HTTPException(status_code=404, detail="Medication not found")
