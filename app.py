"""Run from the project directory with python -m streamlit run app.py."""
from hashlib import sha256
from pathlib import Path
import shutil

import pypdfium2 as pdfium
import streamlit as st
from PIL import Image

from documentmind.pipeline import analyze, preview

SAMPLES = Path(__file__).parent / "samples"
EXAMPLES = {
    "Invoice": "invoice.pdf",
    "Receipt scan": "receipt.png",
    "Resume": "resume.pdf",
    "Certificate scan": "certificate.png",
    "Mixed PDF": "mixed.pdf",
}
st.set_page_config(page_title="DocumentMind", layout="wide")
st.markdown("""<style>
.block-container {max-width:1180px;padding-top:3.75rem}
h1 {letter-spacing:-.045em;color:#124e45}
h3 {letter-spacing:-.025em}
[data-testid="stCode"] pre {line-height:1.65}
[data-testid="stImage"] {max-height:65vh;overflow:auto}
[data-testid="stImage"] img {border:1px solid #dce6e3;border-radius:8px}
</style>""", unsafe_allow_html=True)
st.title("DocumentMind")
st.caption("English document reader  ·  PDF, PNG or JPEG  ·  Up to 15 MB")
with st.container(border=True):
    source = st.radio("Source", ["Try a sample", "Upload a file"],
                      horizontal=True, label_visibility="collapsed")
    field, action = st.columns([3, 1], vertical_alignment="center")
    if source == "Try a sample":
        name = EXAMPLES[field.selectbox("Sample document", list(EXAMPLES), label_visibility="collapsed")]
        data = (SAMPLES / name).read_bytes()
    else:
        file = field.file_uploader("Choose a document", type=["pdf", "jpg", "jpeg", "png"],
                                help="Up to 15 MiB, 25 PDF pages or 16 MP per image.")
        if file is None:
            st.session_state.pop("result", None)
            st.stop()
        name, data = file.name, file.getvalue()
    suffix = Path(name).suffix.lower()
    key = sha256(data).hexdigest() + suffix
    if st.session_state.get("result", (None,))[0] != key:
        st.session_state.pop("result", None)
        st.session_state.pop("page", None)
    if not shutil.which("tesseract"):
        st.warning("Scans need Tesseract. On macOS run brew install tesseract and restart the app. Text PDFs still work.")
    if action.button("Analyze document", type="primary", width="stretch"):
        try:
            with st.spinner("Reading pages and classifying text…"):
                st.session_state.result = (key, analyze(data, suffix))
        except (ValueError, OSError, Image.DecompressionBombError, pdfium.PdfiumError) as error:
            st.error(f"Could not read this document. {error}")
if "result" in st.session_state:
    results = st.session_state.result[1]
    selected = 1
    if len(results) > 1:
        selected = st.selectbox("Page", range(1, len(results) + 1), key="page")
    page, label = results[selected - 1]
    left, right = st.columns(2, gap="medium", border=True)
    with left:
        st.subheader("Original")
        st.caption(f"Page {selected} of {len(results)}")
        try:
            st.image(preview(data, suffix, selected - 1), width="stretch")
        except (OSError, ValueError, pdfium.PdfiumError, ZeroDivisionError):
            st.warning("Preview unavailable. You can still read the extracted text.")
    with right:
        st.subheader("Extracted text")
        method = "English OCR" if page.method == "ocr" else "Embedded text"
        color = "gray" if label == "Unknown" else "green"
        st.markdown(f":{color}-badge[Predicted: {label}] &nbsp; {method}")
        if label == "Unknown":
            st.caption("No clear match for an invoice, receipt, resume or certificate.")
        if page.text:
            st.code(page.text, language=None, wrap_lines=True, height=420)
        else:
            st.info("No readable text found on this page.")
        st.caption("Check names and numbers against the original.")
