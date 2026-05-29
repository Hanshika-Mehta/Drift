REQUIRED_FIELDS = [
    "client_name",
    "project_name",
    "hours",
    "rate",
    "due_date",
    "payment_details"
]

FIELD_QUESTIONS = {
    "client_name": "Who is the client?",
    "project_name": "what is the project name?",
    "hours": "How many hours did you work?",
    "rate": "What is your hourly rate?",
    "due_date": "What is the due date?",
    "payment_details": "What are your payment details?"
}


def get_missing_fields(invoice_data):
    missing = []

    for field in REQUIRED_FIELDS:
        if field not in invoice_data or not invoice_data[field]:
            missing.append(field)

    return missing


def generate_invoice(invoice_data):
    hours = float(invoice_data["hours"])
    rate = float(invoice_data["rate"])

    total = hours * rate

    invoice_text = f"""
    INVOICE

    Client: {invoice_data['client_name']}
    Project: {invoice_data['project_name']}
    Hours: {hours}
    Rate: {rate}
    Due Date: {invoice_data['due_date']}
    Payment Details: {invoice_data['payment_details']}

    Total Amount: {total}
    """

    return invoice_text