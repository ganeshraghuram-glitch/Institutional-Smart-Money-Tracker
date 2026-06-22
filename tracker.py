"""Fetch smart money moves with 23 parallel searches across 5 groups."""

import datetime as dt
from concurrent.futures import ThreadPoolExecutor, as_completed

from search_client import web_search
from smart_money_universe import SUPER_INVESTORS

MAX_WORKERS = 8


def _build_queries() -> list[dict]:
    """Return a flat list of {"group": ..., "label": ..., "query": ...} dicts."""
    queries = []
    today = dt.date.today()
    month_year = today.strftime("%B %Y")
    month = today.strftime("%B")
    year = today.strftime("%Y")
    date_str = today.isoformat()

    # GROUP A — Super investors (10 searches, one per investor)
    for investor in SUPER_INVESTORS:
        queries.append({
            "group": "super_investors",
            "label": investor,
            "query": (
                f"{investor} portfolio new buys sells Q1 2025 shareholding change "
                f"NSE stocks added reduced exited this quarter"
            ),
        })

    # GROUP B — FII flows (3 searches)
    queries += [
        {"group": "fii_flows", "label": "fii_net_weekly",
         "query": "FII net buyers sellers India this week sector wise flows"},
        {"group": "fii_flows", "label": "fii_top_buys",
         "query": "Top FII buys India NSE stocks this week bulk deal institutional"},
        {"group": "fii_flows", "label": "fii_dii_weekly",
         "query": f"FII DII equity inflow outflow India weekly {date_str}"},
    ]

    # GROUP C — Mutual funds (3 searches)
    queries += [
        {"group": "mutual_funds", "label": "mf_new_additions",
         "query": "India mutual fund new stock additions top MF buys this month"},
        {"group": "mutual_funds", "label": "mf_disclosure",
         "query": f"Mutual fund portfolio disclosure new entries exits {month_year}"},
        {"group": "mutual_funds", "label": "mf_increasing_stake",
         "query": f"Top mutual funds increasing stake NSE stocks {month_year}"},
    ]

    # GROUP D — PMS & Analysts (4 searches)
    queries += [
        {"group": "pms_analysts", "label": "pms_marcellus_whiteoak",
         "query": "Marcellus Saurabh Mukherjea White Oak new stock picks 2025"},
        {"group": "pms_analysts", "label": "pms_top_picks",
         "query": "Top PMS portfolio change new buys this quarter India"},
        {"group": "pms_analysts", "label": "analyst_upgrades_week",
         "query": "Broking firm top stock recommendations upgrades this week NSE"},
        {"group": "pms_analysts", "label": "analyst_brokers_month",
         "query": f"Motilal Kotak ICICI HDFC Securities new buy recommendations {month}"},
    ]

    # GROUP E — Consensus moves (3 searches)
    queries += [
        {"group": "consensus", "label": "consensus_fii_buying",
         "query": f"Stocks where multiple FIIs buying together NSE {month_year}"},
        {"group": "consensus", "label": "consensus_dii_fii",
         "query": "Smart money convergence — stocks both DII and FII buying India"},
        {"group": "consensus", "label": "consensus_most_bought",
         "query": "Most bought stocks by institutions India this month"},
    ]

    return queries


def fetch_smart_money_data() -> dict:
    """Run all 23 searches in parallel and return results grouped by category."""
    queries = _build_queries()
    grouped: dict[str, list] = {
        "super_investors": [],
        "fii_flows": [],
        "mutual_funds": [],
        "pms_analysts": [],
        "consensus": [],
    }

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_q = {
            executor.submit(web_search, q["query"]): q for q in queries
        }
        for future in as_completed(future_to_q):
            q = future_to_q[future]
            result = future.result()
            grouped[q["group"]].append({
                "label": q["label"],
                "query": q["query"],
                "results": result["results"],
                "error": result["error"],
            })

    return grouped


if __name__ == "__main__":
    import json

    data = fetch_smart_money_data()
    print(json.dumps(data, indent=2)[:2000])
