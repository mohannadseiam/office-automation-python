"""
Bulk rename files
=================
Renames many files at once. Always shows a preview first; nothing is renamed
until you add --apply. An undo file is saved so you can reverse it.

Examples:
    python bulk_rename.py ./photos --prefix "Trip_" --number          # preview
    python bulk_rename.py ./photos --prefix "Trip_" --number --apply  # do it
    python bulk_rename.py ./docs --replace "draft" "final" --apply
    python bulk_rename.py ./scans --lower --spaces "_" --ext .pdf --apply
    python bulk_rename.py ./photos --undo                             # reverse last run
"""
import argparse
import json
import sys
from pathlib import Path

UNDO_FILE = ".rename_undo.json"


def new_name(path: Path, i: int, total: int, a) -> str:
    stem, ext = path.stem, path.suffix
    if a.replace:
        stem = stem.replace(a.replace[0], a.replace[1])
    if a.lower:
        stem = stem.lower()
    if a.spaces is not None:
        stem = stem.replace(" ", a.spaces)
    if a.number:
        width = max(3, len(str(total)))
        stem = f"{str(i).zfill(width)}" if a.number_only else f"{stem}_{str(i).zfill(width)}"
    return f"{a.prefix}{stem}{a.suffix}{ext}"


def main():
    p = argparse.ArgumentParser(description="Rename many files at once (preview first, then --apply).")
    p.add_argument("folder", help="Folder with the files")
    p.add_argument("--prefix", default="", help="Text to add at the start")
    p.add_argument("--suffix", default="", help="Text to add at the end (before the extension)")
    p.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), help="Replace text in names")
    p.add_argument("--number", action="store_true", help="Add a running number (001, 002, ...)")
    p.add_argument("--number-only", action="store_true", help="With --number: name becomes only the number")
    p.add_argument("--lower", action="store_true", help="Make names lower-case")
    p.add_argument("--spaces", metavar="CHAR", help='Replace spaces with this, e.g. "_"')
    p.add_argument("--ext", help="Only rename files with this extension, e.g. .jpg")
    p.add_argument("--apply", action="store_true", help="Actually rename (otherwise preview only)")
    p.add_argument("--undo", action="store_true", help="Reverse the last applied rename in this folder")
    a = p.parse_args()

    folder = Path(a.folder)
    if not folder.is_dir():
        sys.exit(f"Folder not found: {folder}")
    undo_path = folder / UNDO_FILE

    if a.undo:
        if not undo_path.exists():
            sys.exit("Nothing to undo in this folder.")
        mapping = json.loads(undo_path.read_text(encoding="utf-8"))
        for new, old in mapping.items():
            if (folder / new).exists():
                (folder / new).rename(folder / old)
        undo_path.unlink()
        print(f"Undone: {len(mapping)} file(s) restored.")
        return

    files = sorted(f for f in folder.iterdir()
                   if f.is_file() and f.name != UNDO_FILE
                   and (not a.ext or f.suffix.lower() == a.ext.lower()))
    if not files:
        sys.exit("No matching files.")

    plan = [(f, new_name(f, i, len(files), a)) for i, f in enumerate(files, start=1)]
    plan = [(f, n) for f, n in plan if n != f.name]
    targets = [n for _, n in plan]
    if len(set(targets)) != len(targets):
        sys.exit("Stopped: these settings would give two files the same name. Try --number.")

    for f, n in plan:
        print(f"  {f.name}  ->  {n}")
    if not plan:
        print("Nothing would change.")
        return
    if not a.apply:
        print(f"\nPREVIEW ONLY. {len(plan)} file(s) would be renamed. Add --apply to do it.")
        return

    # two-step rename avoids clashes when names swap
    temp = []
    for f, n in plan:
        t = f.with_name(f".tmp_rename_{f.name}")
        f.rename(t)
        temp.append((t, n, f.name))
    undo = {}
    for t, n, old in temp:
        t.rename(folder / n)
        undo[n] = old
    undo_path.write_text(json.dumps(undo, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"\nRenamed {len(plan)} file(s). Run with --undo to reverse.")


if __name__ == "__main__":
    main()
