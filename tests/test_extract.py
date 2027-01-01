from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from documentmind.extract import extract

SAMPLES = Path(__file__).resolve().parents[1] / "samples"


class ExtractionTests(TestCase):
    def test_embedded_skips_ocr(self):
        with patch("documentmind.extract.recognize") as ocr:
            page, = extract(SAMPLES / "invoice.pdf")
            ocr.assert_not_called()
            self.assertIn("DM-101", page.text)

    def test_mixed(self):
        pages = extract(SAMPLES / "mixed.pdf")
        self.assertEqual([(p.number, p.method) for p in pages],
                         [(1, "embedded"), (2, "ocr")])
        self.assertIn("1250", pages[0].text)
        self.assertIn("12345", pages[1].text)

    def test_png(self):
        page, = extract(SAMPLES / "delivery.png")
        self.assertIn("DELIVERY", page.text.upper())

    def test_invalid_inputs(self):
        with TemporaryDirectory() as temp:
            for name, data in [("empty.pdf", b""), ("invalid.pdf", b"broken"),
                               ("file.txt", b"hello"), ("bad.png", b"broken")]:
                with self.subTest(name=name):
                    path = Path(temp) / name
                    path.write_bytes(data)
                    with self.assertRaises((ValueError, OSError)):
                        extract(path)

    def test_missing_engine(self):
        with patch("documentmind.ocr.subprocess.run", side_effect=FileNotFoundError):
            with self.assertRaisesRegex(ValueError, "Install Tesseract"):
                extract(SAMPLES / "delivery.png")
