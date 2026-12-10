from datetime import time
from app.schedule import doses_due

def test_returns_doses_later_today():
    meds = [{"name": "Metformin", "times": [time(8), time(20)]}]
    assert doses_due(meds, now=time(12)) == [("Metformin", time(20))]
