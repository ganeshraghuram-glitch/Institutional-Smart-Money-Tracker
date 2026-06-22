"""Sends the digest to WhatsApp via Twilio, splitting long messages into chunks."""

import os

from twilio.rest import Client

TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_FROM = os.environ.get("TWILIO_WHATSAPP_FROM")
WHATSAPP_TO = os.environ.get("WHATSAPP_TO")

CHUNK_SIZE = 1600


def _split_message(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    """Split text into chunks no longer than chunk_size, breaking on line boundaries."""
    if len(text) <= chunk_size:
        return [text]

    chunks = []
    current = ""
    for line in text.split("\n"):
        candidate = f"{current}\n{line}" if current else line
        if len(candidate) > chunk_size:
            if current:
                chunks.append(current)
            current = line
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks


def send_whatsapp_message(text: str) -> list[str]:
    """Split and send the message via Twilio WhatsApp. Returns list of message SIDs."""
    if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_FROM, WHATSAPP_TO]):
        raise RuntimeError(
            "Missing Twilio env vars: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, "
            "TWILIO_WHATSAPP_FROM, WHATSAPP_TO"
        )

    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    chunks = _split_message(text)
    sids = []

    total = len(chunks)
    for i, chunk in enumerate(chunks, 1):
        body = chunk if total == 1 else f"({i}/{total})\n{chunk}"
        message = client.messages.create(
            from_=TWILIO_WHATSAPP_FROM,
            to=WHATSAPP_TO,
            body=body,
        )
        sids.append(message.sid)

    return sids


if __name__ == "__main__":
    sample = "🧠 Smart Money Tracker test message."
    print(send_whatsapp_message(sample))
