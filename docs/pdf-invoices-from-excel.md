---
layout: page
title: How to Generate PDF Invoices from Excel Automatically
description: Turn a spreadsheet of sales into one professional PDF invoice per customer, with subtotal, tax and your logo, using free Python libraries.
permalink: /pdf-invoices-from-excel/
---

If you bill customers from a spreadsheet, you can stop copying numbers into an invoice template. A short Python script turns each invoice number in your sheet into a clean PDF.

## 1. Lay out the sheet: one row per line item

| Invoice | Date | Customer | Item | Qty | Price |
| --- | --- | --- | --- | --- | --- |
| INV-101 | 2026-03-01 | Sara Ali | Laptop Stand | 2 | 350 |
| INV-101 | 2026-03-01 | Sara Ali | USB-C Hub | 1 | 620 |
| INV-102 | 2026-03-02 | Omar Hassan | Webcam | 1 | 1450 |

Rows with the same invoice number become one invoice with several lines.

## 2. Install the libraries

```
pip install pandas openpyxl reportlab
```

## 3. Build each invoice

The core idea is to group the rows by invoice, then draw a table with ReportLab:

```python
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

df = pd.read_excel("sales.xlsx")
styles = getSampleStyleSheet()
for inv, rows in df.groupby("Invoice"):
    data = [["Item", "Qty", "Unit price", "Amount"]]
    total = 0
    for _, r in rows.iterrows():
        amount = r.Qty * r.Price
        total += amount
        data.append([r.Item, r.Qty, f"{r.Price:,.2f}", f"{amount:,.2f}"])
    data.append(["", "", "TOTAL", f"{total:,.2f}"])
    doc = SimpleDocTemplate(f"Invoice_{inv}.pdf", pagesize=A4)
    doc.build([Paragraph(f"Invoice {inv}: {rows.iloc[0].Customer}", styles["Title"]),
               Spacer(1, 12), Table(data)])
```

## 4. Make it look professional

- **Header:** your business name, address and email on the left, with "INVOICE", the number and the date on the right.
- **Table styling:** a coloured header row, alternating row shading and right-aligned numbers.
- **Tax line:** compute `subtotal × rate` on its own line before the total.
- **Logo:** `reportlab.platypus.Image("logo.png", width=..., height=..., kind="proportional")`.
- **Summary file:** save one Excel row per invoice with its total, so you can track payments.

---

### Skip straight to the finished tool

The **invoice generator in [PyChores](https://mohannad30.gumroad.com/l/pychores)** already does all of this: a styled header, tax, logo, a currency label (EGP, USD...), a thank-you note and a summary Excel file. Pair it with the **personalised email tool** to send every customer their invoice automatically. **19 tools, no coding needed, $19.**
