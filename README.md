# File Organizer

A simple Python program that organizes files into folders based on their file extensions.

The program scans a selected folder and all of its subfolders, finds every file with an extension, and creates a new organized folder where files are grouped by file type (such as `pdf`, `jpg`, `png`, `docx`, `mp4`, etc.).

By default, your original files remain unchanged if you choose the **Copy** option.

---

## Features

- Select a folder using a folder picker.
- Scans all subfolders recursively.
- Organizes files into folders based on their extensions.
- Creates a new organized folder with a timestamp.
- Two organization modes:
  - Copy files (recommended)
  - Move files
- Automatically renames duplicate filenames by adding `(1)`, `(2)`, etc.
- Preserves file metadata when copying.
- Works with any file extension.

---

## Example

### Before

```
Downloads/
├── report.pdf
├── image.png
├── Projects/
│   ├── notes.pdf
│   └── logo.png
└── Audio/
    └── voice.mp3
```

### After

```
Downloads - Organized - 2026-07-13 20.15.30/
├── pdf/
│   ├── report.pdf
│   └── notes.pdf
├── png/
│   ├── image.png
│   └── logo.png
└── mp3/
    └── voice.mp3
```

---

## Requirements

- Python 3.x

Uses only Python's standard library:

- pathlib
- shutil
- datetime
- tkinter
- sys

---

## How to Run

```bash
python file_organizer.py
```

1. Select the folder you want to organize.
2. Review the number of files found.
3. Choose whether to **Copy** or **Move** the files.
4. The program creates a new organized folder with all files sorted by extension.

---

## Output

A new folder is created with the following format:

```
<Original Folder Name> - Organized - YYYY-MM-DD HH.MM.SS
```

Inside it, files are grouped into folders based on their extensions.

Example:

```
Downloads - Organized - 2026-07-13 20.15.30/
├── pdf/
├── jpg/
├── png/
├── mp3/
├── mp4/
└── ...
```

Duplicate filenames are automatically renamed:

```
report.pdf
report (1).pdf
report (2).pdf
```
