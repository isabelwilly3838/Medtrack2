from datetime import time

from app.schedule import doses_due


def test_returns_doses_later_today():
    meds = [{"name": "Metformin", "times": [time(8), time(20)]}]
    assert doses_due(meds, now=time(12)) == [("Metformin", time(20))]


def test_doses_are_sorted_by_time():
    meds = [
        {"name": "Aspirin", "times": [time(21)]},
        {"name": "Insulin", "times": [time(14)]},
    ]
    assert doses_due(meds, now=time(12)) == [
        ("Insulin", time(14)),
        ("Aspirin", time(21)),
    ]
