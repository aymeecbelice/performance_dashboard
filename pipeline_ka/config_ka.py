"""Non-secret configuration for the KA dashboard pipeline.

Keep credentials in the notebook environment. Never add passwords or OAuth tokens here.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEMPLATES = ROOT / "templates"
OUTPUT = ROOT / "output"
REPORTS = ROOT / "reports"

TABLES = {
    "controle": "planning_food_brazil.ka_controle_interno_final",
    "leads": "planning_food_brazil.ka_leads_total",
    "leads_performance": "planning_food_brazil.ka_leads_performance",
    "cancel_reasons": "planning_food_brazil.ka_controle_interno_motivo_cancelamento",
    "promo_coverage": "planning_food_brazil.ka_promo_coverage_b_version",
    "promo_items": "planning_food_brazil.table_promotion_final_partitioned",
    "uf_lookup": "soda_international_dw_br.dwm_county_city_uf_wide_d_whole",
}

# Guardrails for self-contained HTML output. The benchmark report explains the limits.
MAX_RAW_HTML_MB = 40
WARN_RAW_HTML_MB = 25

