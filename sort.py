import sys
from pathlib import Path

TYPES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp"},
    "PDFs": {".pdf"},
    "Code": {".py", ".java", ".c", ".cpp", ".js", ".html", ".css", ".sql"},
}

# Flip the table once: ".jpg" -> "Images"
LOOKUP = {ext: name for name, exts in TYPES.items() for ext in exts}


def category(suffix):
    return LOOKUP.get(suffix.lower(), "Others")


def free_path(target):
    stem, suffix = target.stem, target.suffix
    n = 1
    while target.exists():
        target = target.with_name(f"{stem} ({n}){suffix}")
        n += 1
    return target


def sort_folder(folder, move=False):
    if not folder.is_dir():
        print(f"Folder not found: {folder}")
        return
    for item in list(folder.iterdir()):
        # skip folders, unfinished downloads, shortcuts and settings
        if not item.is_file() or item.suffix.lower() in {".crdownload", ".part", ".tmp", ".lnk", ".url", ".ini"}:
            continue
        if item.resolve() == Path(__file__).resolve():
            continue
        target = free_path(folder / category(item.suffix) / item.name)
        if move:
            target.parent.mkdir(exist_ok=True)
            item.rename(target)
        print(f"{item.name} -> {target.parent.name}/{target.name}")


if __name__ == "__main__":
    # path relative to this script, so it works from anywhere
    # preview by default; add --move to really move files
    sort_folder(Path(__file__).parent / "test_mess", move="--move" in sys.argv)
