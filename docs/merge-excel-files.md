---
layout: page
title: How to Merge Multiple Excel Files into One (Free Python Script)
description: Combine dozens of Excel or CSV files into a single sheet in seconds, with a column showing where each row came from. Free script, step by step.
permalink: /merge-excel-files/
---

Copying rows from 30 monthly reports into one sheet takes hours and it's easy to miss a file. A short Python script does it in seconds, every time, without mistakes.

## What you need

- Python 3.10 or newer from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"** in the installer.
- Two libraries. Open a terminal (Windows: type `cmd` in the Start menu) and run:

```
pip install pandas openpyxl
```

## Step 1: Put the files in one folder

Put all the `.xlsx`, `.xls` and `.csv` files you want to combine into one folder, for example `C:\Reports\2026`.

## Step 2: Download the script

Download [`merge_excel.py`](https://github.com/REPLACE-WITH-YOUR-GITHUB-USERNAME/office-automation-python/blob/main/tools/merge_excel.py) (free, MIT license).

## Step 3: Run it

```
python merge_excel.py "C:\Reports\2026" -o all_reports.xlsx
```

You'll see each file being added, then something like:

```
Done: 4,812 rows from 30 files -> all_reports.xlsx
```

The new file has a **Source File** column, so you can always filter back to the original report.

## Useful options

| Option | What it does |
| --- | --- |
| `--all-sheets` | Also merges every sheet inside each workbook |
| `--no-source` | Leaves out the Source File column |
| `-o name.xlsx` | Sets the output file name |

## How it works

The script reads each file with pandas, adds the file name as a column, and stacks everything with `pandas.concat`. Files with different columns still merge: missing values are simply left empty. A broken file is skipped with a warning instead of stopping the whole run.

```python
frames = []
for f in files:
    df = pd.read_excel(f)
    df.insert(0, "Source File", f.name)
    frames.append(df)
merged = pd.concat(frames, ignore_index=True)
merged.to_excel("merged.xlsx", index=False)
```

## Common problems

- **"python is not recognized"**: Python wasn't added to PATH. Reinstall it and tick the PATH box.
- **PermissionError**: close the Excel file first, since Excel locks open files.
- **Garbled Arabic text from a CSV**: save the CSV as UTF-8, or convert it to Excel first.

---

### Prefer not to use the command line?

**[PyChores](https://mohannad30.gumroad.com/l/pychores)** includes this tool plus 18 more (clean messy data, split sheets, summary reports with charts, PDF tools, invoices, certificates) behind a simple double-click menu. No coding needed. **$19, with a 21-page guide.**
