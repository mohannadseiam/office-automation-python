---
layout: page
title: How to Send Personalised Emails from an Excel List (Gmail Mail Merge with Python)
description: Send one personal email per row of a spreadsheet, such as "Hi Sara, your invoice INV-101 is ready", with optional per-person attachments, using Gmail and Python.
permalink: /send-personalised-emails-from-excel/
---

Copying names into 80 emails by hand is slow, and it's easy to send Omar's invoice to Sara. Python can send one personal email per spreadsheet row through your own Gmail account.

**Use this only for people who expect to hear from you**: customers, colleagues, members. Gmail limits personal accounts to roughly 500 emails a day.

## 1. Prepare the spreadsheet

| Name | Email | Invoice | Amount |
| --- | --- | --- | --- |
| Sara | sara@example.com | INV-101 | 450 |
| Omar | omar@example.com | INV-102 | 120 |

## 2. Write the message with placeholders

Save this as `template.txt`. Any column name in `{braces}` gets filled in:

```
Hi {Name},

Your invoice {Invoice} for {Amount} EGP is ready.

Best regards,
Mohannad
```

## 3. Create a Gmail App Password

Gmail doesn't accept your normal password from scripts. Turn on 2-Step Verification, then create an **App Password** in your Google Account under Security > App passwords. Store it in an environment variable rather than in a file:

```
set EMAIL_PASSWORD=abcd efgh ijkl mnop        (Windows)
export EMAIL_PASSWORD="abcd efgh ijkl mnop"   (Mac/Linux)
```

## 4. The core code

```python
import os, smtplib, ssl
from email.message import EmailMessage
import pandas as pd

template = open("template.txt", encoding="utf-8").read()
rows = pd.read_excel("contacts.xlsx").to_dict("records")

with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
    smtp.starttls(context=ssl.create_default_context())
    smtp.login("you@gmail.com", os.environ["EMAIL_PASSWORD"])
    for r in rows:
        msg = EmailMessage()
        msg["From"], msg["To"] = "you@gmail.com", r["Email"]
        msg["Subject"] = f"Your invoice {r['Invoice']}"
        msg.set_content(template.format(**r))
        smtp.send_message(msg)
```

## Before you send for real

- **Preview first.** Print the first message instead of sending, and check it.
- **Add a pause** of 1–2 seconds between emails to stay under Gmail's rate limits.
- **Skip bad rows**, like empty emails or a missing `@`.
- **Attachments:** add a column with a file path per person and attach it with `msg.add_attachment(...)`.

---

### Skip the setup

**[PyChores](https://mohannad30.gumroad.com/l/pychores)** includes a finished version of this tool. It previews everything before sending, supports attachments and HTML, detects Gmail, Outlook and Yahoo automatically, and shows a clear report. It works well with the included **PDF invoice generator**, which creates every customer's invoice so this tool can email it. **19 tools, $19.**
