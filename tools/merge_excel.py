"""
Merge Excel & CSV files
=======================
Combines every .xlsx / .xls / .csv file in a folder into ONE Excel file.
A "Source File" column is added so you always know where each row came from.

Examples:
    python merge_excel.py "C:/Reports/Monthly"
    python merge_excel.py ./sales --output all_sales.xlsx --all-sheets
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

SUPPORTED = {".xlsx", ".xls", ".csv"}


def read_file(path: Path, all_sheets: bool):
    """Return a list of (sheet_label, DataFrame) for one file."""
    if path.suffix.lower() == ".csv":
        try:
            return [("", pd.read_csv(path))]
        except UnicodeDecodeError:
            return [("", pd.read_csv(path, encoding="latin-1"))]
    if all_sheets:
        sheets = pd.read_excel(path, sheet_name=None)
        return list(sheets.items())
    return [("", pd.read_excel(path))]


def main():
    parser = argparse.ArgumentParser(description="Merge all Excel/CSV files in a folder into one Excel file.")
    parser.add_argument("folder", help="Folder that contains the files to merge")
    parser.add_argument("--output", "-o", default="merged.xlsx", help="Output file name (default: merged.xlsx)")
    parser.add_argument("--all-sheets", action="store_true", help="Also merge every sheet inside each Excel file")
    parser.add_argument("--no-source", action="store_true", help="Do not add the 'Source File' column")
    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.is_dir():
        sys.exit(f"Folder not found: {folder}")

    output = Path(args.output)
    files = sorted(p for p in folder.iterdir()
                   if p.suffix.lower() in SUPPORTED and not p.name.startswith("~$")
                   and p.resolve() != output.resolve())
    if not files:
        sys.exit("No .xlsx, .xls or .csv files found in that folder.")

    frames = []
    for f in files:
        try:
            for sheet, df in read_file(f, args.all_sheets):
                if not args.no_source:
                    df.insert(0, "Source File", f.name + (f" [{sheet}]" if sheet and args.all_sheets else ""))
                frames.append(df)
            print(f"  + {f.name}")
        except Exception as e:  # keep going if one file is broken
            print(f"  ! Skipped {f.name}: {e}")

    if not frames:
        sys.exit("Nothing could be read.")

    merged = pd.concat(frames, ignore_index=True, sort=False)
    merged.to_excel(output, index=False)
    print(f"\nDone: {len(merged)} rows from {len(files)} files -> {output}")


if __name__ == "__main__":
    main()
