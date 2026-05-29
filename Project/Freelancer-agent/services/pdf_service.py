from docx import Document


# Generate invoice document
def generate_invoice_pdf(invoice_data):
    file_name = f"invoice_{invoice_data['client_name']}.docx"

    doc = Document()

    doc.add_heading("Invoice", 0)

    total = float(invoice_data["hours"]) * float(invoice_data["rate"])

    doc.add_paragraph(f"Client: {invoice_data['client_name']}")
    doc.add_paragraph(f"Project: {invoice_data['project_name']}")
    doc.add_paragraph(f"Hours: {invoice_data['hours']}")
    doc.add_paragraph(f"Rate: {invoice_data['rate']}")
    doc.add_paragraph(f"Due Date: {invoice_data['due_date']}")
    doc.add_paragraph(f"Payment Details: {invoice_data['payment_details']}")
    doc.add_paragraph(f"Total Amount: {total}")

    doc.save(file_name)

    return file_name


# Generate proposal document
def generate_proposal_doc(proposal_text, client_name):
    file_name = f"proposal_{client_name}.docx"

    doc = Document()

    doc.add_heading("Project Proposal", 0)

    paragraphs = proposal_text.split("\n")

    for para in paragraphs:
        if para.strip():
            doc.add_paragraph(para)

    doc.save(file_name)

    return file_name