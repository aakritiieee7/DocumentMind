# Contributing to DocumentMind

Proposed SWOC workflow for maintainer approval. Follow the host organisation's
event rules and contribution policy where applicable.

1. Find an open issue, explain your approach and wait for assignment. Keep one
   active issue at a time. Ask before combining work or adding dependencies.
2. Fork the host repo, sync with main and create a branch such as
   documentmind/123-deskew. Keep changes inside the DocumentMind directory.
3. Follow README.md and run the full test suite from this directory. Add a
   regression test, use fictional samples and keep personal data, API keys,
   model downloads and virtual environments out of commits.
4. Open a PR with the template below. Update the same branch for revisions.

## Pull request template

- Fixes #NUMBER
- What changed and why:
- How to reproduce and test:
- Before/after output or UI screenshot:
- Limitations and new dependencies:

## Maintainer checklist

Confirm scope and assignment, check the diff for secrets and unrelated files,
run the documented tests, reproduce the requested behavior on a fresh example
and record review feedback. After merging, check the linked issue closed.
