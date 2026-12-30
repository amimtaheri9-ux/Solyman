
import json
import urllib.request
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

API = "https://zenodo.org/api/records/"

SEARCH_TERMS = [
    "cat meow",
    "cat vocalization",
    "feline vocal sounds",
    "cat behavior audio"
]

OUTPUT = Path("data/catalog.json")

def request_zenodo(query):
    params = urllib.parse.urlencode({
        "q": query,
        "size": 25
    })

    url = API + "?" + params
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "ANIMIND-AI/1.0"}
    )

    with urllib.request.urlopen(req, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def collect():
    records = {}

    for term in SEARCH_TERMS:
        print("Searching:", term)

        try:
            result = request_zenodo(term)

            for item in result.get("hits", {}).get("hits", []):
                metadata = item.get("metadata", {})
                license_info = metadata.get("license") or {}

                if isinstance(license_info, dict):
                    license_id = license_info.get("id")
                else:
                    license_id = None

                record_id = str(item.get("id", ""))

                if not record_id:
                    continue

                records[record_id] = {
                    "id": record_id,
                    "title": metadata.get("title", ""),
                    "description": metadata.get("description", ""),
                    "doi": item.get("doi"),
                    "url": item.get("links", {}).get("html"),
                    "license": license_id,
                    "files": [
                        {
                            "name": f.get("key"),
                            "size": f.get("size"),
                            "url": f.get("links", {}).get("self")
                        }
                        for f in item.get("files", [])
                    ],
                    "review_status": "pending",
                    "collected_at": datetime.now(
                        timezone.utc
                    ).isoformat()
                }

        except Exception as error:
            print("Search error:", term, error)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT.write_text(
        json.dumps(
            list(records.values()),
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print("Total records found:", len(records))
    print("Catalog saved:", OUTPUT)

if __name__ == "__main__":
    collect()
