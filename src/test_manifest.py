from manifest_analyzer import analyze_manifest


sample_text = """
NITCO LOGISTICS PVT LTD
DELIVERY MANIFEST

Vehicle Number: TN01AB1234
Driver Details: Ravi Kumar
Destination: Chennai
Material Details: Industrial Chemicals
Quantity: 500 Bags
Document Reference Numbers: GR-2026-001
"""

result = analyze_manifest(sample_text)

print("\n===== DELIVERY MANIFEST DETAILS =====")

for field, value in result.items():
    print(f"{field}: {value}")