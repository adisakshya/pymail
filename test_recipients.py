import runpy
import unittest
from email import message_from_string
from pathlib import Path
from unittest.mock import mock_open, patch


class RecipientTest(unittest.TestCase):
    def test_each_recipient_gets_only_their_own_message(self):
        script = Path(__file__).resolve().parent / 'bin' / 'pymail.py'
        main = runpy.run_path(str(script))['main']
        first, second = 'first@example.org', 'second@example.org'
        answers = [first, 'Y', second, 'N', 'Subject', 'Body', 'Y', 'first.txt', 'N']

        with patch('sys.argv', ['pymail.py', 'sender@example.org', 'fake']), \
                patch('builtins.input', side_effect=answers), \
                patch('builtins.print'), \
                patch('builtins.open', mock_open(read_data=b'first only')), \
                patch('ssl.create_default_context'), patch('smtplib.SMTP_SSL') as smtp:
            main()

        calls = smtp.return_value.__enter__.return_value.sendmail.call_args_list
        self.assertEqual(len(calls), 2)
        expected_parts = [[b'Body', b'first only'], [b'Body']]
        for call, recipient, expected in zip(calls, [first, second], expected_parts):
            _, destination, text = call[0]
            message = message_from_string(text)
            self.assertEqual(destination, recipient)
            self.assertEqual(message.get_all('To'), [recipient])
            self.assertEqual(message['From'], 'sender@example.org')
            self.assertEqual(message['Subject'], 'Subject')
            parts = [part.get_payload(decode=True) for part in message.get_payload()]
            self.assertEqual(parts, expected)
