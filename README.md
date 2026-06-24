# local-pdf-to-obsidian

Parse PDFs locally and drop a note into your Obsidian vault. No cloud.

## Requirements
- **pymupdf** — text extraction.
- **pytesseract** + the **tesseract** binary on PATH — OCR fallback for scanned PDFs (install tesseract via your OS package manager, with the language packs you need). If tesseract isn't on PATH, set the `TESSERACT_CMD` environment variable to its full path.
- A Python virtualenv with `pymupdf` and `pytesseract` available.

## Configure
- Set `VAULT` at the top of `scripts/pdf_to_obsidian.py` (default `~/Documents/Obsidian Vault/PDF`).

## Use
```bash
pdf-venv/bin/python scripts/pdf_to_obsidian.py "/path/file.pdf" "My Title"
```

MIT.
