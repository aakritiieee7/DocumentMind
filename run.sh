#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
if ! command -v tesseract >/dev/null; then
    echo "Scanned pages need Tesseract. Install with brew install tesseract on macOS."
    echo "Continuing with embedded PDF text support."
fi
if [ ! -x .venv/bin/python ]; then
    for candidate in python3.12 python3.11 python3.13 python3; do
        if command -v "$candidate" >/dev/null && "$candidate" -c 'import sys; sys.exit(not ((3,11) <= sys.version_info[:2] <= (3,13)))'; then
            "$candidate" -m venv .venv
            break
        fi
    done
fi
if [ ! -x .venv/bin/python ]; then
    echo "Install Python 3.12 first. On macOS use brew install python@3.12."
    exit 1
fi
if ! cmp -s requirements.txt .venv/installed.txt; then
    .venv/bin/python -m pip install -r requirements.txt
    cp requirements.txt .venv/installed.txt
fi
exec .venv/bin/python -m streamlit run app.py --server.address=127.0.0.1
