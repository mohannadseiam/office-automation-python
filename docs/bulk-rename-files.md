---
layout: page
title: How to Bulk Rename Files on Windows or Mac (with Preview and Undo)
description: Rename hundreds of files at once with numbering, prefixes and find-and-replace. Free Python script that previews every change and can undo it.
permalink: /bulk-rename-files/
---

Renaming 400 product photos or scanned documents one by one wastes an afternoon. This free script renames them all at once. It **always shows a preview first**, and you can undo the change afterwards.

## Install (once)

1. Install Python 3.10+ from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"**.
2. Download [`bulk_rename.py`](https://github.com/REPLACE-WITH-YOUR-GITHUB-USERNAME/office-automation-python/blob/main/tools/bulk_rename.py). It uses only Python's built-in modules, so there's nothing else to install.

## Examples

**Add a prefix and running numbers:**

```
python bulk_rename.py ./photos --prefix "Trip_" --number
```

```
  IMG_4411.jpg  ->  Trip_IMG_4411_001.jpg
  IMG_4412.jpg  ->  Trip_IMG_4412_002.jpg
PREVIEW ONLY. 2 file(s) would be renamed. Add --apply to do it.
```

Happy with it? Run the same command with `--apply`.

**Name files only by number** (001.jpg, 002.jpg...):

```
python bulk_rename.py ./photos --number --number-only --apply
```

**Replace text in names:**

```
python bulk_rename.py ./contracts --replace "draft" "final" --apply
```

**Clean names for the web** (lower-case, no spaces):

```
python bulk_rename.py ./images --lower --spaces "_" --apply
```

**Only rename one file type:**

```
python bulk_rename.py ./downloads --ext .pdf --prefix "Invoice_" --apply
```

**Undo the last rename:**

```
python bulk_rename.py ./photos --undo
```

## Why it's safe

- Nothing changes until you add `--apply`.
- If two files would end up with the same name, the script stops and tells you before touching anything.
- Every applied rename is saved to a small undo file in the folder.

## All options

| Option | Effect |
| --- | --- |
| `--prefix TEXT` / `--suffix TEXT` | Add text at the start or end of names |
| `--replace OLD NEW` | Replace text in names |
| `--number` | Add 001, 002, 003... |
| `--lower` | Lower-case names |
| `--spaces CHAR` | Replace spaces, e.g. with `_` |
| `--ext .jpg` | Only rename this file type |
| `--apply` / `--undo` | Do it / reverse it |

---

### Want this with a click-and-answer menu?

**[PyChores](https://mohannad30.gumroad.com/l/pychores)** puts this tool and 18 others (organize messy folders, find duplicate files, merge Excel, PDF tools, invoices and more) behind a simple menu for Windows and Mac. **$19, no coding needed.**
