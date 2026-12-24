import re


def analyze_invoice(text):

    fields = {
        "Invoice Number": r"Invoice Number:\s*(.*)",
        "Invoice Date": r"Invoice Date:\s*(.*)",
        "Supplier Name": r"Supplier Name:\s*(.*)",
        "Material Name": r"Material Name:\s*(.*)",
        "Quantity": r"Quantity:\s*(.*)",
        "Unit Price": r"Unit Price:\s*(.*)",
        "Total Amount": r"Total Amount:\s*(.*)",
        "Payment Status": r"Payment Status:\s*(.*)"
    }

    extracted_data = {}

    for field, pattern in fields.items():

        match = re.search(pattern, text)

        if match:
            extracted_data[field] = match.group(1).strip()
        else:
            extracted_data[field] = "Not Found"

    return extracted_data