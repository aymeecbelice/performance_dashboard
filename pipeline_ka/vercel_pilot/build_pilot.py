"""Build the deployable synthetic-only Vercel pilot from the KA template."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIPELINE = ROOT.parent
SOURCE = PIPELINE / "templates" / "ka_principal.html"
DIST = ROOT / "dist"


def main() -> None:
    html = SOURCE.read_text(encoding="utf-8")
    style_match = re.search(r"<style>([\s\S]*?)</style>", html, re.IGNORECASE)
    script_matches = list(re.finditer(r"<script>([\s\S]*?)</script>", html, re.IGNORECASE))
    if not style_match or not script_matches:
        raise ValueError("Template must contain one style block and an executable script")

    # The final script block is the dashboard application. Earlier appearances can
    # occur inside instructional comments and are deliberately ignored.
    app_script = script_matches[-1]
    css = style_match.group(1).strip() + "\n"
    js = app_script.group(1).strip() + "\n"

    style_tag = '<link rel="stylesheet" href="/assets/app.css">'
    script_tag = '<script src="/assets/app.js" defer></script>'
    delta = style_match.end() - style_match.start() - len(style_tag)
    html = html[: style_match.start()] + style_tag + html[style_match.end() :]
    html = html[: app_script.start() - delta] + script_tag + html[app_script.end() - delta :]

    # Remove the injection instruction comment. The pilot intentionally uses the
    # template's deterministic synthetic generator and cannot accept real payloads.
    html = re.sub(
        r"<!-- ===== PONTO DE INJEÇÃO DOS DADOS REAIS =====[\s\S]*?-->",
        "<!-- SYNTHETIC PILOT: real-data injection is disabled. -->",
        html,
        count=1,
    )
    html, banner_count = re.subn(
        r"(<main(?:\s[^>]*)?>)",
        lambda m: (
            '<div class="pilot-banner" role="status"><strong>PILOTO SINTÉTICO</strong>'
            '<span>Sem dados da empresa · avaliação técnica de Vercel</span></div>\n'
            + m.group(1)
        ),
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    if banner_count != 1:
        raise ValueError("Could not insert the synthetic-pilot banner")
    html = html.replace("<title>KA Performance Tracker</title>", "<title>KA Dashboard · Piloto sintético</title>")
    css += "\n.pilot-banner{position:sticky;top:0;z-index:1000;display:flex;justify-content:center;gap:10px;align-items:center;padding:8px 16px;background:#161616;color:#fff;font-size:12px;letter-spacing:.02em}.pilot-banner strong{color:#FFD400}.pilot-banner span{color:#ddd}@media(max-width:640px){.pilot-banner{position:relative;flex-wrap:wrap;text-align:center}}\n"

    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets").mkdir(parents=True)
    (DIST / "data").mkdir(parents=True)
    (DIST / "index.html").write_text(html, encoding="utf-8")
    (DIST / "assets" / "app.css").write_text(css, encoding="utf-8")
    (DIST / "assets" / "app.js").write_text(js, encoding="utf-8")
    shutil.copy2(ROOT / "data" / "sample.json", DIST / "data" / "sample.json")
    shutil.copy2(ROOT / "vercel.json", DIST / "vercel.json")
    print(DIST)


if __name__ == "__main__":
    main()
