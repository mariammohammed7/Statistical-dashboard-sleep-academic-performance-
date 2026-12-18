"""Local dashboard server. Builds a SQLite database from data/cmu-sleep.csv on first run."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import csv
import sqlite3
import threading
import webbrowser

ROOT = Path(__file__).resolve().parent
CSV_FILE = ROOT / "data" / "cmu-sleep.csv"
DB_FILE = ROOT / "data" / "cmu-sleep.db"
PORT = 8000


def initialize_database():
    """Import original rows, retaining blanks as SQL NULL and source column names."""
    with CSV_FILE.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        columns = reader.fieldnames
        rows = list(reader)
    if not columns:
        raise RuntimeError("The CSV has no header row")
    quoted = ", ".join('"' + c.replace('"', '""') + '" TEXT' for c in columns)
    names = ", ".join('"' + c.replace('"', '""') + '"' for c in columns)
    marks = ", ".join("?" for _ in columns)
    with sqlite3.connect(DB_FILE) as db:
        db.execute("DROP TABLE IF EXISTS sleep_records")
        db.execute(f"CREATE TABLE sleep_records ({quoted})")
        db.executemany(
            f"INSERT INTO sleep_records ({names}) VALUES ({marks})",
            [[row.get(c) or None for c in columns] for row in rows],
        )
        db.execute('CREATE INDEX IF NOT EXISTS idx_sleep_study ON sleep_records("study")')
        db.execute('CREATE INDEX IF NOT EXISTS idx_sleep_cohort ON sleep_records("cohort")')
        db.commit()
    return len(rows)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, fmt, *args):
        print(f"{self.address_string()} - {fmt % args}")


if __name__ == "__main__":
    count = initialize_database()
    print(f"SQLite database ready: {DB_FILE} ({count} source rows)")
    print(f"Dashboard: http://127.0.0.1:{PORT}")
    threading.Timer(1.0, lambda: webbrowser.open(f"http://127.0.0.1:{PORT}")).start()
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")

