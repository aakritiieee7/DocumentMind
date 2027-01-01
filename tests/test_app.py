from pathlib import Path
from unittest import TestCase
from streamlit.testing.v1 import AppTest


class AppTests(TestCase):
    def test_sample_flow(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"),
                                default_timeout=45).run()
        self.assertFalse(app.exception)
        app.button[0].click().run()
        self.assertIn("1250", app.code[0].value)
        app.selectbox[0].select("Mixed PDF").run()
        self.assertFalse(app.code)
        app.button[0].click().run()
        app.selectbox[1].select(2).run()
        self.assertIn("12345", app.code[0].value)
        app.radio[0].set_value("Upload a file").run()
        self.assertFalse(app.code)
        self.assertFalse(app.exception)
        sample = Path(__file__).resolve().parents[1] / "samples" / "receipt.png"
        uploader = app.get("file_uploader")[0]
        if hasattr(type(uploader), "upload"):
            uploader.upload(sample.name, sample.read_bytes(), "image/png").run()
            app.button[0].click().run()
            self.assertIn("250", app.code[0].value)
            self.assertFalse(app.exception)
