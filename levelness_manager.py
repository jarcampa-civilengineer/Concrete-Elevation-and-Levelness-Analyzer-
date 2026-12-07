from models import build_measurement
from storage import load_records, save_records

class LevelnessManager:
    def __init__(self):
        self.records = load_records()

    def add_measurement(self, data):
        record = build_measurement(data)
        self.records.append(record)
        save_records(self.records)
        return record

    def list_measurements(self):
        return list(self.records)

    def analyze_area(self, area):
        selected = [r for r in self.records if r["area"].strip().lower() == area.strip().lower()]
        if not selected:
            return None
        deviations = [r["deviation_in"] for r in selected]
        elevations = [r["measured_elevation"] for r in selected]
        within = sum(1 for r in selected if r["status"] == "WITHIN TOLERANCE")
        return {
            "count": len(selected),
            "average_deviation_in": sum(deviations) / len(deviations),
            "max_abs_deviation_in": max(abs(v) for v in deviations),
            "within_tolerance": within,
            "out_of_tolerance": len(selected) - within,
            "min_elevation_ft": min(elevations),
            "max_elevation_ft": max(elevations),
        }
