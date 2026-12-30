"""Generate realistic synthetic payloads and benchmark the four HTML contracts.

The benchmark writes only temporary JSON files, invokes Node with --expose-gc for
repeatable parse/memory figures, then removes the payloads. No company data is used.
"""

from __future__ import annotations

import gzip
import json
import random
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NODE_BENCH = ROOT / "benchmark_parse.js"
REPORT_JSON = ROOT / "reports" / "capacity_results.json"
REPORT_MD = ROOT / "reports" / "capacity_report.md"

PROFILES = {
    "principal": [(1000, 30), (3000, 60), (5000, 60), (5000, 90)],
    "agora_d0": [(5000, 15), (10000, 15), (25000, 15), (50000, 15)],
    "rtbo": [(5000, 1), (10000, 1), (25000, 1), (50000, 1)],
    "selfservice": [(5000, 6), (10000, 8), (25000, 8), (25000, 11)],
}

METRICS = [
    "orders", "promo_orders", "gmv", "cancel", "bad", "rn", "rd",
    "onm", "o10", "o60", "burn", "on", "eff", "promo", "exp",
    "enter", "cart", "click", "pay", "cu", "cr0", "cr1", "cr2",
    "cr3", "cr4", "cr5",
]


def shop(index: int) -> dict:
    city = ("São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba")[index % 4]
    return {
        "shop_id": f"5764608{index:012d}", "shop_name": f"Loja KA {index:05d}",
        "group_name": f"Grupo {index % 120:03d}", "brand_name": f"Marca {index % 350:03d}",
        "tier": index % 4 + 1, "state": ("SP", "RJ", "MG", "PR")[index % 4],
        "city_name": city, "county_name": f"{city} - Região {index % 12}",
        "batch": "Lançamento 07/04/25", "manager": f"Gerente {index % 8:02d}",
        "bd": f"bd.{index % 40:02d}", "culinary": "Brasileira", "ka_type": "ka",
        "ka_desc": "Não", "is_open": 1, "is_zazu": 0, "lead_date": "2025-02-10",
        "signed_date": "2025-03-01", "rtbo_date": "2025-03-20",
        "first_online_date": "2025-04-07",
    }


def numeric_array(length: int, seed: int, binary: bool = False) -> list:
    # Fast deterministic pseudo-random values keep gzip results representative.
    state = (seed + 1) * 2654435761 & 0xFFFFFFFF
    values = []
    append = values.append
    for _ in range(length):
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        append(0 if binary and state % 17 == 0 else (1 if binary else state % 1000))
    return values


def principal(n_shops: int, days: int) -> dict:
    length = n_shops * days
    metrics = {name: numeric_array(length, i, name in {"on", "eff", "promo"}) for i, name in enumerate(METRICS)}
    return {
        "meta": {"is_dummy": False, "start": "2026-01-01", "n_days": days, "updated_at": "2026-12-30T10:00:00", "d0_until": "10:00", "reasons": ["Restaurante fechado", "Item indisponível", "Demora no preparo", "Restaurante recusou", "Erro no pedido", "Outros"]},
        "shops": [shop(i) for i in range(n_shops)],
        "metrics": metrics,
        "city_totals": {"São Paulo": numeric_array(days, 99)},
    }


def agora(n_shops: int, hours: int) -> dict:
    shops = []
    for i in range(n_shops):
        base = shop(i)
        shops.append({
            "shop_id": base["shop_id"], "shop_name": base["shop_name"], "brand_name": base["brand_name"],
            "city_name": base["city_name"].upper(), "bd_user_name": base["bd"], "segmentation": "ka" if i % 2 else "cka",
            "t_on": numeric_array(hours, i, True), "t_ord": numeric_array(hours, i), "t_min": numeric_array(hours, i + 1),
            "w_on": numeric_array(24, i + 2, True), "w_ord": numeric_array(24, i + 3), "w_min": numeric_array(24, i + 4),
        })
    segments = ("ka", "cka", "sme-a", "sme-b", "other sme")
    cities = ("SAO PAULO", "RIO DE JANEIRO", "BELO HORIZONTE", "CURITIBA")
    seg_city = [{"city_name": c, "segmentation": s, "t_ord": numeric_array(hours, i), "t_onl": numeric_array(hours, i + 1), "w_ord": numeric_array(24, i + 2), "w_onl": numeric_array(24, i + 3)} for i, (c, s) in enumerate((c, s) for c in cities for s in segments)]
    daily = [{"city_name": r["city_name"], "segmentation": r["segmentation"], "orders": numeric_array(8, i)} for i, r in enumerate(seg_city)]
    return {"meta": {"is_dummy": False, "ref_date": "2026-12-30", "compare_date": "2026-12-23", "updated_at": "2026-12-30T14:20:00", "last_hour": hours - 1, "last_full_hour": hours - 2, "refresh_hours": 2, "shop_segments": ["ka", "cka"], "ka_segments": ["ka"], "dates": [f"2026-12-{d:02d}" for d in range(23, 31)]}, "shops": shops, "seg_city": seg_city, "daily": daily}


def rtbo(n_shops: int, _: int) -> dict:
    shops = []
    for i in range(n_shops):
        base = shop(i)
        shops.append({k: base[k] for k in ("shop_id", "shop_name", "group_name", "brand_name", "tier", "city_name", "county_name", "manager", "bd", "culinary")} | {"rtbo": i % 5 != 0, "online": i % 9 != 0, "signed_date": "2026-03-02", "tasks": [1, 1, 1, 1, i % 5 != 0, 1, 1, 1, 1], "items": 84, "pic_items": 80})
    return {"meta": {"is_dummy": False, "data_until": "2026-12-29", "updated_at": "2026-12-30T06:00:00", "tasks": ["menu", "avatar", "open_time", "prep_time", "storefront", "category", "phone", "bank", "dine_in"]}, "shops": shops}


