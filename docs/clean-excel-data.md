---
layout: page
title: How to Clean Messy Excel Data (Spaces, Duplicates, Dates, Numbers as Text)
description: Fix extra spaces, duplicate rows, mixed date formats and numbers stored as text in Excel, by hand or automatically with Python.
permalink: /clean-excel-data/
---

Messy data breaks formulas, pivot tables and lookups. The same four problems cause most of the trouble. Here's how to fix each one in Excel, and how to fix all of them at once with Python.

## 1. Extra spaces

`"Cairo "` and `"Cairo"` look the same but don't match in a VLOOKUP.

- **Excel:** in a new column, use `=TRIM(A2)`, then copy and paste as values.
- **Python:** `df[col] = df[col].str.split().str.join(" ")` removes leading, trailing and double spaces.

## 2. Duplicate rows

- **Excel:** Data > Remove Duplicates. It only matches exact text, so "Hana Said" and "HANA SAID" both stay.
- **Python:** compare in lower case to catch those too:

```python
key = df["Email"].str.lower().str.strip()
df = df[~key.duplicated()]
```

## 3. Dates in different formats

"03/02/2026", "2026-02-14" and "14 Feb 2026" in one column won't sort or filter correctly.

- **Excel:** Data > Text to Columns > Date, or DATEVALUE. It's tedious with mixed formats.
- **Python:**

```python
df["Signup Date"] = pd.to_datetime(df["Signup Date"], dayfirst=True, format="mixed", errors="coerce")
```

## 4. Numbers stored as text

"EGP 1,250" or " 2300 " can't be summed.

- **Excel:** remove symbols with Find & Replace, then Text to Columns.
- **Python:** strip everything except digits, dots and minus signs:

```python
df["Spent"] = pd.to_numeric(df["Spent"].astype(str).str.replace(r"[^\d.\-]", "", regex=True), errors="coerce")
```

## Do all four in one go

Put it together and you have a one-command cleaner:

```
python clean_data.py customers.xlsx --dedupe-by Email --dates "Signup Date" --numbers Spent --case title --columns Name City
```

```
Rows before: 1,240  |  duplicates removed: 86  |  rows after: 1,154
Saved -> customers_clean.xlsx
```

Your original file isn't touched. A new `_clean.xlsx` file is created.

---

### Get the ready-made cleaner

`clean_data.py` is one of 19 tools in **[PyChores](https://mohannad30.gumroad.com/l/pychores)**, alongside merge and split, summary reports with charts, comparing two versions of a sheet, PDF tools and more. It comes with a no-code menu and a 21-page guide. **$19.**
