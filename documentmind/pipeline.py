"""Process temporary uploads without using their original filenames."""
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import RLock

import pypdfium2 as pdfium
from PIL import Image, ImageOps

from .classify import classify
from .extract import extract

# PDFium calls must not run concurrently in Streamlit session threads.
_lock = RLock()


def analyze(data, suffix):
    suffix = suffix.lower()
    if suffix not in (".pdf", ".png", ".jpg", ".jpeg"):
        raise ValueError("Choose a PDF, PNG or JPEG.")
    if len(data) > 15 * 1024**2:
        raise ValueError("Choose a file of 15 MiB or less.")
    with TemporaryDirectory() as folder, _lock:
        path = Path(folder) / ("document" + suffix)
        path.write_bytes(data)
        pages = extract(path)
    return [(page, classify(page.text)) for page in pages]


def preview(data, suffix, index):
    """Render one selected page after analysis."""
    with _lock:
        if suffix.lower() != ".pdf":
            from io import BytesIO
            with Image.open(BytesIO(data)) as source:
                image = ImageOps.exif_transpose(source)
                image.thumbnail((1100, 1400))
                return image.convert("RGB")
        doc = pdfium.PdfDocument(data)
        try:
            page = doc[index]
            try:
                scale = min(1100 / page.get_width(), 1400 / page.get_height(), 3)
                bitmap = page.render(scale=scale)
                try:
                    return bitmap.to_pil().convert("RGB")
                finally:
                    bitmap.close()
            finally:
                page.close()
        finally:
            doc.close()
