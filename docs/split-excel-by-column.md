---
layout: page
title: How to Split an Excel Sheet into Multiple Files by Column
description: Create one Excel file (or one sheet) per region, salesperson or customer from a single spreadsheet, automatically, with Python.
permalink: /split-excel-by-column/
---

You have one big sheet, and every branch manager should only get their own rows. Filtering and copy-pasting per branch is slow. Here's how to split it automatically.

## The data

| Date | Region | Sales Rep | Amount |
| --- | --- | --- | --- |
| 2026-01-03 | North | Sara Ali | 420 |
| 2026-01-03 | South | Omar Hassan | 310 |

## Install

```
pip install pandas openpyxl
```

## One file per value

```python
import pandas as pd

df = pd.read_excel("sales.xlsx")
for region, part in df.groupby("Region"):
    part.to_excel(f"{region}.xlsx", index=False)
```

Result: `North.xlsx`, `South.xlsx`, `East.xlsx`, `West.xlsx`, each containing only its own rows.

## One workbook, one sheet per value

```python
with pd.ExcelWriter("sales_by_rep.xlsx") as writer:
    for rep, part in df.groupby("Sales Rep"):
        part.to_excel(writer, sheet_name=str(rep)[:31], index=False)
```

Excel sheet names are limited to 31 characters and can't contain `\ / * ? : [ ]`, so clean the names before using them.

## Edge cases to handle

- **Empty values** in the split column: group them under "blank" instead of losing them.
- **Illegal characters** in file names: replace them with `_`.
- **Duplicate sheet names** after cutting to 31 characters: add a number.

---

### Ready-made version

The **split tool in [PyChores](https://mohannad30.gumroad.com/l/pychores)** handles all of these edge cases, works on Excel and CSV, and runs from a no-code menu. It's one of 19 tools: merge, clean, summary reports with charts, compare versions, PDF tools, invoices and more. **$19.**
