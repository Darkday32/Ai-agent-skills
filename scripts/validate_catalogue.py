"""Check source snapshot integrity, required deliverables and local document links."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []
required = ["README.md", "CONTRIBUTING.md", "SECURITY.md", "RIGHTS.md", "CHANGELOG.md",
            "EDITORIAL_BACKLOG.md", "catalogue/README.md", "categories/README.md",
            "research/METHODOLOGY.md", "docs/OPERATIONS.md", "downloads/ai-worker-checklist.md",
            "research/tests/verification-gate.md", "research/tests/source-path-investigation.md"]
for name in required:
    if not (ROOT / name).is_file():
        errors.append("Missing: " + name)
manifest = json.loads((ROOT / "research/evidence/SHA256.json").read_text())
for name, expected in manifest.items():
    path = ROOT / "research/evidence" / name
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        errors.append("Snapshot integrity failure: " + name)
links = 0
for path in ROOT.rglob("*.md"):
    if "research/evidence" in str(path.relative_to(ROOT)):
        continue  # Upstream snapshots retain their original relative references.
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text()):
        if "://" in target or target.startswith("#"):
            continue
        links += 1
        dest = path.parent / target.split("#")[0]
        if not dest.exists():
            errors.append(f"Broken local link in {path.relative_to(ROOT)}: {target}")
print(json.dumps({"required_files": len(required), "snapshots": len(manifest),
                  "local_links": links, "errors": errors, "passed": not errors}, indent=2))
raise SystemExit(1 if errors else 0)
