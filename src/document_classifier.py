def classify_document(text):

    text = text.lower()

    if "goods receipt" in text or "gr number" in text:
        return "Goods Receipt (GR)"

    elif "delivery manifest" in text or "vehicle number" in text:
        return "Delivery Manifest"

    elif "purchase invoice" in text or "invoice number" in text:
        return "Purchase Invoice"

    else:
        return "Unknown Document"