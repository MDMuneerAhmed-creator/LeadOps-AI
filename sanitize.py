import json
from pathlib import Path

folder = Path("workflows")


def sanitize(obj):
    if isinstance(obj, dict):
        for key in list(obj):
            if key in [
                "credentials",
                "cachedResultUrl",
                "instanceId",
                "webhookId"
            ]:
                del obj[key]

            elif key == "documentId" and isinstance(obj[key], dict):
                obj[key] = {
                    "__rl": True,
                    "value": "YOUR_GOOGLE_SHEET_ID",
                    "mode": "id"
                }

            elif key == "sendTo" and isinstance(obj[key], str):
                if not obj[key].startswith("="):
                    obj[key] = "operator@example.com"

            else:
                sanitize(obj[key])

    elif isinstance(obj, list):
        for item in obj:
            sanitize(item)


for file in folder.glob("*.json"):
    data = json.loads(file.read_text(encoding="utf-8"))

    sanitize(data)

    data["active"] = False
    data["pinData"] = {}

    for key in ["id", "versionId", "meta"]:
        data.pop(key, None)

    file.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Sanitized: {file.name}")

print("Sanitization complete.")
