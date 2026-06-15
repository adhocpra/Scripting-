"""
disk_usage.py — Visualize disk usage of a directory, largest items first.

Usage:
    python disk_usage.py ~
    python disk_usage.py ~/Downloads --depth 2
    python disk_usage.py /var/log --top 20
"""

import sys
import argparse
from pathlib import Path

BAR_WIDTH = 30


def fmt_size(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:6.1f} {unit}"
        n /= 1024
    return f"{n:6.1f} PB"


def dir_size(path: Path) -> int:
    total = 0
    try:
        for p in path.rglob("*"):
            if p.is_file():
                try:
                    total += p.stat().st_size
                except (PermissionError, OSError):
                    pass
    except PermissionError:
        pass
    return total


def scan(directory: Path, depth: int) -> list[tuple[Path, int]]:
    results = []
    try:
        for item in directory.iterdir():
            if item.name.startswith("."):
                continue
            if item.is_file():
                try:
                    results.append((item, item.stat().st_size))
                except (PermissionError, OSError):
                    pass
            elif item.is_dir() and depth > 0:
                size = dir_size(item) if depth == 1 else 0
                if depth > 1:
                    results.extend(scan(item, depth - 1))
                else:
                    results.append((item, size))
    except PermissionError:
        pass
    return results


def main():
    parser = argparse.ArgumentParser(description="Disk usage visualizer")
    parser.add_argument("directory", help="Directory to analyze")
    parser.add_argument("--depth", type=int, default=1, help="Scan depth (default 1)")
    parser.add_argument("--top", type=int, default=15, help="Show top N items")
    args = parser.parse_args()

    directory = Path(args.directory).expanduser().resolve()
    if not directory.is_dir():
        print(f"Not a directory: {directory}")
        sys.exit(1)

    print(f"\nScanning {directory} ...")
    items = scan(directory, args.depth)

    if not items:
        print("Nothing found.")
        return

    items.sort(key=lambda x: x[1], reverse=True)
    items = items[: args.top]

    total = sum(s for _, s in items)
    max_size = items[0][1] if items else 1

    print(f"\n  {'Size':<12} {'Bar':<{BAR_WIDTH + 2}} Name")
    print("  " + "─" * (BAR_WIDTH + 40))
    for path, size in items:
        filled = int((size / max_size) * BAR_WIDTH) if max_size else 0
        bar = "█" * filled + "░" * (BAR_WIDTH - filled)
        kind = "/" if path.is_dir() else ""
        pct = (size / total * 100) if total else 0
        print(f"  {fmt_size(size):<12} {bar}  {pct:4.1f}%  {path.name}{kind}")

    print(f"\n  Total (shown): {fmt_size(total)}\n")


if __name__ == "__main__":
    main()
