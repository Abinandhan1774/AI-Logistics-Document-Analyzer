import re


def analyze_document(text):

    fields = {
        "GR Number": r"GR Number:\s*(.*)",
        "Date": r"Date:\s*(.*)",
        "Consignor": r"Consignor:\s*(.*)",
        "Material Name": r"Material Name:\s*(.*)",
        "Received Quantity": r"Received Quantity:\s*(.*)",
        "Supplier Details": r"Supplier Details:\s*(.*)",
        "Material Condition": r"Material Condition:\s*(.*)",
        "Remarks": r"Remarks:\s*(.*)"
    }

    extracted_data = {}

    for field, pattern in fields.items():

        match = re.search(pattern, text)

        if match:
            extracted_data[field] = match.group(1).strip()
        else:
            extracted_data[field] = "Not Found"

    return extracted_data