# DocumentMind

DocumentMind reads English text from PDFs and photos, then predicts whether each page is an **invoice, receipt, resume or certificate**. If the model cannot identify a page reliably, it shows **Unknown**.

## Features

- Compare the original page and extracted text side by side.
- Read digital PDFs directly and use Tesseract OCR for scanned pages and images.
- Try fictional samples or upload a PDF, PNG or JPEG up to 15 MiB.

## Tech stack

Python, Streamlit, PDFium, Pillow, Tesseract OCR and scikit-learn. The classifier uses TF-IDF and cosine similarity. No API key or GPU is required.

## Run locally

Open the `DocumentMind` folder containing `app.py` in your terminal. From the root of AI-ML-1, run `cd DocumentMind`.

Use Python 3.11–3.13. For scans, install Tesseract with English language data. You can try the **Invoice** sample without OCR.

**macOS** (with Homebrew)

```bash
brew install python@3.12 tesseract
bash run.sh
```

**Ubuntu / Debian**

```bash
sudo apt update
sudo apt install python3-venv tesseract-ocr tesseract-ocr-eng
bash run.sh
```

**Windows** (PowerShell)

Install Python 3.12 and add the folder containing `tesseract.exe` to your Path. Reopen the terminal, then run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local address printed in your terminal. Select **Try a sample → Mixed PDF → Analyze document** to see embedded text on page 1 and OCR on page 2.

If scans fail, run `tesseract --list-langs` and check that `eng` appears. Verify names, dates and amounts against the original, especially in photographs.

## Contributing

Look for **DocumentMind** in [AI-ML-1 issues](https://github.com/gdg-oc-igdtuw/AI-ML-1/issues). Comment on the issue and wait for assignment before starting. See `CONTRIBUTING.md` in this folder for testing and pull request instructions.

**Project mentor:** Aakriti Rajhans
