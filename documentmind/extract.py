"""Extract locally, routing each PDF page independently."""
from dataclasses import dataclass
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image
from .ocr import recognize


@dataclass(frozen=True)
class Page:
    number: int
    method: str
    text: str


def read_page(page, number):
    text_page = page.get_textpage()
    try:
        text = text_page.get_text_bounded().strip()
    finally:
        text_page.close()
    if text:
        return Page(number, "embedded", text)
    width, height = page.get_size()
    if min(width, height) <= 0:
        raise ValueError("Invalid page dimensions.")
    scale = min(3, 3200 / max(width, height))
    bitmap = page.render(scale=scale)
    try:
        return Page(number, "ocr", recognize(bitmap.to_pil()))
    finally:
        bitmap.close()


def extract(path):
    path = Path(path)
    if not 0 < path.stat().st_size <= 15 * 1024**2:
        raise ValueError("File must be nonempty and at most 15 MiB.")
    if path.suffix.lower() == ".pdf":
        try:
            doc = pdfium.PdfDocument(str(path))
            try:
                if not 1 <= len(doc) <= 25:
                    raise ValueError("Choose a PDF with 1 to 25 pages.")
                pages = []
                for index in range(len(doc)):
                    page = doc[index]
                    try:
                        pages.append(read_page(page, index + 1))
                    finally:
                        page.close()
                return pages
            finally:
                doc.close()
        except pdfium.PdfiumError as exc:
            raise ValueError("Cannot read PDF. Check for corruption or encryption.") from exc
    if path.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        raise ValueError("Choose a PDF, PNG or JPEG.")
    with Image.open(path, formats=["PNG", "JPEG"]) as image:
        if image.width * image.height > 16_000_000:
            raise ValueError("Choose an image of at most 16 megapixels.")
        return [Page(1, "ocr", recognize(image))]
