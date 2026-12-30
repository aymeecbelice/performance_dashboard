"""Create a complete source backup archive for private version control.

Generated output, local tool state, secrets and real-data extract formats are
excluded. The archive contains project source and documentation only.
"""

from __future__ import annotations

import hashlib
import os
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / "ka-dashboard-project-source-backup.zip"
MANIFEST = ROOT / "BACKUP_MANIFEST.txt"

SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", "benchmark_work", "dist",
    ".npm-cache", ".vercel-cache", ".vercel-config", ".vercel-data", ".vercel",
}
SKIP_SUFFIXES = {
    ".pyc", ".pyo", ".tmp", ".log", ".parquet", ".orc", ".avro",
    ".csv", ".tsv", ".xlsx", ".xls", ".pem", ".key", ".p12", ".pfx", ".zip",
}
SKIP_NAMES = {".env", "Thumbs.db", ".DS_Store"}
SKIP_PREFIXES = (".env.",)
SKIP_PATH_PREFIXES = ("pipeline_ka/reports/ka_capacity_",)
SECRET_PATTERNS = {
    "private key": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "assigned credential": re.compile(
        rb"(?:password|passwd|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret)"
        rb"[ \t]*[:=][ \t]*[\"'][^\"'\r\n]{8,}[\"']",
        re.IGNORECASE,
    ),
}


def include(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
        return False
    if path.name != ".env.example" and (path.name in SKIP_NAMES or path.name.startswith(SKIP_PREFIXES)):
        return False
    if path.suffix.lower() in SKIP_SUFFIXES:
        return False
    if any(rel.startswith(prefix) for prefix in SKIP_PATH_PREFIXES):
        return False
    if "credential" in path.name.lower() or "token" in path.name.lower():
        return False
    return True


def files() -> list[Path]:
    selected: list[Path] = []
    for current, dirs, names in os.walk(ROOT, topdown=True):
        dirs[:] = [name for name in dirs if name not in SKIP_DIRS and not name.startswith("ka_capacity_")]
        base = Path(current)
        for name in names:
            path = base / name
            if include(path):
                selected.append(path)
    return sorted(selected, key=lambda p: p.relative_to(ROOT).as_posix().lower())


def main() -> None:
    selected = files()
    findings: list[str] = []
    for path in selected:
        data = path.read_bytes()
        for label, pattern in SECRET_PATTERNS.items():
            if pattern.search(data):
                findings.append(f"{path.relative_to(ROOT).as_posix()}: {label}")
    if findings:
        raise RuntimeError("Potential secrets found:\n- " + "\n- ".join(findings))
    rows = []
    for path in selected:
        rel = path.relative_to(ROOT).as_posix()
        digest = hashlib.sha256(path.read_bytes()).hexdigest().upper()
        rows.append(f"{digest}  {path.stat().st_size:>10}  {rel}")
    MANIFEST.write_text(
        "KA Dashboard source backup manifest\n"
        f"Files: {len(selected)}\n\n" + "\n".join(rows) + "\n",
        encoding="utf-8",
    )
    if MANIFEST not in selected:
        selected = files()
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in selected:
            archive.write(path, arcname=path.relative_to(ROOT).as_posix())
    print(f"{OUTPUT}\nfiles={len(selected)} bytes={OUTPUT.stat().st_size}")


if __name__ == "__main__":
    main()
