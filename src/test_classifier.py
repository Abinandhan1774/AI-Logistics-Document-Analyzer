from document_classifier import classify_document


sample_text = """
NITCO LOGISTICS PVT LTD
GOODS RECEIPT (GR)

GR Number: GR-2026-001
Date: 24-12-2026
"""

document_type = classify_document(sample_text)

print("Document Type:", document_type)