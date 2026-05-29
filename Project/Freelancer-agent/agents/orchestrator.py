"""
orchestrator.py
Multi-turn conversation state machine that routes user messages
to the correct agent and collects required fields conversationally.

Session-state keys managed here (stored in st.session_state):
  current_intent   : str | None  — active intent being handled
  collected_data   : dict        — fields gathered so far for current intent
  awaiting_field   : str | None  — next field we're waiting for
"""

import sys
import os

# Ensure project root is on sys.path so agent/service imports resolve
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

# Fix working directory so relative file reads (data/, prompts/) work
os.chdir(_PROJECT_ROOT)

from agents.intent_agent import detect_intent
from agents.proposal_agent import (
    REQUIRED_FIELDS as PROPOSAL_FIELDS,
    FIELD_QUESTIONS as PROPOSAL_QUESTIONS,
    get_missing_fields as proposal_missing,
    generate_proposal,
)
from agents.invoice_agent import (
    REQUIRED_FIELDS as INVOICE_FIELDS,
    FIELD_QUESTIONS as INVOICE_QUESTIONS,
    get_missing_fields as invoice_missing,
    generate_invoice,
)
from agents.reminder_agent import get_latest_unpaid_invoice, generate_reminder
from agents.query_agent import get_unpaid_invoices, format_unpaid_invoices
from services.storage_service import save_proposal, save_invoice
from services.gmail_service import send_email


# ── Response type constants ────────────────────────────────────────────────────
RESP_TEXT = "text"
RESP_INVOICE = "invoice"
RESP_PROPOSAL = "proposal"
RESP_REMINDER = "reminder"
RESP_QUERY = "query"


def _make(resp_type: str, text: str, data: dict = None) -> dict:
    return {"type": resp_type, "text": text, "data": data or {}}


# ── Public entry point ─────────────────────────────────────────────────────────

def handle_message(user_input: str, state) -> dict:
    """
    Process a single user message given the current session state.

    Args:
        user_input : raw string typed by the user.
        state      : st.session_state (dict-like) with keys:
                     current_intent, collected_data, awaiting_field

    Returns:
        dict with keys  type | text | data
    """
    waiting = state.get("awaiting_field")

    # ── Mid-turn: collecting invoice / proposal fields ─────────────────────────
    if waiting and state.get("current_intent") in ("invoice", "proposal"):
        state["collected_data"][waiting] = user_input.strip()
        state["awaiting_field"] = None
        return _continue_collection(state)

    # ── Mid-turn: waiting for reminder client name ─────────────────────────────
    if waiting == "__reminder_client__":
        state["awaiting_field"] = None
        return _run_reminder_step1(user_input.strip(), state)

    # ── Mid-turn: waiting for recipient email (before sending reminder) ────────
    if waiting == "__reminder_email__":
        recipient = user_input.strip()
        state["awaiting_field"] = None
        return _send_reminder(recipient, state)

    # ── Fresh message — detect intent ──────────────────────────────────────────
    raw_intent = detect_intent(user_input)
    # Normalise: strip whitespace/punctuation and lowercase so GPT quirks
    # like "proposal." or "Proposal\n" still match correctly.
    intent = raw_intent.strip().lower().strip(".,!?;:")
    # Also do a keyword-in check as a fallback for verbose responses
    if intent not in ("invoice", "proposal", "reminder", "query", "general"):
        for kw in ("invoice", "proposal", "reminder", "query"):
            if kw in intent:
                intent = kw
                break
        else:
            intent = "general"

    # Reset any in-progress flow
    state["collected_data"] = {}
    state["awaiting_field"] = None

    if intent == "invoice":
        state["current_intent"] = "invoice"
        _prefill_client(user_input, state)
        return _continue_collection(state)

    elif intent == "proposal":
        state["current_intent"] = "proposal"
        _prefill_client(user_input, state)
        return _continue_collection(state)

    elif intent == "reminder":
        client_name = _extract_client(user_input)
        if client_name:
            return _run_reminder_step1(client_name, state)
        else:
            state["current_intent"] = "reminder"
            state["awaiting_field"] = "__reminder_client__"
            return _make(RESP_TEXT, "Sure! Which client should I send the payment reminder for?")

    elif intent == "query":
        state["current_intent"] = None
        unpaid = get_unpaid_invoices()
        formatted = format_unpaid_invoices(unpaid)
        return _make(RESP_QUERY, formatted, {"invoices": unpaid})

    else:  # general
        state["current_intent"] = None
        return _make(RESP_TEXT, (
            "👋 I'm Flow, your Drift assistant! Here's what I can do:\n\n"
            "• **Create an invoice** — say \"create an invoice for [client]\"\n"
            "• **Write a proposal** — say \"generate a proposal for [client]\"\n"
            "• **Send a reminder** — say \"send reminder to [client]\"\n"
            "• **View unpaid invoices** — say \"show unpaid invoices\"\n\n"
            "What would you like to do today?"
        ))


# ── Field collection helpers ───────────────────────────────────────────────────

def _continue_collection(state) -> dict:
    """Ask for the next missing field or finalize if all collected."""
    intent = state["current_intent"]

    if intent == "invoice":
        missing = invoice_missing(state["collected_data"])
        if missing:
            next_field = missing[0]
            state["awaiting_field"] = next_field
            return _make(RESP_TEXT, INVOICE_QUESTIONS[next_field])
        return _finalize_invoice(state)

    elif intent == "proposal":
        missing = proposal_missing(state["collected_data"])
        if missing:
            next_field = missing[0]
            state["awaiting_field"] = next_field
            return _make(RESP_TEXT, PROPOSAL_QUESTIONS[next_field])
        return _finalize_proposal(state)

    return _make(RESP_TEXT, "Something went wrong. Please try again.")


