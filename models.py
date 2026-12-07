from datetime import datetime

def build_measurement(data):
    design = float(data["design_elevation"])
    measured = float(data["measured_elevation"])
    deviation_in = (measured - design) * 12.0
    tolerance = abs(float(data["tolerance"]))
    return {
        **data,
        "design_elevation": design,
        "measured_elevation": measured,
        "tolerance": tolerance,
        "deviation_in": deviation_in,
        "absolute_deviation_in": abs(deviation_in),
        "status": "WITHIN TOLERANCE" if abs(deviation_in) <= tolerance else "OUT OF TOLERANCE",
        "recorded_at": datetime.now().isoformat(timespec="seconds"),
    }
