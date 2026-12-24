from invoice_analyzer import analyze_invoice

with open("data/sample_invoice.txt", "r") as file:
    sample_text = file.read()

result = analyze_invoice(sample_text)

print("\n===== PURCHASE INVOICE DETAILS =====")

for field, value in result.items():
    print(f"{field}: {value}")