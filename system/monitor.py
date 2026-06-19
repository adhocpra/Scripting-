"""
monitor.py — Live system resource monitor (CPU, RAM, disk, network).

Requires: pip install psutil

Usage:
    python monitor.py           # live view, refreshes every 2s
    python monitor.py --once    # print once and exit
    python monitor.py --interval 5
"""

import sys
import time
import argparse

try:
    import psutil
except ImportError:
    print("Install psutil first:  pip install psutil")
    sys.exit(1)

BAR_WIDTH = 20


def bar(pct: float, width: int = BAR_WIDTH) -> str:
    filled = int(pct / 100 * width)
    return f"[{'█' * filled}{'░' * (width - filled)}] {pct:5.1f}%"


def bytes_fmt(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


def get_snapshot() -> dict:
    cpu = psutil.cpu_percent(interval=0.5)
    per_cpu = psutil.cpu_percent(interval=None, percpu=True)
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    disk = psutil.disk_usage("/")
    net = psutil.net_io_counters()
    temps = {}
    try:
        for name, entries in psutil.sensors_temperatures().items():
            if entries:
                temps[name] = entries[0].current
    except AttributeError:
        pass

    return {
        "cpu": cpu,
        "per_cpu": per_cpu,
        "mem": mem,
        "swap": swap,
        "disk": disk,
        "net": net,
        "temps": temps,
    }


def print_snapshot(s: dict) -> None:
    print("\033[H\033[J", end="")  # clear screen

    print("┌─ System Monitor " + "─" * 42 + "┐")
    print(f"│  CPU (total)   {bar(s['cpu']):<38}│")

    for i, pct in enumerate(s["per_cpu"]):
        label = f"  Core {i:<2}       "
        print(f"│{label}{bar(pct, 16):<38}│")

    m = s["mem"]
    print(f"│  RAM           {bar(m.percent):<38}│")
    print(f"│  {'':16}{bytes_fmt(m.used)} / {bytes_fmt(m.total):<28}│")

    sw = s["swap"]
    if sw.total > 0:
        print(f"│  Swap          {bar(sw.percent):<38}│")

    d = s["disk"]
    print(f"│  Disk (/)      {bar(d.percent):<38}│")
    print(f"│  {'':16}{bytes_fmt(d.used)} / {bytes_fmt(d.total):<28}│")

    n = s["net"]
    print(f"│  Net  ↑ {bytes_fmt(n.bytes_sent):<12}  ↓ {bytes_fmt(n.bytes_recv):<22}│")

    if s["temps"]:
        for name, temp in list(s["temps"].items())[:2]:
            print(f"│  Temp ({name[:8]})  {temp:.1f}°C{'':<37}│")

    print("└" + "─" * 55 + "┘")
    print("  Ctrl+C to quit", end="", flush=True)


def print_once(s: dict) -> None:
    m = s["mem"]
    d = s["disk"]
    n = s["net"]
    print(f"CPU:   {s['cpu']}%")
    print(f"RAM:   {m.percent}%  ({bytes_fmt(m.used)} / {bytes_fmt(m.total)})")
    print(f"Disk:  {d.percent}%  ({bytes_fmt(d.used)} / {bytes_fmt(d.total)})")
    print(f"Net:   ↑ {bytes_fmt(n.bytes_sent)}   ↓ {bytes_fmt(n.bytes_recv)}")
    if s["temps"]:
        for name, temp in s["temps"].items():
            print(f"Temp:  {name} {temp:.1f}°C")


def main():
    parser = argparse.ArgumentParser(description="Live system monitor")
    parser.add_argument("--once", action="store_true", help="Print once and exit")
    parser.add_argument("--interval", type=float, default=2.0, help="Refresh interval in seconds")
    args = parser.parse_args()

    if args.once:
        print_once(get_snapshot())
        return

    try:
        while True:
            print_snapshot(get_snapshot())
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\nExiting.")


if __name__ == "__main__":
    main()
