from validators import prompt_float, prompt_text, prompt_date
from levelness_manager import LevelnessManager
from report_generator import ReportGenerator

def main():
    manager = LevelnessManager()
    reports = ReportGenerator()
    while True:
        print("\n=== CONCRETE ELEVATION & LEVELNESS ANALYZER ===")
        print("1. Add elevation measurement")
        print("2. List measurements")
        print("3. Analyze a survey area")
        print("4. Export CSV and HTML reports")
        print("5. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            record = {
                "project": prompt_text("Project name: "),
                "area": prompt_text("Area / slab / grid: "),
                "point_id": prompt_text("Survey point ID: "),
                "measurement_date": prompt_date("Measurement date (YYYY-MM-DD): "),
                "design_elevation": prompt_float("Design elevation (ft): "),
                "measured_elevation": prompt_float("Measured elevation (ft): "),
                "tolerance": prompt_float("Permitted deviation (inches, absolute): "),
                "instrument": prompt_text("Instrument / method: ", allow_blank=True),
                "notes": prompt_text("Notes (optional): ", allow_blank=True),
            }
            saved = manager.add_measurement(record)
            print(f"Saved point {saved['point_id']}. Deviation: {saved['deviation_in']:.3f} in ({saved['status']}).")
        elif choice == "2":
            records = manager.list_measurements()
            if not records:
                print("No measurements recorded.")
            for r in records:
                print(f"{r['point_id']} | {r['project']} | {r['area']} | design={r['design_elevation']:.4f} ft | measured={r['measured_elevation']:.4f} ft | deviation={r['deviation_in']:.3f} in | {r['status']}")
        elif choice == "3":
            area = prompt_text("Area to analyze: ")
            result = manager.analyze_area(area)
            if not result:
                print("No measurements found for that area.")
            else:
                print(f"\nArea: {area} | Points: {result['count']}")
                print(f"Average deviation: {result['average_deviation_in']:.3f} in")
                print(f"Maximum absolute deviation: {result['max_abs_deviation_in']:.3f} in")
                print(f"Within entered tolerance: {result['within_tolerance']} / {result['count']}")
                print(f"Out of tolerance: {result['out_of_tolerance']}")
                print(f"Elevation range: {result['min_elevation_ft']:.4f} to {result['max_elevation_ft']:.4f} ft")
        elif choice == "4":
            records = manager.list_measurements()
            if not records:
                print("No data to export.")
            else:
                csv_path, html_path = reports.export(records)
                print(f"Reports created:\n{csv_path}\n{html_path}")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please select 1-5.")

if __name__ == "__main__":
    main()
