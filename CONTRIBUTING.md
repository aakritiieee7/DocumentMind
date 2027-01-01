# Contributing to DocumentMind

DocumentMind is intended for the shared `gdg-oc-igdtuw/AI-ML-1` repository. Follow the organisation's SWOC rules and any instructions on your assigned issue.

## Getting started

1. Find a DocumentMind task in [AI-ML-1 issues](https://github.com/gdg-oc-igdtuw/AI-ML-1/issues). Explain your approach and wait for assignment. The ideas in `docs/ISSUES.md` are drafts.
2. Once the project is available in AI-ML-1, fork that repository and clone your fork. Create a branch from the latest upstream `main`, for example `documentmind/123-deskew`.
3. Open the `DocumentMind` folder and follow its README. Keep changes inside this folder unless the issue explicitly requires shared files.

## Testing

Run the following from the folder containing `app.py` after setup. The full suite requires Tesseract with English data.

**macOS and Linux**

```bash
.venv/bin/python -m unittest discover -s tests -v
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Add a regression test for changed behaviour. Use fictional examples. Keep personal documents, credentials, downloaded models and virtual environments out of commits.

## Pull request

Open your PR against `gdg-oc-igdtuw/AI-ML-1` on `main`. Start the title with `DocumentMind:` and use the assigned GitHub issue number in the description.

- Fixes #NUMBER
- What changed and why
- How to reproduce and test
- Before and after output or screenshot, if relevant
- Limitations and new dependencies

Push revisions to the same branch.
