"""Build a small real-contract payload and inject it for browser smoke testing."""

from __future__ import annotations

import json
from pathlib import Path

from benchmark_capacity import principal
from inject_data import inject

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "benchmark_work"
PAYLOAD = WORK / "smoke_principal.json"
OUTPUT = WORK / "smoke_principal.html"


def main() -> None:
    payload = principal(24, 30)
    PAYLOAD.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    inject(ROOT / "templates" / "ka_principal.html", PAYLOAD, OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
