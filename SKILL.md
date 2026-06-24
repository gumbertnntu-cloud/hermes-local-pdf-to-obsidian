---
name: local-pdf-to-obsidian
description: "Extract text from a PDF fully locally (pymupdf; scanned pages via tesseract OCR) and save a note into an Obsidian vault. Use whenever a PDF arrives — never send the raw PDF to a cloud model."
version: 1.0.0
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [pdf, obsidian, local, privacy, document, ocr]
---

# PDF → Obsidian (local, private)

Use whenever a PDF needs to be read or ingested.

## Principle
The PDF is parsed **entirely locally** (pymupdf; scanned pages fall back to **tesseract OCR**). The raw PDF never goes to a cloud model. The extracted text is saved as a note.

## Use
```bash
<pdf-venv>/bin/python scripts/pdf_to_obsidian.py "<path to pdf>" "<title>"
```
Prints the note path, page count, size and a preview. Then work with that text/note — do **not** attach the raw PDF to a model prompt.

## Result
`~/Documents/Obsidian Vault/PDF/<title>.md` with frontmatter (source, date, pages, extraction method). Set the vault path in `scripts/pdf_to_obsidian.py`. See README for dependencies.

## Privacy
Don't route PDFs through a document viewer/uploader that ships the file to a cloud model — use this script.
