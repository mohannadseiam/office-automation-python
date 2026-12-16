---
layout: page
title: How to Merge PDF Files for Free Without Uploading Them
description: Combine PDFs into one file on your own computer, without online tools that upload your documents. Free Python script, step by step.
permalink: /merge-pdf-files/
---

Online "merge PDF" sites are quick, but they upload your contracts, invoices and ID copies to someone else's server. This free script merges PDFs **on your own computer**, in seconds.

## Install (once)

1. Install Python 3.10+ from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"**.
2. Install the PDF library:

```
pip install pypdf
```

3. Download [`pdf_merge.py`](https://github.com/REPLACE-WITH-YOUR-GITHUB-USERNAME/office-automation-python/blob/main/tools/pdf_merge.py).

## Merge a whole folder

```
python pdf_merge.py ./invoices -o all_invoices.pdf
```

Files are merged in name order. To control the order, start the names with `01_`, `02_`, `03_`...

## Merge specific files in your order

```
python pdf_merge.py cover.pdf report.pdf appendix.pdf -o final.pdf
```

Output:

```
  + cover.pdf (1 pages)
  + report.pdf (12 pages)
  + appendix.pdf (4 pages)

Done: 17 pages -> final.pdf
```

## How it works

```python
from pypdf import PdfReader, PdfWriter

writer = PdfWriter()
for path in ["cover.pdf", "report.pdf", "appendix.pdf"]:
    for page in PdfReader(path).pages:
        writer.add_page(page)
with open("final.pdf", "wb") as f:
    writer.write(f)
```

The real script also skips broken files with a warning instead of crashing, and won't merge the output file into itself.

## Tips

- **Password-protected PDFs** must be unlocked first.
- **Scanned photos, not PDFs?** You need an images-to-PDF tool, which is included in PyChores (below).
- **Big merge?** Thousands of pages are fine. It's limited only by your computer's memory.

---

### More PDF tools

**[PyChores](https://mohannad30.gumroad.com/l/pychores)** adds splitting and page extraction, text extraction to Excel, watermarks and page numbers, and images-to-PDF, plus 14 Excel, file and email tools, all behind a no-code menu. **$19.**
