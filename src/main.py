from document_reader import read_pdf
from document_analyzer import analyze_document
from export_excel import export_to_excel


if __name__ == "__main__":

    file_path = "data/sample_gr.pdf"

    # Read PDF
    text = read_pdf(file_path)

    # Analyze document
    result = analyze_document(text)

    # Display extracted information
    print("\n===== LOGISTICS DOCUMENT ANALYZER =====")

    for field, value in result.items():
        print(f"{field}: {value}")

    # Export information to Excel
    export_to_excel(result)