def _finalize_invoice(state) -> dict:
    # Snapshot data first, then clear state AFTER compute is done
    data = dict(state["collected_data"])

    invoice_text = generate_invoice(data)
    save_invoice(data, invoice_text)

    # Clear only after successful generation
    state["current_intent"] = None
    state["collected_data"] = {}
    state["awaiting_field"] = None

    total = float(data["hours"]) * float(data["rate"])
    msg = (
        f"✅ Invoice created and saved!\n\n"
        f"**Client:** {data['client_name']}\n"
        f"**Project:** {data['project_name']}\n"
        f"**Hours:** {data['hours']} hrs @ ${float(data['rate']):,.2f}/hr\n"
        f"**Total Due:** ${total:,.2f}\n"
        f"**Due Date:** {data['due_date']}\n"
        f"**Payment to:** {data['payment_details']}"
    )
    return _make(RESP_INVOICE, msg, {
        "invoice_data": data,
        "invoice_text": invoice_text,
        "total": total,
    })


def _finalize_proposal(state) -> dict:
    # Snapshot data first, then clear state AFTER OpenAI call completes
    data = dict(state["collected_data"])

    proposal_text = generate_proposal(data)
    save_proposal(data, proposal_text)

    # Clear only after successful generation
    state["current_intent"] = None
    state["collected_data"] = {}
    state["awaiting_field"] = None

    return _make(RESP_PROPOSAL, "✅ Proposal generated and saved!", {
        "proposal_data": data,
        "proposal_text": proposal_text,
    })


# ── Reminder helpers ───────────────────────────────────────────────────────────

def _run_reminder_step1(client_name: str, state) -> dict:
    """Look up the invoice, generate reminder text, then ask for recipient email."""
    invoice = get_latest_unpaid_invoice(client_name)
    if not invoice:
        state["current_intent"] = None
        return _make(RESP_TEXT,
            f"⚠️ No unpaid invoices found for **{client_name}**.\n"
            "Check the spelling or say \"show unpaid invoices\" to see all."
        )

    reminder_text = generate_reminder(invoice)
    total = float(invoice["hours"]) * float(invoice["rate"])

    # Store reminder payload in state so we can send it once we have the email
    state["collected_data"] = {
        "client_name": client_name,
        "reminder_text": reminder_text,
        "invoice": invoice,
        "total": total,
    }
    state["awaiting_field"] = "__reminder_email__"
    state["current_intent"] = "reminder"

    preview_msg = (
        f"📋 Here's the reminder I'll send for **{client_name}** "
        f"(${total:,.2f} overdue):\n\n"
        f"---\n{reminder_text.strip()}\n---\n\n"
        "What email address should I send this to?"
    )
    return _make(RESP_TEXT, preview_msg, {
        "reminder_text": reminder_text,
        "invoice": invoice,
        "total": total,
    })


def _send_reminder(recipient_email: str, state) -> dict:
    """Send the reminder email using gmail_service."""
    payload = state.get("collected_data", {})
    reminder_text = payload.get("reminder_text", "")
    client_name = payload.get("client_name", "Client")
    total = payload.get("total", 0)

    state["current_intent"] = None
    state["collected_data"] = {}

    try:
        subject = f"Payment Reminder – {client_name}"
        send_email(recipient_email, subject, reminder_text)
        msg = (
            f"✅ Reminder sent to **{recipient_email}** successfully!\n\n"
            f"**Client:** {client_name}\n"
            f"**Amount Due:** ${total:,.2f}"
        )
        return _make(RESP_REMINDER, msg, {
            "client_name": client_name,
            "recipient": recipient_email,
            "reminder_text": reminder_text,
            "total": total,
            "sent": True,
        })
    except Exception as e:
        return _make(RESP_TEXT,
            f"⚠️ Could not send email to **{recipient_email}**.\n\n"
            f"Error: `{str(e)}`\n\n"
            "Please check your Gmail credentials in `.env`."
        )


# ── Utility helpers ────────────────────────────────────────────────────────────

def _prefill_client(message: str, state) -> None:
    """If the message contains 'for [Name]', pre-fill client_name.
    Captures the full name after the trigger phrase (e.g. 'acme group'
    instead of just 'acme').
    """
    lower = message.lower()
    for phrase in ["for ", "client: ", "client "]:
        if phrase in lower:
            idx = lower.find(phrase) + len(phrase)
            # Take everything after the phrase, strip trailing punctuation
            candidate = message[idx:].strip().strip(".,!?")
            if candidate and len(candidate) > 1:
                state["collected_data"]["client_name"] = candidate
            break


def _extract_client(message: str) -> str | None:
    """Try to extract client name from reminder phrasing."""
    lower = message.lower()
    for phrase in ["reminder to ", "remind ", "reminder for ", "for client ", "to "]:
        if phrase in lower:
            idx = lower.find(phrase) + len(phrase)
            parts = message[idx:].strip().split()
            if parts:
                candidate = parts[0].strip(".,!?")
                if candidate and len(candidate) > 1:
                    return candidate
    return None
