from io import BytesIO
from pathlib import Path
from unittest import TestCase
from PIL import Image

from documentmind.classify import classify
from documentmind.pipeline import analyze, preview

SAMPLES = Path(__file__).resolve().parents[1] / "samples"


class PipelineTests(TestCase):
    def test_samples(self):
        for name, expected in [
            ("certificate.png", ["Certificate"]),
            ("invoice.pdf", ["Invoice"]), ("receipt.png", ["Receipt"]),
            ("resume.pdf", ["Resume"]), ("mixed.pdf", ["Invoice", "Unknown"])
        ]:
            with self.subTest(name=name):
                path = SAMPLES / name
                data = path.read_bytes()
                results = analyze(data, path.suffix)
                self.assertEqual([label for _, label in results], expected)
                for index in range(len(results)):
                    self.assertGreater(preview(data, path.suffix, index).width, 0)

    def test_blank_jpeg(self):
        buffer = BytesIO()
        Image.new("RGB", (200, 200), "white").save(buffer, "JPEG")
        self.assertEqual(analyze(buffer.getvalue(), ".JPEG")[0][1], "Unknown")

    def test_abstains(self):
        for text in ("", "Hello", "Today's lecture covers systems and networks."):
            self.assertEqual(classify(text), "Unknown")

    def test_invalid_upload(self):
        with self.assertRaises(ValueError):
            analyze(b"dummy", ".txt")
