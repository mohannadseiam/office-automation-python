---
layout: page
title: How to Create Certificates from an Excel List Automatically
description: Generate one certificate, letter or ID card per row of a spreadsheet from a Word template, with optional PDF export. Free method with Python.
permalink: /create-certificates-from-excel/
---

Writing 120 certificates by hand means 120 chances for a misspelled name. Instead, design **one** Word template and let a script fill it in for every row of your spreadsheet.

## 1. Make the Word template

Design the certificate in Word as usual. Wherever a value should change, type a placeholder in braces:

```
CERTIFICATE OF COMPLETION
This certifies that
{Name}
has successfully completed the course {Course} on {Date}.
Grade: {Grade}            Certificate ID: {ID}
```

Placeholders work in normal text, tables, headers and footers.

> **Tip:** type each placeholder in one go, without changing its formatting halfway through. Word sometimes splits text internally, and that can break a placeholder.

## 2. Make the spreadsheet

Use column names that match the placeholders exactly:

| Name | Course | Date | Grade | ID |
| --- | --- | --- | --- | --- |
| Sara Ali | Excel Basics | 2026-03-01 | A | C-001 |
| Omar Hassan | Excel Basics | 2026-03-01 | A- | C-002 |

## 3. Fill the template with Python

```
pip install python-docx pandas openpyxl
```

```python
import re
import pandas as pd
from docx import Document

people = pd.read_excel("people.xlsx").to_dict("records")
for p in people:
    doc = Document("certificate_template.docx")
    for para in doc.paragraphs:
        text = "".join(run.text for run in para.runs)
        new = re.sub(r"\{([^{}]+)\}", lambda m: str(p.get(m.group(1), m.group(0))), text)
        if new != text and para.runs:
            para.runs[0].text = new
            for run in para.runs[1:]:
                run.text = ""
    doc.save(f"{p['Name']}.docx")
```

This basic version handles normal paragraphs. Tables, headers and footers need the same loop applied to them, and dates need formatting, for example "01 March 2026" instead of "2026-03-01 00:00:00".

## 4. Export to PDF (optional)

- **Windows/Mac with Word:** `pip install docx2pdf`, then `docx2pdf certificates/`.
- **Free alternative:** LibreOffice converts from the command line with `soffice --headless --convert-to pdf file.docx`.

---

### Ready-made version

The **mail merge tool in [PyChores](https://mohannad30.gumroad.com/l/pychores)** already handles tables, headers and footers, formats dates nicely, names each file after a column, warns about placeholders with no matching column, and converts to PDF with Word or LibreOffice. Use it for certificates, offer letters, contracts and invitations. **19 tools, $19.**
