"""Builds the WhatsApp digest text from the agent's structured JSON output."""

import datetime as dt

from smart_money_universe import MY_PORTFOLIO

MAX_CHARS = 3500

SIGNAL_EMOJI = {"strong": "🔥", "moderate": "📈", "watch": "👀"}
CONVICTION_EMOJI = {"high": "🔥", "medium": "📈", "low": "👀"}
IMPLICATION_EMOJI = {"bullish": "🟢", "bearish": "🔴", "neutral": "⚪"}


def _star(in_portfolio: bool) -> str:
    return "⭐ " if in_portfolio else ""


def _is_portfolio_symbol(symbol: str) -> bool:
    return bool(symbol) and symbol.upper() in MY_PORTFOLIO


def _section_portfolio_overlaps(data: dict) -> str:
    overlaps = data.get("portfolio_overlaps") or []
    if not overlaps:
        return ""
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*⭐ PORTFOLIO OVERLAPS — Your stocks*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    for o in overlaps:
        emoji = IMPLICATION_EMOJI.get(o.get("implication"), "⚪")
        lines.append(
            f"{emoji} ⭐ {o.get('symbol', '')} — {o.get('smart_money_action', '')} "
            f"({o.get('who', '')})"
        )
    return "\n".join(lines)


def _section_consensus_plays(data: dict) -> str:
    plays = data.get("consensus_plays") or []
    if not plays:
        return ""
    plays_sorted = sorted(
        plays, key=lambda p: 0 if p.get("signal_strength") == "strong" else 1
    )
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*🔥 CONSENSUS PLAYS (3+ institutions buying)*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    for i, p in enumerate(plays_sorted, 1):
        star = _star(p.get("in_my_portfolio") or _is_portfolio_symbol(p.get("symbol", "")))
        who = ", ".join(p.get("who_is_buying") or [])
        lines.append(f"{i}. {star}{p.get('stock', '')} — {who}")
        if p.get("reason"):
            lines.append(f"   {p['reason']}")
    return "\n".join(lines)


def _section_fii_activity(data: dict) -> str:
    fii = data.get("fii_activity") or {}
    if not fii or not (fii.get("net_flow") or fii.get("specific_stocks")):
        return ""
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*💰 FII ACTIVITY THIS WEEK*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    flow = fii.get("net_flow", "")
    amount = fii.get("amount_cr", "")
    flow_emoji = "🟢" if flow == "buyer" else "🔴" if flow == "seller" else ""
    if flow:
        lines.append(f"Net: {flow.upper()}{f' ₹{amount} Cr' if amount else ''} {flow_emoji}")
    if fii.get("top_sectors_buying"):
        lines.append(f"Buying: {', '.join(fii['top_sectors_buying'])}")
    if fii.get("top_sectors_selling"):
        lines.append(f"Selling: {', '.join(fii['top_sectors_selling'])}")
    for s in fii.get("specific_stocks") or []:
        star = _star(_is_portfolio_symbol(s.get("stock", "")))
        action = "+" if s.get("action") == "buy" else "-"
        lines.append(f"Hot stock: {star}{s.get('stock', '')} — {action}₹{s.get('value_cr', '')} Cr")
    return "\n".join(lines)


def _section_super_investor_moves(data: dict) -> str:
    moves = data.get("super_investor_moves") or []
    if not moves:
        return ""
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*🧑‍💼 SUPER INVESTOR MOVES*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    for m in moves:
        action = m.get("action", "")
        emoji = "🔴" if action == "sold" else SIGNAL_EMOJI.get(m.get("signal"), "📈")
        star = _star(m.get("in_my_portfolio") or _is_portfolio_symbol(m.get("symbol", "")))
        lines.append(
            f"{emoji} {star}{m.get('investor', '')} — {action.upper()} "
            f"{m.get('stock', '')}{(' — ' + m['details']) if m.get('details') else ''}"
        )
    return "\n".join(lines)


def _section_mf_additions(data: dict) -> str:
    additions = data.get("mf_additions") or []
    if not additions:
        return ""
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*🏦 MUTUAL FUND ADDITIONS*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    for a in additions:
        star = _star(a.get("in_my_portfolio") or _is_portfolio_symbol(a.get("symbol", "")))
        funds = ", ".join(a.get("funds_buying") or [])
        lines.append(f"- {star}{a.get('stock', '')} — {funds}")
    return "\n".join(lines)


def _section_analyst_upgrades(data: dict) -> str:
    upgrades = data.get("analyst_upgrades") or []
    if not upgrades:
        return ""
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*📊 ANALYST UPGRADES THIS WEEK*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    for u in upgrades:
        action = u.get("action", "")
        emoji = "🔴" if action == "downgrade" else "🟢"
        star = _star(u.get("in_my_portfolio") or _is_portfolio_symbol(u.get("symbol", "")))
        pt = f" ₹{u['target_price']}" if u.get("target_price") else ""
        lines.append(
            f"{emoji} {star}{u.get('stock', '')} — {u.get('analyst_firm', '')} "
            f"{action} {pt}".rstrip()
        )
    return "\n".join(lines)


def _section_money_rotation(data: dict) -> str:
    rotation = data.get("money_rotation") or {}
    if not rotation or not (rotation.get("flowing_into") or rotation.get("flowing_out_of")):
        return ""
    lines = [
        "━━━━━━━━━━━━━━━━━━",
        "*🔄 MONEY ROTATION THIS WEEK*",
        "━━━━━━━━━━━━━━━━━━",
    ]
    if rotation.get("flowing_into"):
        lines.append(f"💚 INTO: {', '.join(rotation['flowing_into'])}")
    if rotation.get("flowing_out_of"):
        lines.append(f"🔴 OUT OF: {', '.join(rotation['flowing_out_of'])}")
    if rotation.get("key_theme"):
        lines.append(f"🎯 THEME: {rotation['key_theme']}")
    return "\n".join(lines)


def build_whatsapp_message(data: dict) -> str:
    """Render the structured smart-money JSON into a WhatsApp-ready digest."""
    week_ending = data.get("week_ending") or dt.date.today().isoformat()
    now = dt.datetime.now()

    header = (
        f"*🧠 SMART MONEY TRACKER — Week of {week_ending}*\n"
        "_Where India's top 100 investors are moving money_"
    )

    # Portfolio overlaps always first, then signal sections in priority order.
    sections = [
        header,
        _section_portfolio_overlaps(data),
        _section_consensus_plays(data),
        _section_fii_activity(data),
        _section_super_investor_moves(data),
        _section_mf_additions(data),
        _section_analyst_upgrades(data),
        _section_money_rotation(data),
    ]
    sections = [s for s in sections if s]

    footer = (
        f"_⭐ in your portfolio | Not SEBI advice | "
        f"{now.strftime('%H:%M')} IST_"
    )
    sections.append(footer)

    message = "\n\n".join(sections)

    if len(message) <= MAX_CHARS:
        return message

    return message[: MAX_CHARS - 20].rstrip() + "\n\n_…truncated, see app for full digest_"
