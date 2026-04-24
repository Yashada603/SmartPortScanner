import json
from datetime import datetime

def save_report(target, results):
    txt_file = f"scan_report_{target}.txt"

    with open(txt_file, "w") as f:
        f.write("=== PROFESSIONAL SCAN REPORT ===\n")
        f.write(f"Target: {target}\n")
        f.write(f"Generated: {datetime.now()}\n\n")

        for port, data in results.items():
            f.write(f"[PORT {port}]\n")
            f.write(f"Service: {data['banner']}\n")
            f.write(f"Risk: {data['risk'][0]}\n")
            f.write(f"Note: {data['risk'][1]}\n\n")

    with open(f"scan_report_{target}.json", "w") as jf:
        json.dump(results, jf, indent=4)