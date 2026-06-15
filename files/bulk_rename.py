"""
bulk_rename.py — Rename multiple files using patterns.

Usage:
    python bulk_rename.py ~/Photos --prefix "vacation_" --dry-run
    python bulk_rename.py ~/Photos --prefix "vacation_" --apply
    python bulk_rename.py ~/Reports --replace "draft" "final"
    python bulk_rename.py ~/Music --lower --apply
    python bulk_rename.py ~/Images --sequence --start 1 --apply
    python bulk_rename.py ~/Docs --ext .txt --to-ext .md --apply
"""

import sys
import argparse
from pathlib import Path


def preview(renames: list[tuple[Path, Path]]) -> None:
    if not renames:
        print("Nothing to rename.")
        return
    print(f"\n  {'Before':<40} {'After'}")
    print("  " + "─" * 70)
    for old, new in renames:
        print(f"  {old.name:<40} {new.name}")
    print(f"\n  {len(renames)} file(s). Run with --apply to rename.\n")


def apply(renames: list[tuple[Path, Path]]) -> None:
    done = 0
    for old, new in renames:
        if new.exists():
            print(f"  Skipped (exists): {new.name}")
            continue
        old.rename(new)
        done += 1
    print(f"  Renamed {done} file(s).")


def build_renames(args, files: list[Path]) -> list[tuple[Path, Path]]:
    renames = []

    for i, f in enumerate(sorted(files), start=args.start):
        stem = f.stem
        suffix = f.suffix

        if args.lower:
            stem = stem.lower()
            suffix = suffix.lower()

        if args.upper:
            stem = stem.upper()

        if args.replace:
            old_str, new_str = args.replace
            stem = stem.replace(old_str, new_str)

        if args.prefix:
            stem = args.prefix + stem

        if args.suffix_str:
            stem = stem + args.suffix_str

        if args.sequence:
            width = len(str(len(files) + args.start - 1))
            stem = f"{i:0{width}d}_{stem}"

        if args.to_ext:
            suffix = args.to_ext if args.to_ext.startswith(".") else "." + args.to_ext

        new_name = stem + suffix
        if new_name != f.name:
            renames.append((f, f.parent / new_name))

    return renames


def main():
    parser = argparse.ArgumentParser(description="Bulk rename files")
    parser.add_argument("directory", help="Target directory")
    parser.add_argument("--ext", help="Only rename files with this extension (e.g. .jpg)")
    parser.add_argument("--prefix", help="Add prefix to filenames")
    parser.add_argument("--suffix-str", help="Add suffix before extension")
    parser.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), help="Replace text in filename")
    parser.add_argument("--lower", action="store_true", help="Lowercase all filenames")
    parser.add_argument("--upper", action="store_true", help="Uppercase stem")
    parser.add_argument("--sequence", action="store_true", help="Prepend sequential numbers")
    parser.add_argument("--start", type=int, default=1, help="Starting number for --sequence")
    parser.add_argument("--to-ext", help="Change extension to this")
    parser.add_argument("--apply", action="store_true", help="Apply renames (default is dry run)")
    parser.add_argument("--dry-run", action="store_true", help="Preview only (default)")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser().resolve()
    if not directory.is_dir():
        print(f"Not a directory: {directory}")
        sys.exit(1)

    files = [f for f in directory.iterdir() if f.is_file() and not f.name.startswith(".")]
    if args.ext:
        ext = args.ext if args.ext.startswith(".") else "." + args.ext
        files = [f for f in files if f.suffix.lower() == ext.lower()]

    if not files:
        print("No matching files found.")
        return

    renames = build_renames(args, files)

    if args.apply:
        apply(renames)
    else:
        preview(renames)


if __name__ == "__main__":
    main()
