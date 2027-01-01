"""Data Analysis Advanced, Section 5: log.csv, the station log (invented). It agrees with the findings planted in scripts/make_bikes_db.py."""
import sys
from pathlib import Path

LOG = """date,station,note
2025-01-14,All,Snow. Some bike paths are closed
2025-06-02,Harbour,New map next to the bikes
2025-09-14,All,Heavy rain all day
2026-02-09,Museum,New lights
2026-04-13,Lighthouse,Station closed for building work
2026-05-25,Lighthouse,Station open again
2026-07-06,Market,Locks do not close. Bikes are back but the computer does not know it
2026-07-17,Market,Locks repaired
2026-08-01,All,New posters in the city
2026-08-15,All,City festival
2026-09-08,Beach,New bench
"""
(Path(sys.argv[1]) / "log.csv").write_text(LOG, encoding="utf-8")
