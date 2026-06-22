"""End-to-end pipeline: fetch -> analyze -> format -> send."""

import json
import sys

from agent import analyze_smart_money
from formatter import build_whatsapp_message
from tracker import fetch_smart_money_data
from whatsapp import send_whatsapp_message


def run(send: bool = True) -> str:
    print("Fetching smart money data (23 parallel searches)...", file=sys.stderr)
    raw_data = fetch_smart_money_data()

    print("Synthesizing with agent...", file=sys.stderr)
    analysis = analyze_smart_money(raw_data)

    print("Building WhatsApp digest...", file=sys.stderr)
    message = build_whatsapp_message(analysis)

    if send:
        print("Sending to WhatsApp...", file=sys.stderr)
        sids = send_whatsapp_message(message)
        print(f"Sent {len(sids)} message(s): {sids}", file=sys.stderr)
    else:
        print(json.dumps(analysis, indent=2))

    return message


if __name__ == "__main__":
    dry_run = "--dry-run" in sys.argv
    digest = run(send=not dry_run)
    print(digest)
