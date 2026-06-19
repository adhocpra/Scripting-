"""
organizer.py — Organize a messy directory by file type into subfolders.

Usage:
    python organizer.py ~/Downloads              # dry run (preview only)
    python organizer.py ~/Downloads --move       # actually move files
    python organizer.py ~/Desktop --move --undo  # undo last run
"""

import sys
import json
import argparse
import shutil
from pathlib import Path
from datetime import datetime

CATEGORIES = {
    "Images":     {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff", ".heic"},
    "Videos":     {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v"},
    "Audio":      {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a", ".wma"},
    "Documents":  {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".txt", ".rtf"},
    "Code":       {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".go", ".rs", ".sh", ".sql", ".json", ".yaml", ".toml"},
    "Archives":   {".zip", ".tar", ".gz", ".bz2", ".rar", ".7z", ".xz"},
    "Data":       {".csv", ".tsv", ".json", ".xml", ".parquet", ".db", ".sqlite"},
    "Fonts":      {".ttf", ".otf", ".woff", ".woff2"},
    "Executables":{".exe", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"},
}

UNDO_LOG = ".organizer_undo.json"


def categorize(ext: str) -> str:
    ext = ext.lower()
    for category, exts in CATEGORIES.items():
        if ext in exts:
            return category
    return "Other"


def organize(directory: Path, move: bool) -> None:
    files = [f for f in directory.iterdir() if f.is_file() and not f.name.startswith(".")]
    if not files:
        print("No files found.")
        return

    moves = []
    counts: dict[str, int] = {}

    for f in files:
        cat = categorize(f.suffix)
        dest_dir = directory / cat
        dest = dest_dir / f.name

        if dest == f:
            continue

        # avoid overwriting
        if dest.exists():
            stem = f.stem
            dest = dest_dir / f"{stem}_{f.stat().st_mtime_ns}{f.suffix}"

        moves.append((f, dest))
        counts[cat] = counts.get(cat, 0) + 1

    if not moves:
        print("Already organized, nothing to do.")
        return

    action = "Moving" if move else "Would move"
    print(f"\n  {action} {len(moves)} files:\n")
    for src, dst in moves:
        print(f"  {src.name:<40} → {dst.parent.name}/")

    if not move:
        print(f"\n  Run with --move to apply. Total: {sum(counts.values())} files across {len(counts)} categories.")
        return

    undo_log = []
    for src, dst in moves:
        dst.parent.mkdir(exist_ok=True)
        shutil.move(str(src), str(dst))
        undo_log.append({"from": str(dst), "to": str(src)})

    (directory / UNDO_LOG).write_text(json.dumps(undo_log, indent=2))

    print(f"\n  Done. Summary:")
    for cat, count in sorted(counts.items()):
        print(f"    {cat:<16} {count} file(s)")
    print(f"\n  Undo log saved. Run with --undo to reverse.\n")


def undo(directory: Path) -> None:
    log_path = directory / UNDO_LOG
    if not log_path.exists():
        print("No undo log found.")
        return

    entries = json.loads(log_path.read_text())
    print(f"Undoing {len(entries)} moves...")
    for entry in entries:
        src, dst = Path(entry["from"]), Path(entry["to"])
        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            print(f"  Restored: {dst.name}")
        else:
            print(f"  Not found (skipped): {src.name}")

    log_path.unlink()
    print("Undo complete.")


def main():
    parser = argparse.ArgumentParser(description="Organize a directory by file type")
    parser.add_argument("directory", help="Target directory path")
    parser.add_argument("--move", action="store_true", help="Actually move files (default is dry run)")
    parser.add_argument("--undo", action="store_true", help="Undo the last organize run")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser().resolve()
    if not directory.is_dir():
        print(f"Not a directory: {directory}")
        sys.exit(1)

    if args.undo:
        undo(directory)
    else:
        organize(directory, args.move)


if __name__ == "__main__":
    main()
