"""
time_checker.py — World clock and time difference calculator.

Usage:
    python time_checker.py                    # show clocks for preset cities
    python time_checker.py diff "New York" "Tokyo"
    python time_checker.py diff "London" "Kathmandu"
"""

import sys
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

CITY_ZONES = {
    "New York":    "America/New_York",
    "Los Angeles": "America/Los_Angeles",
    "Chicago":     "America/Chicago",
    "London":      "Europe/London",
    "Paris":       "Europe/Paris",
    "Dubai":       "Asia/Dubai",
    "Kathmandu":   "Asia/Kathmandu",
    "Mumbai":      "Asia/Kolkata",
    "Tokyo":       "Asia/Tokyo",
    "Sydney":      "Australia/Sydney",
    "Singapore":   "Asia/Singapore",
    "Nairobi":     "Africa/Nairobi",
    "São Paulo":   "America/Sao_Paulo",
    "Toronto":     "America/Toronto",
}

DEFAULT_CITIES = [
    "New York", "London", "Dubai", "Kathmandu", "Tokyo", "Sydney"
]


def get_time(city: str) -> datetime:
    zone_name = CITY_ZONES.get(city)
    if not zone_name:
        raise ValueError(f"Unknown city: '{city}'. Available: {', '.join(CITY_ZONES)}")
    return datetime.now(ZoneInfo(zone_name))


def show_world_clock(cities: list[str]) -> None:
    print(f"\n{'City':<16} {'Date':<14} {'Time':<10} {'UTC Offset'}")
    print("─" * 54)
    for city in cities:
        try:
            t = get_time(city)
            offset = t.strftime("%z")
            offset_fmt = f"UTC{offset[:3]}:{offset[3:]}"
            print(f"{city:<16} {t.strftime('%a %d %b'):<14} {t.strftime('%H:%M:%S'):<10} {offset_fmt}")
        except ValueError as e:
            print(f"{city:<16} Error: {e}")
    print()


def show_time_diff(city_a: str, city_b: str) -> None:
    ta = get_time(city_a)
    tb = get_time(city_b)

    offset_a = ta.utcoffset().total_seconds() / 3600
    offset_b = tb.utcoffset().total_seconds() / 3600
    diff = abs(offset_b - offset_a)
    hours = int(diff)
    minutes = int((diff - hours) * 60)

    ahead = city_b if offset_b > offset_a else city_a
    behind = city_a if offset_b > offset_a else city_b

    print(f"\n  {city_a:<14} {ta.strftime('%a %H:%M %Z')}")
    print(f"  {city_b:<14} {tb.strftime('%a %H:%M %Z')}")
    print(f"\n  Difference: {hours}h {minutes:02d}m  —  {ahead} is ahead of {behind}\n")


def main():
    args = sys.argv[1:]

    if not args:
        show_world_clock(DEFAULT_CITIES)
        return

    if args[0] == "diff" and len(args) == 3:
        show_time_diff(args[1], args[2])
        return

    if args[0] == "list":
        print("\nAvailable cities:")
        for city in sorted(CITY_ZONES):
            print(f"  {city}")
        print()
        return

    show_world_clock(args)


if __name__ == "__main__":
    main()
