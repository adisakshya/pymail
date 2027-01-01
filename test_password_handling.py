import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

FAKE_PASSWORD = 'fake-password-for-tests'


def load_script():
    script = Path(__file__).resolve().parent / 'bin' / 'pymail.py'
    return runpy.run_path(str(script))


class PasswordHandlingTest(unittest.TestCase):
    def test_password_is_prompted_without_echo(self):
        get_sender_details = load_script()['get_sender_details']
        with patch('sys.argv', ['pymail.py', 'sender@example.org']), \
                patch.dict('os.environ', {}, clear=True), \
                patch('getpass.getpass', return_value=FAKE_PASSWORD) as prompt:
            self.assertEqual(get_sender_details(), ('sender@example.org', FAKE_PASSWORD))
        prompt.assert_called_once()

    def test_password_from_environment_skips_prompt(self):
        get_sender_details = load_script()['get_sender_details']
        with patch('sys.argv', ['pymail.py', 'sender@example.org']), \
                patch.dict('os.environ', {'PYMAIL_PASSWORD': FAKE_PASSWORD}), \
                patch('getpass.getpass') as prompt:
            self.assertEqual(get_sender_details(), ('sender@example.org', FAKE_PASSWORD))
        prompt.assert_not_called()

    def test_password_argument_is_rejected(self):
        get_sender_details = load_script()['get_sender_details']
        with patch('sys.argv', ['pymail.py', 'sender@example.org', FAKE_PASSWORD]), \
                patch('getpass.getpass') as prompt:
            with self.assertRaises(SystemExit) as raised:
                get_sender_details()
        self.assertNotEqual(raised.exception.code, 0)
        self.assertNotIn(FAKE_PASSWORD, str(raised.exception.code))
        prompt.assert_not_called()

    def test_missing_sender_prints_usage(self):
        get_sender_details = load_script()['get_sender_details']
        with patch('sys.argv', ['pymail.py']):
            with self.assertRaises(SystemExit) as raised:
                get_sender_details()
        self.assertIn('Usage', str(raised.exception.code))

    def test_main_logs_in_with_prompted_password_and_mocked_smtp(self):
        main = load_script()['main']
        answers = ['to@example.org', 'N', 'Subject', 'Body', 'N']
        with patch('sys.argv', ['pymail.py', 'sender@example.org']), \
                patch.dict('os.environ', {}, clear=True), \
                patch('getpass.getpass', return_value=FAKE_PASSWORD), \
                patch('builtins.input', side_effect=answers), \
                patch('builtins.print'), \
                patch('ssl.create_default_context'), patch('smtplib.SMTP_SSL') as smtp:
            main()
        server = smtp.return_value.__enter__.return_value
        server.login.assert_called_once_with('sender@example.org', FAKE_PASSWORD)
        server.sendmail.assert_called_once()


if __name__ == '__main__':
    unittest.main()
