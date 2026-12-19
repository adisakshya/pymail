import runpy
import tempfile
import unittest
from email import message_from_bytes
from pathlib import Path
from unittest.mock import patch


class AttachmentTest(unittest.TestCase):
    def test_only_basename_is_sent(self):
        script = Path(__file__).resolve().parent / 'bin' / 'pymail.py'
        get_attachment_part = runpy.run_path(str(script))['get_attachment_part']
        with tempfile.TemporaryDirectory() as directory:
            for name in ('report.pdf', 'invoice; final.pdf', '明細.pdf'):
                with self.subTest(name=name):
                    source = Path(directory) / name
                    source.write_bytes(b'example')
                    with patch('builtins.input', return_value=str(source)):
                        part = get_attachment_part()
                    parsed = message_from_bytes(part.as_bytes())
                    self.assertEqual(parsed.get_filename(), name)
                    self.assertEqual(parsed.get_payload(decode=True), b'example')
