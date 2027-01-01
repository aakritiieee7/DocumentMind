# DocumentMind

An English document reader for local use. Upload a PDF, PNG or JPEG to compare
the original page with its extracted text and predicted document type. No API
keys, external inference calls or GPU required.

## Start on macOS

Unzip the project. Open the folder containing app.py in VS Code and start a
terminal there. With Homebrew installed, run:

    brew install python@3.12 tesseract
    bash run.sh

You can skip installing tools you already have. The launcher selects Python
3.11–3.13, creates a local virtual environment, installs dependencies on first
use and starts Streamlit. Open http://127.0.0.1:8501 if a tab does not open.
Use Ctrl+C to stop. Run bash run.sh again to restart.

## Manual setup

Install Tesseract with English data. Ubuntu users can run
sudo apt install tesseract-ocr tesseract-ocr-eng python3-venv.
With Python 3.12 in the project directory:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m streamlit run app.py

On Windows, use .venv\Scripts\activate instead of source and add Tesseract to PATH.
Run tesseract --list-langs and check for eng if OCR fails. Text PDFs work
without Tesseract. If a port is busy, append --server.port=8502 to the manual
Streamlit command. If pip installation fails, verify Python version and network
access. The first setup downloads Python packages.

## First run

Choose Try a sample, select a file and click Analyze document. Switch the page
selector for the mixed PDF. The sample documents are fictional.

| Sample | Expected outcome |
| --- | --- |
| Invoice | Embedded text, Invoice, total INR 1250 |
| Receipt scan | English OCR, Receipt, total INR 250 |
| Resume | Embedded text, Resume |
| Certificate scan | English OCR, Certificate, fictional no-objection certificate |
| Mixed PDF | Page 1 Invoice, page 2 scanned delivery note, Unknown |

Choose Upload a file to try your own local copy. Results are tied to the
current input. Check extracted values against the preview.

## Tests and command line

After setup, with the environment activated:

    python -m unittest discover -s tests -v
    python -m documentmind samples/mixed.pdf

The terminal command only extracts text. Tests require Tesseract with English
data. The app tests exercise sample selection, page changes and, where
supported by Streamlit's test API, file upload.

## Architecture and limitations

- app.py handles Streamlit controls and the current session's result.
- documentmind/pipeline.py processes uploads in a temporary directory, removes
  temporary files after processing and renders one selected preview at a time.
  PDFium operations are serialized for local use.
- extract.py uses PDFium for text and rasterizes pages without embedded text.
  A scanned body with a digital header can therefore be missed.
- ocr.py corrects EXIF orientation and uses grayscale, auto-contrast and local
  English Tesseract. Timeout is 30 seconds per scanned page. OCR can misread
  handwriting, complex layouts and noisy scans.
- classify.py fits a TF-IDF vectorizer on 32 small synthetic snippets in
  examples.csv. It compares each page with the three closest examples per class
  using mean cosine similarity. It returns Unknown for sparse input, a top
  score under 0.23 or a lead under 0.07. These thresholds are heuristic.
  The sample tests verify behavior, not accuracy on real-world documents.
- Inputs are limited to 15 MiB, 25 PDF pages and 16 MP per standalone image.
  Use trusted local documents. Text and uploads can remain in session memory.
  This prototype is for local demos, not public hosting or sensitive records.

See CONTRIBUTING.md and docs/ISSUES.md for the proposed SWOC workflow.
