import csv
import html
import os
from datetime import datetime

REPORT_DIR = os.path.join(os.path.dirname(__file__), "reports")

class ReportGenerator:
    def export(self, records):
        os.makedirs(REPORT_DIR, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = os.path.join(REPORT_DIR, f"elevation_report_{stamp}.csv")
        html_path = os.path.join(REPORT_DIR, f"elevation_report_{stamp}.html")
        fields = list(records[0].keys())
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)
        rows = []
        for r in records:
            cells = "".join(f"<td>{html.escape(str(r.get(k, '')))}</td>" for k in fields)
            rows.append(f"<tr>{cells}</tr>")
        header = "".join(f"<th>{html.escape(k.replace('_', ' ').title())}</th>" for k in fields)
        page = f"""<!doctype html><html><head><meta charset="utf-8">
        <title>Concrete Elevation and Levelness Report</title>
        <style>body{{font-family:Arial,sans-serif;margin:28px}}table{{border-collapse:collapse;width:100%;font-size:12px}}
        th,td{{border:1px solid #bbb;padding:7px;text-align:left}}th{{background:#e9eef3}}h1{{color:#24384b}}</style>
        </head><body><h1>Concrete Elevation and Levelness Report</h1>
        <p>Generated: {datetime.now().isoformat(timespec='seconds')}</p>
        <table><thead><tr>{header}</tr></thead><tbody>{''.join(rows)}</tbody></table></body></html>"""
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(page)
        return csv_path, html_path
