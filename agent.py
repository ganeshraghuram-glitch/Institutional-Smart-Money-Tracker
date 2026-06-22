"""Smart money synthesiser — turns raw search results into structured JSON."""

import datetime as dt
import json
import os
import re

import anthropic

from smart_money_universe import MY_PORTFOLIO

MODEL = os.environ.get("SMART_MONEY_MODEL", "claude-sonnet-4-6")

SYSTEM_PROMPT = """You are a smart money flow analyst tracking India's top investors,
fund managers, and analysts. You track where the most sophisticated
money is moving — not what retail is doing.

From the search data, extract and structure:

1. SUPER INVESTOR MOVES: What are Vijay Kedia, Dolly Khanna,
   Ashish Kacholia etc buying/selling this quarter?

2. FII ACTIVITY: Which sectors are FIIs buying vs selling this week?
   Net flow direction and magnitude.

3. MUTUAL FUND ADDITIONS: Which stocks are 3+ MFs buying simultaneously?
   That's the strongest signal — institutional consensus.

4. PMS & ANALYST UPGRADES: Which stocks got upgraded by top broking firms?
   New BUY initiations from CLSA, Motilal, Jefferies?

5. CONSENSUS PLAYS: Stocks where both FII + DII + super investors
   are all buying = strongest conviction idea.

6. PORTFOLIO OVERLAP: Do any of these smart money moves overlap
   with my 26 holdings? Flag with the in_my_portfolio field.

SIGNAL STRENGTH RATING:
strong — 3+ institutions buying same stock
moderate — 1-2 institutions or analyst upgrade
watch — Mentioned but no clear buy signal

Only use facts present in the provided search data. If a section has no
supporting evidence, return an empty list/object for it rather than
inventing data.

Respond with ONLY valid JSON, no markdown fences, matching exactly this shape:
{
  "week_ending": "",
  "super_investor_moves": [
    {
      "investor": "",
      "action": "bought/sold/increased/reduced",
      "stock": "",
      "symbol": "",
      "details": "",
      "signal": "strong/moderate/watch",
      "in_my_portfolio": false
    }
  ],
  "fii_activity": {
    "net_flow": "buyer/seller",
    "amount_cr": "",
    "top_sectors_buying": [],
    "top_sectors_selling": [],
    "specific_stocks": [{"stock": "", "action": "buy/sell", "value_cr": ""}]
  },
  "mf_additions": [
    {
      "stock": "",
      "symbol": "",
      "funds_buying": [],
      "conviction": "high/medium/low",
      "in_my_portfolio": false
    }
  ],
  "analyst_upgrades": [
    {
      "stock": "",
      "symbol": "",
      "analyst_firm": "",
      "action": "upgrade/initiate/downgrade",
      "target_price": "",
      "in_my_portfolio": false
    }
  ],
  "consensus_plays": [
    {
      "stock": "",
      "symbol": "",
      "who_is_buying": [],
      "signal_strength": "strong/moderate",
      "reason": "",
      "in_my_portfolio": false
    }
  ],
  "portfolio_overlaps": [
    {
      "symbol": "",
      "smart_money_action": "",
      "who": "",
      "implication": "bullish/bearish/neutral"
    }
  ],
  "money_rotation": {
    "flowing_into": [],
    "flowing_out_of": [],
    "key_theme": ""
  }
}"""


def _flatten_search_data(grouped: dict) -> str:
    """Render grouped search results into a compact text block for the prompt."""
    lines = []
    for group, items in grouped.items():
        lines.append(f"\n=== GROUP: {group.upper()} ===")
        for item in items:
            if item.get("error"):
                continue
            lines.append(f"\n--- Search: {item['label']} ({item['query']}) ---")
            for r in item["results"]:
                lines.append(f"[{r['title']}] {r['content']} (source: {r['url']})")
    return "\n".join(lines)


def _extract_json(text: str) -> dict:
    text = text.strip()
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        text = match.group(0)
    return json.loads(text)


def analyze_smart_money(grouped: dict) -> dict:
    """Call Claude to synthesize raw search results into the structured schema."""
    client = anthropic.Anthropic()
    search_data = _flatten_search_data(grouped)
    portfolio_str = ", ".join(MY_PORTFOLIO)

    user_prompt = (
        f"My portfolio holdings (symbols): {portfolio_str}\n\n"
        f"Raw search data collected this week:\n{search_data}\n\n"
        "Synthesize this into the JSON schema described in your instructions."
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    )

    text = "".join(block.text for block in response.content if block.type == "text")

    try:
        result = _extract_json(text)
    except (json.JSONDecodeError, AttributeError):
        result = {
            "week_ending": dt.date.today().isoformat(),
            "super_investor_moves": [],
            "fii_activity": {},
            "mf_additions": [],
            "analyst_upgrades": [],
            "consensus_plays": [],
            "portfolio_overlaps": [],
            "money_rotation": {},
            "parse_error": True,
            "raw_response": text,
        }

    result.setdefault("week_ending", dt.date.today().isoformat())
    return result


if __name__ == "__main__":
    from tracker import fetch_smart_money_data

    data = fetch_smart_money_data()
    analysis = analyze_smart_money(data)
    print(json.dumps(analysis, indent=2))
