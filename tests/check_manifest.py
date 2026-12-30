"""Checks that manifest.json asks for nothing beyond what we have agreed on.

Run:    python3 tests/check_manifest.py

If a change really needs a new permission, page or manifest key, update the
values below in the same pull request, so the maintainer sees it in the review.
"""
import json
import sys
from pathlib import Path

ALLOWED_KEYS = {"manifest_version", "name", "version", "description", "icons", "content_scripts"}
ALLOWED_SCRIPT_KEYS = {"matches", "js", "css", "run_at"}
ALLOWED_MATCHES = {"*://www.youtube.com/*", "*://m.youtube.com/*"}

manifest = json.loads((Path(__file__).resolve().parent.parent / "manifest.json").read_text(encoding="utf-8"))

problems = [f"new manifest key: {key}" for key in sorted(set(manifest) - ALLOWED_KEYS)]
for script in manifest.get("content_scripts", []):
    problems += [f"new content script key: {key}" for key in sorted(set(script) - ALLOWED_SCRIPT_KEYS)]
    problems += [f"new page the extension runs on: {match}"
                 for match in sorted(set(script.get("matches", [])) - ALLOWED_MATCHES)]

if problems:
    print("FAILED:\n- " + "\n- ".join(problems))
    sys.exit(1)
print("OK: no new permissions or pages in manifest.json")
