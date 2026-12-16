# Free Python Office Automation Scripts

Three free, ready-to-run Python scripts that remove boring office chores:

| Script | What it does |
| --- | --- |
| [`merge_excel.py`](tools/merge_excel.py) | Merges every Excel/CSV file in a folder into one sheet, with a "Source File" column |
| [`pdf_merge.py`](tools/pdf_merge.py) | Joins PDFs into one file, in name order or the order you choose. Your files never leave your computer |
| [`bulk_rename.py`](tools/bulk_rename.py) | Renames hundreds of files at once: prefix, numbering, find/replace. Preview first, undo anytime |

**Step-by-step guides:** https://REPLACE-WITH-YOUR-GITHUB-USERNAME.github.io/office-automation-python/

## Quick start

1. Install Python 3.10+ from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"**.
2. Install the libraries once:

   ```
   pip install pandas openpyxl pypdf
   ```

3. Run a script:

   ```
   python tools/merge_excel.py "C:/Reports/Monthly" -o merged.xlsx
   python tools/pdf_merge.py ./invoices -o all_invoices.pdf
   python tools/bulk_rename.py ./photos --prefix "Trip_" --number          # preview
   python tools/bulk_rename.py ./photos --prefix "Trip_" --number --apply  # rename
   ```

Every script has `--help` with all of its options.

## Want the full toolkit?

These three scripts come from **[PyChores](https://mohannad30.gumroad.com/l/pychores)**, a pack of 19 tools with a no-code menu (double-click, answer two questions, done), a 21-page illustrated guide and sample files:

- Excel: merge, clean messy data, split by column, summary report with chart, compare two versions, CSV to formatted Excel
- PDF: merge, split, extract text to Excel, watermark and page numbers, images to PDF
- Files: bulk rename, organize folders, find duplicates, dated backups
- Email & documents: personalised emails from Excel, certificates and letters from a Word template, PDF invoices
- Images: batch resize and compress

👉 **[Get PyChores ($19)](https://mohannad30.gumroad.com/l/pychores)**

Selling online with cash on delivery? See the **[COD Profit Tracker](https://mohannad30.gumroad.com/l/cod-profit-tracker)**, an Excel tracker (Arabic + English) that shows your real profit after shipping, returns and ads.

## License

The three scripts in this repository are MIT licensed: use them however you like.
