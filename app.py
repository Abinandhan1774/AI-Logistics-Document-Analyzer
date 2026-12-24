
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent / "src"))

from document_reader import read_pdf
from document_analyzer import analyze_document
from document_classifier import classify_document
from manifest_analyzer import analyze_manifest
from invoice_analyzer import analyze_invoice
from export_excel import export_to_excel


# Page configuration
st.set_page_config(
    page_title="AI Logistics Document Analyzer",
    page_icon="📦",
    layout="wide"
)

# Session state
if "total_analyzed" not in st.session_state:
    st.session_state.total_analyzed = 0

if "last_fields" not in st.session_state:
    st.session_state.last_fields = 0

if "last_status" not in st.session_state:
    st.session_state.last_status = "Waiting"


# Dashboard heading
st.title("📦 AI Logistics Document Analyzer")

st.write(
    "An intelligent application to identify, "
    "analyze and extract logistics document details."
)

st.divider()

# Dashboard metrics
st.subheader("📊 Logistics Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Documents Analyzed",
        st.session_state.total_analyzed
    )

with col2:
    st.metric(
        "Supported Document Types",
        "3"
    )

with col3:
    st.metric(
        "Last Analysis Status",
        st.session_state.last_status
    )

st.divider()

# Supported documents
st.subheader("📁 Supported Documents")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("📄 Goods Receipt (GR)")

with col2:
    st.info("🚚 Delivery Manifest")

with col3:
    st.info("🧾 Purchase Invoice")

st.divider()

# PDF upload
st.subheader("📤 Upload Logistics Document")

uploaded_file = st.file_uploader(
    "Choose your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    if st.button("🔍 Analyze Document", type="primary"):

        try:
            with st.spinner("Analyzing document..."):

                extracted_text = read_pdf(uploaded_file)

                document_type = classify_document(extracted_text)

                if document_type == "Goods Receipt (GR)":
                    result = analyze_document(extracted_text)

                elif document_type == "Delivery Manifest":
                    result = analyze_manifest(extracted_text)

                elif document_type == "Purchase Invoice":
                    result = analyze_invoice(extracted_text)

                else:
                    result = None

            st.subheader("📋 Document Classification")

            st.info(f"Detected Document Type: {document_type}")

            if result:

                st.subheader("📑 Extracted Document Details")

                st.table([
                    {"Field": key, "Value": value}
                    for key, value in result.items()
                ])

                # Export Excel report
                export_to_excel(result)

                excel_path = Path("output/logistics_report.xlsx")

                with open(excel_path, "rb") as file:

                    st.download_button(
                        label="⬇️ Download Excel Report",
                        data=file,
                        file_name="logistics_report.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

                # Update dashboard metrics
                st.session_state.total_analyzed += 1
                st.session_state.last_fields = len(result)
                st.session_state.last_status = "Success"

                st.success("Document analysis completed successfully!")

                st.metric(
                    "Fields Extracted",
                    st.session_state.last_fields
                )

            else:
                st.session_state.last_status = "Unsupported"
                st.warning("This document type is not supported yet.")

        except Exception as error:
            st.session_state.last_status = "Failed"
            st.error(f"An error occurred: {error}")

st.divider()

st.caption(
    "AI Logistics Document Analyzer | Built with Python and Streamlit"
)
