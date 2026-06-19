# Scripting-

Practical Python automation scripts for everyday productivity, system monitoring, and file management.

## Scripts

### `time/time_checker.py` — World Clock & Time Difference
No dependencies.

```bash
python time/time_checker.py                          # world clock for 6 cities
python time/time_checker.py diff "New York" "Tokyo"  # time difference
python time/time_checker.py "London" "Kathmandu"     # custom cities
python time/time_checker.py list                     # all available cities
```

---

### `weather/weather.py` — Current Weather & Forecast
Uses [Open-Meteo](https://open-meteo.com/) — free, no API key needed.

```bash
python weather/weather.py "Kathmandu"
python weather/weather.py "New York" --forecast
python weather/weather.py "London" --units imperial
```

---

### `email/send_email.py` — Automated Email Sender
Uses Gmail SMTP. Requires a [Gmail App Password](https://myaccount.google.com/apppasswords).

```bash
export EMAIL_ADDRESS="you@gmail.com"
export EMAIL_PASSWORD="your_app_password"

python email/send_email.py --to friend@email.com --subject "Hi" --body "Hello"
python email/send_email.py --to user@email.com --template welcome --name "Alice"
python email/send_email.py --to boss@work.com --subject "Report" --body "See attached" --attach report.pdf
```

---

### `system/monitor.py` — Live System Monitor
Requires: `pip install psutil`

```bash
python system/monitor.py             # live view, refreshes every 2s
python system/monitor.py --once      # print once and exit
python system/monitor.py --interval 5
```

---

### `system/disk_usage.py` — Disk Usage Visualizer

```bash
python system/disk_usage.py ~
python system/disk_usage.py ~/Downloads --depth 2
python system/disk_usage.py /var/log --top 20
```

---

### `files/organizer.py` — Directory Organizer
Sorts files into subfolders by type (Images, Documents, Code, Data, etc.).

```bash
python files/organizer.py ~/Downloads          # dry run
python files/organizer.py ~/Downloads --move   # apply
python files/organizer.py ~/Downloads --undo   # undo last run
```

---

### `files/bulk_rename.py` — Bulk File Renamer

```bash
python files/bulk_rename.py ~/Photos --prefix "trip_" --dry-run
python files/bulk_rename.py ~/Photos --prefix "trip_" --apply
python files/bulk_rename.py ~/Reports --replace "draft" "final" --apply
python files/bulk_rename.py ~/Music --lower --apply
python files/bulk_rename.py ~/Images --sequence --start 1 --apply
```

---

## License

MIT
