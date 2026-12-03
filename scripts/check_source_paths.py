"""Read-only regression check of paths observed during the source investigation."""
import json
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
a = json.loads((ROOT / "research/evidence/anthropics--skills.json").read_text())["commit"]
s = json.loads((ROOT / "research/evidence/obra--superpowers.json").read_text())["commit"]
cases = [
    ("absent-root-licence", f"https://raw.githubusercontent.com/anthropics/skills/{a}/LICENSE", 404),
    ("per-skill-licence", f"https://raw.githubusercontent.com/anthropics/skills/{a}/skills/skill-creator/LICENSE.txt", 200),
    ("stale-install-path", f"https://raw.githubusercontent.com/obra/superpowers/{s}/.codex/INSTALL.md", 404),
    ("current-install-document", f"https://raw.githubusercontent.com/obra/superpowers/{s}/README.md", 200),
]
results = []
for name, url, expected in cases:
    try:
        with urlopen(Request(url, headers={"User-Agent": "FaidaFlow-research"}), timeout=30) as response:
            status = response.status
            size = len(response.read())
    except HTTPError as error:
        status, size = error.code, 0
    results.append({"case": name, "url": url, "expected": expected, "actual": status,
                    "bytes": size, "passed": status == expected})
print(json.dumps({"cases": results, "passed": all(row["passed"] for row in results)}, indent=2))
raise SystemExit(0 if all(row["passed"] for row in results) else 1)
