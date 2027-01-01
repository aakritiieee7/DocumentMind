"""Local English OCR. Replace this function to try another engine."""
import io
import subprocess
from PIL import ImageOps


def recognize(image):
    gray = ImageOps.grayscale(ImageOps.exif_transpose(image))
    buffer = io.BytesIO()
    ImageOps.autocontrast(gray).save(buffer, format="PNG")
    try:
        result = subprocess.run(
            ["tesseract", "stdin", "stdout", "-l", "eng"],
            input=buffer.getvalue(), capture_output=True, check=True, timeout=30,
        )
    except FileNotFoundError as exc:
        raise ValueError("Install Tesseract with English support to read scans.") from exc
    except subprocess.TimeoutExpired as exc:
        raise ValueError("OCR timed out after 30 seconds on one page.") from exc
    except subprocess.CalledProcessError as exc:
        raise ValueError("OCR failed. Check the image and English language data.") from exc
    return result.stdout.decode("utf-8").strip()
