#!/usr/bin/env python3
"""PDF -> текст (локально: pymupdf + OCR-фолбэк) -> заметка в Obsidian. Без облака."""
import sys, os, re, io, shutil, datetime
import pymupdf
# Для OCR-фолбэка нужен бинарь `tesseract` на PATH (см. README). Можно задать путь
# через TESSERACT_CMD, если он не на PATH.

VAULT = os.path.expanduser("~/Documents/Obsidian Vault/PDF")

def ocr_page(page):
    try:
        import pytesseract
        from PIL import Image
        _cmd = os.environ.get("TESSERACT_CMD")
        if _cmd:
            pytesseract.pytesseract.tesseract_cmd = _cmd
        pix = page.get_pixmap(dpi=200)
        return pytesseract.image_to_string(Image.open(io.BytesIO(pix.tobytes("png"))), lang="rus+eng")
    except Exception as e:
        return f"[OCR не удался: {e}]"

def sanitize(s):
    s = re.sub(r"[^\w\-. ]", "_", s, flags=re.UNICODE).strip()
    return s[:80] or "document"

def main():
    if len(sys.argv) < 2:
        print("usage: pdf_to_obsidian.py <pdf> [title]"); sys.exit(1)
    pdf = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(os.path.basename(pdf))[0]
    tess = shutil.which("tesseract") is not None
    doc = pymupdf.open(pdf)
    os.makedirs(VAULT, exist_ok=True)
    parts, ocr_used = [], False
    for i, page in enumerate(doc, 1):
        t = page.get_text("text").strip()
        if len(t) < 20:
            if tess:
                t = ocr_page(page).strip(); ocr_used = True; m = "OCR"
            else:
                t = "[нет текстового слоя — нужен OCR (tesseract не установлен)]"; m = "scan?"
        else:
            m = "text"
        parts.append(f"\n\n---\n### Стр. {i} ({m})\n\n{t}")
    full = "".join(parts).strip()
    np = len(doc); doc.close()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    base = sanitize(title); path = os.path.join(VAULT, base + ".md"); k = 1
    while os.path.exists(path):
        path = os.path.join(VAULT, f"{base} ({k}).md"); k += 1
    front = (f"---\ntitle: {title}\nsource_pdf: {os.path.basename(pdf)}\nimported: {now}\n"
             f"pages: {np}\nextracted: локально (pymupdf{', OCR' if ocr_used else ''})\ntags: [pdf-import]\n---\n\n# {title}\n")
    open(path, "w", encoding="utf-8").write(front + full + "\n")
    print(f"OK note={path}")
    print(f"pages={np} chars={len(full)} ocr={'yes' if ocr_used else 'no'} tesseract={'yes' if tess else 'no'}")
    print("preview:", full[:180].replace("\n", " "))

if __name__ == "__main__":
    main()
