import json
from datetime import datetime


# Save proposal data
def save_proposal(proposal_data, proposal_text):
    file_path = "data/proposals.json"

    new_record = {
        "client_name": proposal_data["client_name"],
        "project_title": proposal_data["project_title"],
        "proposal_text": proposal_text,
        "created_at": str(datetime.now())
    }

    try:
        with open(file_path, "r") as file:
            data = json.load(file)
    except:
        data = []

    data.append(new_record)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)


# Save invoice data
def save_invoice(invoice_data, invoice_text):
    file_path = "data/invoices.json"

    new_record = {
        "client_name": invoice_data["client_name"],
        "project_name": invoice_data["project_name"],
        "hours": invoice_data["hours"],
        "rate": invoice_data["rate"],
        "due_date": invoice_data["due_date"],
        "payment_details": invoice_data["payment_details"],
        "invoice_text": invoice_text,
        "status": "Unpaid",
        "created_at": str(datetime.now())
    }

    try:
        with open(file_path, "r") as file:
            data = json.load(file)
    except:
        data = []

    data.append(new_record)

    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)