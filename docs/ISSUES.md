# DocumentMind issue drafts for SWOC

These are proposed tasks for [AI-ML-1 issues](https://github.com/gdg-oc-igdtuw/AI-ML-1/issues). The numbers below are for planning only. Use the assigned GitHub issue number in pull requests.

Prefix each title with DocumentMind and add the documentmind label. Each task
needs a reproducible example, tests and any relevant setup notes. These are
drafts for the maintainers to publish. Start with 1–8 and release 9–12 later.

### 1. Show page statistics · good first issue
Add word and character counts to the selected page in app.py. Update on page
change, return zero for blank text and test whitespace behavior.

### 2. Download extracted text · good first issue
Offer a UTF-8 TXT download for all pages in reading order with page headings.
Disable on empty output and test non-ASCII text and page breaks.

### 3. Export results to JSON · easy
Build a serializer for page number, method, predicted type and text. Provide a
download and verify that the mixed sample round-trips without local paths.

### 4. Chunk long text · easy
Create a pure function returning overlapping word windows and page IDs. Reject
negative overlap or overlap at least as large as the window. Test empty input,
the last partial window and reconstruction.

### 5. Denoise scanned images · medium
Add an optional filter before OCR in ocr.py. Provide a synthetic noisy example
and compare extracted text with and without filtering. Preserve the default.

### 6. Deskew tilted scans · medium
Estimate small rotation angles and correct tilted pages without clipping text.
Test both directions and leave blank or upright pages unchanged.

### 7. Evaluate OCR quality · medium
Add a local evaluation command using reference transcripts and character error
rate. Include exact-match, substitution and empty-reference test cases, and
report scores per file plus the aggregate.

### 8. Add Hindi OCR · medium
Support English, Hindi and combined recognition. Detect missing language packs,
provide installation guidance and test one bilingual example. Preserve English
as default. Classification remains English-only.

### 9. Extract invoice fields · medium
Return invoice number, date and amount due with page references. Keep absent
values null. Test a receipt, an invoice and ambiguous totals.

### 10. Read mixed-content pages · hard
Handle PDFs with digital headers and scanned bodies. Preserve reading order and
avoid duplicate text. Add a synthetic regression PDF and keep native-only pages
on the fast path.

### 11. Detect tables · hard
Identify a simple ruled table and return ordered rows and columns. Test merged
or empty cells, a table-free page and fallback behavior for unsupported layouts.

### 12. Search across pages · hard
Depends on issue 4. Rank chunks using local embeddings and display matching
page numbers. Keep dependencies optional and document model size. Verify top
results on several fixed queries and clear indexes when the file changes.
