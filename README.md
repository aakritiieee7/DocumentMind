# DocumentMind

Read a PDF or photo, compare the extracted text with the original, and see what kind of document each page contains. DocumentMind runs locally with Python and Streamlit. No API key or GPU is needed.

**[Get the code](#setup)** · [macOS](#macos) · [Windows](#windows) · [Linux](#linux)

[Try a sample](#try-a-sample) · [Explore the code](#project-structure) · [Contribute](#contributing) · [Get help](#troubleshooting)

## Features

- **PDFs and scans.** Read embedded PDF text directly. For images and PDF pages without embedded text, run English OCR with Tesseract.
- **Page-by-page predictions.** Identify invoices, receipts, resumes and certificates. Pages without a clear match show **Unknown**.
- **Side-by-side review.** Check the original against the extracted text, including names, dates and amounts that OCR can misread.

**On a phone or tablet?** You can [browse the samples](samples/), [read the code](documentmind/) and [explore contribution ideas](docs/ISSUES.md) here on GitHub. The app runs on a computer. Its local address only works on the device running Streamlit.

## Setup

[Download the ZIP](https://github.com/aakritiieee7/DocumentMind/archive/refs/heads/main.zip) and extract it, or clone the repository with Git.

```bash
git clone https://github.com/aakritiieee7/DocumentMind.git
cd DocumentMind
```

**Already downloaded it?** Open the folder containing `app.py` in VS Code. Choose **Terminal → New Terminal** and follow just your operating system's steps below.

Use Python **3.11–3.13**. The first run needs internet access to install dependencies. Tesseract is only needed for scans, images and the full test suite.

### macOS

With [Homebrew](https://brew.sh/) installed, run the following in the project folder. Skip the first command if you already have Python and Tesseract.

```bash
brew install python@3.12 tesseract
bash run.sh
```

**Without Homebrew**, install [Python 3.12 for macOS](https://www.python.org/downloads/macos/) and run `bash run.sh`. Start with the **Invoice** sample. Scans need a separate [Tesseract installation](https://tesseract-ocr.github.io/tessdoc/Installation.html).

[Open the app](#try-a-sample) · [Back to top](#documentmind)

### Windows

Install [Python 3.12 for Windows](https://www.python.org/downloads/windows/) with the Python launcher. For scans, follow the [Tesseract Windows instructions](https://tesseract-ocr.github.io/tessdoc/Installation.html), include English language data and add the folder containing `tesseract.exe` to your user Path. Reopen VS Code after changing Path.

In **PowerShell**, run these commands from the project folder. No activation script is needed.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

To restart, repeat only the last command.

[Open the app](#try-a-sample) · [Back to top](#documentmind)

### Linux

On Ubuntu or Debian with Python 3.11–3.13, run:

```bash
sudo apt update
sudo apt install python3-venv tesseract-ocr tesseract-ocr-eng
bash run.sh
```

On other distributions, install Python with virtual environment support, Tesseract and English language data using your package manager. Then run `bash run.sh`.

## Try a sample

1. Open [localhost:8501](http://127.0.0.1:8501) on the computer running the app.
2. Choose **Try a sample → Invoice → Analyze document**. Look for **Invoice** and a total of **INR 1250**.
3. Select **Certificate scan** and analyze again. Look for **English OCR** and **Certificate**.
4. Try **Mixed PDF** and switch to page 2. The delivery note should show **Unknown** because it falls outside the four supported types.

You can also try the [receipt scan](samples/receipt.png) and [resume](samples/resume.pdf). All examples are fictional.

To try your own document, select **Upload a file**. Use a trusted PDF, PNG or JPEG up to **15 MiB**, with at most **25 PDF pages** or **16 megapixels** per standalone image. Avoid sensitive records. Temporary files are removed after processing, but uploads and text can remain in session memory.

Press **Ctrl+C** in the terminal to stop. On macOS and Linux, restart with `bash run.sh`.

## Project structure

Follow a document through the code:

1. [app.py](app.py) displays the upload controls, page preview and prediction.
2. [pipeline.py](documentmind/pipeline.py) handles temporary files and coordinates processing.
3. [extract.py](documentmind/extract.py) uses PDFium to read embedded text or render a page for OCR.
4. [ocr.py](documentmind/ocr.py) uses Pillow to correct image orientation and contrast, then runs Tesseract.
5. [classify.py](documentmind/classify.py) compares the extracted text with [32 fictional examples](documentmind/examples.csv) using scikit-learn.

<details>
<summary>How predictions work and where they can fail</summary>

The classifier uses TF-IDF features and averages the three highest cosine similarities for each class. It returns **Unknown** for sparse input, a top score below 0.23 or a lead below 0.07 over the runner-up. These are heuristic thresholds. The sample tests do not establish real-world accuracy.

A PDF page with a digital header and a scanned body can lose the body because any embedded text skips OCR. Tesseract has a 30-second timeout per page and may struggle with handwriting, tilted photos and complex layouts.

</details>

## Contributing

New to the project? Start with [page statistics or text export](docs/ISSUES.md). These are proposed tasks. Check [open issues](https://github.com/aakritiieee7/DocumentMind/issues) for available work and read the [contribution guide](CONTRIBUTING.md) before starting.

- Fork the repository, explain your approach and wait for assignment.
- Include a fictional example and a regression test. Keep personal documents and credentials out of commits.
- Run the [tests](tests/) and link your issue in the pull request.

### Run tests

From the project folder after setup, use the commands for your platform. The first command runs the suite. The second extracts text from the mixed PDF without opening Streamlit.

**macOS and Linux**

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m documentmind samples/mixed.pdf
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m documentmind samples/mixed.pdf
```

## Troubleshooting

**PDFs work, but scans fail.** Run these in the same terminal you use to start the app:

```bash
tesseract --version
tesseract --list-langs
```

If the command is missing, check your platform's setup above. If `eng` is missing, install English language data. Restart the app and try **Receipt scan** again.

**Cannot find app.py or run.sh.** Open the folder that contains [app.py](app.py), [run.sh](run.sh) and [requirements.txt](requirements.txt) together. A ZIP may extract into a nested folder.

**Port 8501 is busy.** Stop the earlier app with **Ctrl+C**, or run the Streamlit command below and open [localhost:8502](http://127.0.0.1:8502).

- macOS or Linux: `.venv/bin/python -m streamlit run app.py --server.port=8502`
- Windows: `.\.venv\Scripts\python.exe -m streamlit run app.py --server.port=8502`

---

Maintained by [Aakriti Rajhans](https://github.com/aakritiieee7) · [Back to top](#documentmind)
