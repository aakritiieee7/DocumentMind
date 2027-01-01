# DocumentMind contribution guide by difficulty

Check [AI-ML-1 issues](https://github.com/gdg-oc-igdtuw/AI-ML-1/issues) for availability and assignment. Use the GitHub issue number in your pull request. Include a reproducible example, tests and any new setup steps.

## Show page statistics · good first issue
Add word and character counts to the selected page in app.py. Update on page
change, return zero for blank text and test whitespace behavior.

## Download extracted text · good first issue
Offer a UTF-8 TXT download for all pages in reading order with page headings.
Disable on empty output and test non-ASCII text and page breaks.

## Export results to JSON · easy
Build a serializer for page number, method, predicted type and text. Provide a
download and verify that the mixed sample round-trips without local paths.

## Chunk long text · easy
Create a pure function returning overlapping word windows and page IDs. Reject
negative overlap or overlap at least as large as the window. Test empty input,
the last partial window and reconstruction.

## Denoise scanned images · medium
Add an optional filter before OCR in ocr.py. Provide a synthetic noisy example
and compare extracted text with and without filtering. Preserve the default.

## Deskew tilted scans · medium
Estimate small rotation angles and correct tilted pages without clipping text.
Test both directions and leave blank or upright pages unchanged.

## Evaluate OCR quality · medium
Add a local evaluation command using reference transcripts and character error
rate. Include exact-match, substitution and empty-reference test cases, and
report scores per file plus the aggregate.

## Add Hindi OCR · medium
Support English, Hindi and combined recognition. Detect missing language packs,
provide installation guidance and test one bilingual example. Preserve English
as default. Classification remains English-only.

## Extract invoice fields · medium
Return invoice number, date and amount due with page references. Keep absent
values null. Test a receipt, an invoice and ambiguous totals.

## Read mixed-content pages · hard
Handle PDFs with digital headers and scanned bodies. Preserve reading order and
avoid duplicate text. Add a synthetic regression PDF and keep native-only pages
on the fast path.

## Detect tables · hard
Identify a simple ruled table and return ordered rows and columns. Test merged
or empty cells, a table-free page and fallback behavior for unsupported layouts.

## Search across pages · hard
Requires the text chunking feature. Rank chunks using local embeddings and display matching
page numbers. Keep dependencies optional and document model size. Verify top
results on several fixed queries and clear indexes when the file changes.