def selfservice(n_shops: int, periods: int) -> dict:
    selected = []
    for i in range(n_shops):
        base = shop(i)
        selected.append({k: base[k] for k in ("shop_id", "shop_name", "group_name", "brand_name", "tier", "city_name", "county_name", "manager", "bd", "culinary")} | {"is_open": 1, "is_didi_sign": 1, "is_didi_rtbo": 1, "is_suspend": 0, "is_effective_online": 1})
    length = n_shops * periods
    facts = {"shop": [i for i in range(n_shops) for _ in range(periods)], "period": list(range(periods)) * n_shops}
    for i, name in enumerate(("orders", "gmv", "cancel_bduty", "bad_review", "rel_num", "rel_den", "promo_orders", "eff")):
        facts[name] = numeric_array(length, i, name == "eff")
    period_defs = [{"id": f"P{i:02d}", "type": "week", "label": f"Período {i + 1}"} for i in range(periods)]
    return {"meta": {"is_dummy": False, "date_ref": "2026-12-29", "updated_at": "2026-12-30T06:00:00", "periods": period_defs}, "shops": selected, "facts": facts}


BUILDERS = {"principal": principal, "agora_d0": agora, "rtbo": rtbo, "selfservice": selfservice}


def run_node(page: str, path: Path) -> dict:
    page_arg = "principal" if page == "principal" else page
    runs = []
    for _ in range(2):
        completed = subprocess.run(["node", "--expose-gc", str(NODE_BENCH), page_arg, str(path)], check=True, capture_output=True, text=True)
        runs.append(json.loads(completed.stdout))
    return {key: round(statistics.median(run[key] for run in runs), 2) for key in runs[0]}


def benchmark() -> list[dict]:
    results = []
    REPORT_JSON.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = ROOT / "benchmark_work"
    if not tmp_path.is_dir():
        raise RuntimeError(f"Benchmark work directory is missing: {tmp_path}")
    for page, scenarios in PROFILES.items():
        for n_shops, dimension in scenarios:
            started = time.perf_counter()
            payload = BUILDERS[page](n_shops, dimension)
            path = tmp_path / f"{page}_{n_shops}_{dimension}.json"
            with path.open("w", encoding="utf-8", newline="") as stream:
                json.dump(payload, stream, ensure_ascii=False, separators=(",", ":"))
            raw = path.stat().st_size
            gz = len(gzip.compress(path.read_bytes(), compresslevel=6))
            del payload
            measured = run_node(page, path)
            results.append({
                "page": page, "shops": n_shops, "dimension": dimension,
                "raw_mb": round(raw / 1048576, 2), "gzip_mb": round(gz / 1048576, 2),
                "generation_s": round(time.perf_counter() - started, 2), **measured,
            })
            path.unlink()
            print(f"{page:12} shops={n_shops:>6} dimension={dimension:>3} raw={raw / 1048576:>7.2f} MB parse={measured['parse_ms']:>7.1f} ms")
    return results


def write_report(results: list[dict]) -> None:
    REPORT_JSON.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    labels = {"principal": "Dash principal", "agora_d0": "Agora (D0)", "rtbo": "RTBO (referência)", "selfservice": "Self-Service (referência)"}
    units = {"principal": "dias", "agora_d0": "horas hoje", "rtbo": "fotografia", "selfservice": "períodos"}
    lines = [
        "# Teste de capacidade dos HTMLs KA", "",
        "Teste sintético reproduzível, sem dados da empresa. JSON compacto, UTF-8; gzip simula transferência HTTP. Tempos são medianas de duas execuções locais do Node com GC explícito.", "",
        "| Página | Lojas | Dimensão | JSON bruto | Gzip | JSON.parse | Conversão Float32 | Heap após parse | RSS adicional pronta |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in results:
        lines.append(f"| {labels[row['page']]} | {row['shops']:,} | {row['dimension']} {units[row['page']]} | {row['raw_mb']:.2f} MB | {row['gzip_mb']:.2f} MB | {row['parse_ms']:.0f} ms | {row['convert_ms']:.0f} ms | {row['parsed_heap_mb']:.1f} MB | {row['ready_rss_mb']:.1f} MB |".replace(",", "."))
    lines += [
        "", "## Interpretação", "",
        "- O limite operacional adotado é 25 MB de JSON bruto por página; 40 MB é o bloqueio de publicação. Esses limites deixam margem para o HTML, a expansão de strings no navegador e computadores menos potentes.",
        "- A dash principal é o caso crítico: cada loja-dia gera 26 valores e o HTML ainda cria uma segunda cópia em Float32Array durante a inicialização. O orçamento deve ser controlado por bytes, além de loja × dia.",
        "- Agora (D0), RTBO e Self-Service aceitam mais lojas porque carregam bem menos valores por loja. Mesmo assim, tabelas devem continuar paginadas e exportações completas devem ser geradas sob demanda.",
        "- Gzip reduz a transferência, mas não reduz o custo de JSON.parse nem a memória depois que a página abre.",
        "", "## Regra para produção", "",
        "O gerador mede o JSON final antes da injeção. Até 25 MB publica; entre 25 e 40 MB publica apenas com aviso explícito; acima de 40 MB falha e exige reduzir período/escopo ou pré-agregar. Para a dash principal, começar com 90 dias e uma gerência por arquivo; publicar Brasil inteiro somente se o payload medido ficar dentro do orçamento.",
    ]
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    results = benchmark()
    write_report(results)
    print(f"Reports: {REPORT_MD} and {REPORT_JSON}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        raise

