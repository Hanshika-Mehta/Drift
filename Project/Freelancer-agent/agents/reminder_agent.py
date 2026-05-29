import json
from datetime import datetime


def get_latest_unpaid_invoice(client_name):
    file_path = "data/invoices.json"

    try:
        with open(file_path, "r") as file:
            invoices = json.load(file)
    except:
        return None

    client_invoices = [
        invoice for invoice in invoices
        if invoice["client_name"].lower() == client_name.lower()
        and invoice["status"] == "Unpaid"
    ]

    if not client_invoices:
        return None

    return client_invoices[-1]


def get_reminder_tone(days_overdue):
    if days_overdue <= 7:
        return "gentle"
    elif days_overdue <= 21:
        return "firm"
    else:
        return "urgent"


def generate_reminder(invoice):
    due_date = datetime.strptime(
        invoice["due_date"],
        "%Y-%m-%d"
    )

    today = datetime.now()

    days_overdue = (today - due_date).days

    tone = get_reminder_tone(days_overdue)

    reminder_text = f"""
    Payment Reminder ({tone})

    Hi {invoice['client_name']},

    This is a reminder regarding your pending payment for:

    Project: {invoice['project_name']}

    Amount Due:
    {float(invoice['hours']) * float(invoice['rate'])}

    Due Date:
    {invoice['due_date']}

    Days Overdue:
    {days_overdue}

    Kindly process the payment at your earliest convenience.

    Thank you.
    """

    return reminder_text