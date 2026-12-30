"""Fail closed when a Vercel pilot contains non-synthetic or sensitive material.

This check is deliberately conservative. Passing it is necessary for the synthetic
pilot, but it is not company approval for data egress or production deployment.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEXT_SUFFIXES = {".html", ".css", ".js", ".mjs", ".ts", ".tsx", ".json", ".md", ".txt", ".yml", ".yaml"}
FORBIDDEN_SUFFIXES = {".parquet", ".xlsx", ".xls", ".csv", ".tsv", ".pem", ".key", ".p12", ".pfx", ".env"}
SKIP_NAMES = {Path(__file__).name}
SKIP_DIRS = {"__pycache__", ".npm-cache", ".vercel-cache", ".vercel-config", ".vercel-data", "node_modules"}

PATTERNS = {
    "company email/domain": re.compile(r"(?:@|https?://[^/]*)(?:didiglobal|didichuxing|xiaojukeji)\.com", re.I),
    "internal hostname": re.compile(r"https?://[^\s'\"]*\.intra\.(?:didiglobal|xiaojukeji)\.com", re.I),
    "known warehouse namespace": re.compile(r"(?:planning_food_brazil|soda_international_dw_br|risk_international)\.", re.I),
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "generic secret assignment": re.compile(r"(?:password|passwd|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret)\s*[:=]\s*['\"][^'\"]{8,}", re.I),
    "Vercel token": re.compile(r"(?:VERCEL_TOKEN|vercel[_-]?token)\s*[:=]", re.I),
}


def check_json(path: Path, value: object, errors: list[str]) -> None:
    if path.parts[-2:-1] != ("data",):
        return
    if not isinstance(value, dict):
        errors.append(f"{path}: data JSON must be an object")
        return
    meta = value.get("meta")
    if not isinstance(meta, dict) or meta.get("data_classification") != "SYNTHETIC":
        errors.append(f"{path}: meta.data_classification must equal SYNTHETIC")
    if meta.get("contains_company_data") is not False:
        errors.append(f"{path}: meta.contains_company_data must be false")


def main() -> int:
    errors: list[str] = []
    checked = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.name in SKIP_NAMES or any(part in SKIP_DIRS for part in path.parts):
            continue
        checked += 1
        lower_name = path.name.lower()
        if path.suffix.lower() in FORBIDDEN_SUFFIXES or lower_name.startswith(".env"):
            errors.append(f"{path}: forbidden file type/name in synthetic pilot")
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{path}: text file is not valid UTF-8")
            continue
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{path}: matched forbidden pattern: {label}")
        if path.suffix.lower() == ".json" and path.name != "vercel.json":
            try:
                value = json.loads(text)
            except json.JSONDecodeError as exc:
                errors.append(f"{path}: invalid JSON: {exc}")
            else:
                check_json(path, value, errors)
    if errors:
        print("PREDEPLOY CHECK FAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"PREDEPLOY CHECK PASSED: {checked} files; synthetic pilot rules satisfied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

