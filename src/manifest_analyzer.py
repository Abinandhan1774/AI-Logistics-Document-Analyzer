import re


def analyze_manifest(text):

    fields = {
        "Vehicle Number": r"Vehicle Number:\s*(.*)",
        "Driver Details": r"Driver Details:\s*(.*)",
        "Destination": r"Destination:\s*(.*)",
        "Material Details": r"Material Details:\s*(.*)",
        "Quantity": r"Quantity:\s*(.*)",
        "Document Reference Numbers": r"Document Reference Numbers:\s*(.*)"
    }

    extracted_data = {}

    for field, pattern in fields.items():

        match = re.search(pattern, text)

        if match:
            extracted_data[field] = match.group(1).strip()
        else:
            extracted_data[field] = "Not Found"

    return extracted_data