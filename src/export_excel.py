import pandas as pd


def export_to_excel(data):

    df = pd.DataFrame([data])

    output_file = "output/logistics_report.xlsx"

    df.to_excel(output_file, index=False)

    print(f"\nExcel report saved successfully: {output_file}")