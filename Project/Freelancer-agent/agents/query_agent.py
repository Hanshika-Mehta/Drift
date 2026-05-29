import json


def get_unpaid_invoices():
    file_path = "data/invoices.json"

    try:
        with open(file_path, "r") as file:
            invoices = json.load(file)
    except:
        return []

    unpaid = [
        invoice for invoice in invoices
        if invoice["status"] == "Unpaid"
    ]

    return unpaid


def format_unpaid_invoices(unpaid_invoices):
    if not unpaid_invoices:
        return "No unpaid invoices found."

    response = "Unpaid Invoices:\n\n"

    for invoice in unpaid_invoices:
        total = float(invoice["hours"]) * float(invoice["rate"])

        response += f"""
Client: {invoice['client_name']}
Project: {invoice['project_name']}
Amount: {total}
Due Date: {invoice['due_date']}
Status: {invoice['status']}

"""

    return response