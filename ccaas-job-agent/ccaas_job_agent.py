#!/usr/bin/env python3
"""
CCaaS Leadership Job Scanner Agent
Scans CCaaS vendors + partners for leadership/management roles and pushes to WhatsApp.
Mirrors the SDK + web-search + Twilio pattern of the finance agent suite.
"""

import os
import json
import datetime
from anthropic import Anthropic
from twilio.rest import Client as TwilioClient

# ---------------------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------------------
ANTHROPIC_API_KEY   = os.environ["ANTHROPIC_API_KEY"]
TWILIO_SID          = os.environ["TWILIO_ACCOUNT_SID"]
TWILIO_TOKEN        = os.environ["TWILIO_AUTH_TOKEN"]
TWILIO_WHATSAPP_FROM = os.environ.get("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")  # sandbox default
WHATSAPP_TO         = os.environ["WHATSAPP_TO"]  # e.g. "whatsapp:+9198XXXXXXXX"

MODEL = "claude-sonnet-4-6"

# Target companies — vendors + CCaaS partner/SI ecosystem
TARGET_COMPANIES = [
    "NICE", "Content Guru", "Cisco (Webex Contact Center)", "Google CCAI",
    "Genesys", "Five9", "Amazon Connect", "Talkdesk", "8x8", "Verint",
    "TTEC Digital", "Concentrix", "Teleperformance", "Cognizant",
    "Accenture (CCaaS practice)", "Deloitte Digital", "Webhelp",
    "Sutherland", "Sabio Group", "Cyara"
]

# Leadership signal terms used to filter
LEADERSHIP_TERMS = (
    "Director, Senior Director, VP, Vice President, Head of, "
    "Practice Lead, General Manager, GM, Country Manager, "
    "Managing Director, Partner, Chief"
)

REGION_PREF = os.environ.get("JOB_REGION", "India, APAC, and remote-global")

# ---------------------------------------------------------------------------
# SEARCH + EXTRACT
# ---------------------------------------------------------------------------
def fetch_jobs():
    client = Anthropic(api_key=ANTHROPIC_API_KEY)

    today = datetime.date.today().isoformat()
    prompt = f"""You are a CCaaS executive-search analyst. Today is {today}.

Find CURRENT, OPEN leadership/management job openings in the CCaaS / contact-center
technology space. Use web search across LinkedIn Jobs, company career pages, Indeed,
Naukri, Glassdoor, and Built In.

TARGET EMPLOYERS (vendors + partner/SI ecosystem):
{", ".join(TARGET_COMPANIES)}
Also include any other system integrator or partner company hiring for a CCaaS-focused
leadership role.

SENIORITY FILTER — only include roles at or above:
{LEADERSHIP_TERMS}
Exclude individual-contributor, junior, or non-leadership roles.

ROLE RELEVANCE — must be tied to CCaaS / contact center / CX / Webex CC / CCAI /
managed services / customer experience platforms.

REGION PREFERENCE: prioritize {REGION_PREF}, but include standout global remote roles.

For each role return STRICT JSON only (no prose, no markdown fences), as an array of objects:
[
  {{
    "company": "",
    "title": "",
    "location": "",
    "seniority": "",
    "posted": "",        // approximate date or 'recent'
    "source": "",        // portal name
    "url": "",           // direct link if available
    "why_relevant": ""   // one short line
  }}
]

Return the 12 most relevant, most recent roles. JSON array only."""

    resp = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        tools=[{"type": "web_search_20250305", "name": "web_search"}],
        messages=[{"role": "user", "content": prompt}],
    )

    text = "".join(b.text for b in resp.content if b.type == "text").strip()
    text = text.replace("```json", "").replace("```", "").strip()
    # isolate the JSON array
    start, end = text.find("["), text.rfind("]")
    if start != -1 and end != -1:
        text = text[start:end + 1]
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return []

# ---------------------------------------------------------------------------
# FORMAT FOR WHATSAPP
# ---------------------------------------------------------------------------
def format_message(jobs):
    today = datetime.date.today().strftime("%d %b %Y")
    if not jobs:
        return f"*CCaaS Leadership Jobs — {today}*\n\nNo new matching roles found today."

    lines = [f"*CCaaS Leadership Jobs — {today}*", f"_{len(jobs)} roles_\n"]
    for i, j in enumerate(jobs, 1):
        block = (
            f"*{i}. {j.get('title','?')}*\n"
            f"🏢 {j.get('company','?')}  |  📍 {j.get('location','?')}\n"
            f"🎯 {j.get('seniority','')}  •  🗓 {j.get('posted','recent')}  •  via {j.get('source','')}\n"
        )
        if j.get("why_relevant"):
            block += f"💡 {j['why_relevant']}\n"
        if j.get("url"):
            block += f"🔗 {j['url']}\n"
        lines.append(block)

    msg = "\n".join(lines)
    return msg[:1550] + "\n…(truncated)" if len(msg) > 1550 else msg

# ---------------------------------------------------------------------------
# SEND
# ---------------------------------------------------------------------------
def send_whatsapp(body):
    tw = TwilioClient(TWILIO_SID, TWILIO_TOKEN)
    # WhatsApp body limit ~1600 chars; chunk if needed
    chunks = [body[i:i+1500] for i in range(0, len(body), 1500)] or [body]
    for c in chunks:
        tw.messages.create(from_=TWILIO_WHATSAPP_FROM, to=WHATSAPP_TO, body=c)
    print(f"Sent {len(chunks)} WhatsApp message(s).")

# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------
def main():
    print("Scanning CCaaS leadership roles…")
    jobs = fetch_jobs()
    print(f"Found {len(jobs)} roles.")
    body = format_message(jobs)
    send_whatsapp(body)

if __name__ == "__main__":
    main()
