
import json
from pathlib import Path
from collections import Counter

source = Path("data/catalog.json")
output = Path("data/audit_report.json")

if not source.exists():
    raise FileNotFoundError("Catalog not found")

records = json.loads(source.read_text(encoding="utf-8"))

report = {
    "total_records": len(records),
    "with_files": 0,
    "with_license": 0,
    "without_license": 0,
    "review_required": 0,
    "license_counts": Counter(),
    "records": []
}

for item in records:
    files = item.get("files", [])
    license_id = item.get("license")

    if files:
        report["with_files"] += 1

    if license_id:
        report["with_license"] += 1
        report["license_counts"][license_id] += 1
    else:
        report["without_license"] += 1

    review = not license_id or not files

    if review:
        report["review_required"] += 1

    report["records"].append({
        "id": item.get("id"),
        "title": item.get("title"),
        "license": license_id,
        "file_count": len(files),
        "review_required": review
    })

report["license_counts"] = dict(report["license_counts"])

output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(
    json.dumps(report, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print("DATA AUDIT COMPLETE")
print("Total:", report["total_records"])
print("With files:", report["with_files"])
print("With license:", report["with_license"])
print("Without license:", report["without_license"])
print("Needs review:", report["review_required"])
print("Report:", output)
