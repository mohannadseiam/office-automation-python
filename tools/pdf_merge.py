"""
Merge PDF files
===============
Joins PDFs into one file. Give a folder (files are merged in name order)
or list the files yourself in the order you want.

Examples:
    python pdf_merge.py ./invoices -o all_invoices.pdf
    python pdf_merge.py cover.pdf report.pdf appendix.pdf -o final.pdf
"""
import argparse
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def main():
    p = argparse.ArgumentParser(description="Merge PDF files into one.")
    p.add_argument("inputs", nargs="+", help="A folder, or PDF files in the order to merge")
    p.add_argument("--output", "-o", default="merged.pdf", help="Output file (default: merged.pdf)")
    args = p.parse_args()

    files = []
    for item in args.inputs:
        path = Path(item)
        if path.is_dir():
            files += sorted(path.glob("*.pdf"))
        elif path.suffix.lower() == ".pdf" and path.exists():
            files.append(path)
        else:
            print(f"  ! Skipped (not found or not a PDF): {item}")
    out = Path(args.output)
    files = [f for f in files if f.resolve() != out.resolve()]
    if not files:
        sys.exit("No PDF files to merge.")

    writer = PdfWriter()
    pages = 0
    for f in files:
        try:
            reader = PdfReader(f)
            if reader.is_encrypted:
                reader.decrypt("")
            for page in reader.pages:
                writer.add_page(page)
            pages += len(reader.pages)
            print(f"  + {f.name} ({len(reader.pages)} pages)")
        except Exception as e:
            print(f"  ! Skipped {f.name}: {e}")

    with open(out, "wb") as fh:
        writer.write(fh)
    print(f"\nDone: {pages} pages -> {out}")


if __name__ == "__main__":
    main()
