# PyMail

[![MIT Licence](https://badges.frapsoft.com/os/mit/mit.png?v=103)](https://opensource.org/licenses/mit-license.php)

Welcome to the pymail repo!

pymail is a python application that allows you to send email with attachments from the terminal.

## Installation

### Step 1: 
Download the repository using github or git eg.git clone https://github.com/adisakshya/pymail

### Step 2: 
Install the script by running `python setup.py install`

---
## Usage

Just type:
```
pymail.py [senders-email-address]
```

The password is never passed on the command line, because other local users
could read it from the process list and it would be saved in your shell
history. pymail asks for it at a hidden prompt. To skip the prompt, set the
`PYMAIL_PASSWORD` environment variable instead.

After successful execution you will get a confirmation message:
```
Email sent to: [The email address of the receiver]
```

Note: Currently email can only be sent using g-mail mail address
---

## To-Do
    1. code for multiple attachments
    2. wide support for email services like - outlook, yahoo

Feel free to contribute to fix any problems, or to submit an issue!

Distributed under the MIT license. See [LICENSE](https://github.com/adisakshya/pymail/blob/master/LICENSE) for more information.

Adisakshya – [Website](https://adisakshya.github.io)
