"""Inject a compact JSON payload into a self-contained dashboard template."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from config_ka import MAX_RAW_HTML_MB, WARN_RAW_HTML_MB

MARKER = "<!-- ===== PONTO DE INJEÇÃO DOS DADOS REAIS ====="


def inject(template: Path, payload: Path, output: Path, allow_large: bool = False) -> None:
    html = template.read_text(encoding="utf-8")
    if MARKER not in html:
        raise ValueError(f"Injection marker missing in {template}")
    raw = payload.read_text(encoding="utf-8")
    size_mb = len(raw.encode("utf-8")) / 1048576
    if size_mb > MAX_RAW_HTML_MB:
        raise ValueError(
            f"Payload is {size_mb:.2f} MB; hard limit is {MAX_RAW_HTML_MB} MB. "
            "Reduce the period/scope or pre-aggregate the data."
        )
    if size_mb > WARN_RAW_HTML_MB and not allow_large:
        raise ValueError(
            f"Payload is {size_mb:.2f} MB; warning limit is {WARN_RAW_HTML_MB} MB. "
            "Review the capacity report, then rerun with --allow-large if intentional."
        )
    json.loads(raw)
    # A literal closing script tag inside data would terminate the injection.
    raw = raw.replace("</script", r"<\/script")
    marker_start = html.index(MARKER)
    marker_end = html.index("-->", marker_start) + len("-->")
    pos = html.index("<script>", marker_end)
    injected = html[:pos] + "<script>window.DASH_DATA=" + raw + ";</script>\n" + html[pos:]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(injected, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("template", type=Path)
    parser.add_argument("payload", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--allow-large", action="store_true")
    args = parser.parse_args()
    inject(args.template, args.payload, args.output, allow_large=args.allow_large)
    print(f"{args.output} ({args.payload.stat().st_size / 1048576:.2f} MB payload)")


if __name__ == "__main__":
    main()

