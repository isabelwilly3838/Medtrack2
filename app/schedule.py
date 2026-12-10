def doses_due(meds, now):
    result = []
    for medication in meds:
        for t in medication["times"]:
            if t > now:
                result.append((medication["name"], t))
    return result
