"""Clean the starter CSV and import its rows into a new SQLite database."""

import csv
import sqlite3
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
FIELDS = ["device_id", "device_type", "status", "assigned_to"]


def clean_devices():
    devices = {}
    with (FOLDER / "devices_raw.csv").open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source)
        if [name.strip() for name in next(reader)] != FIELDS:
            raise ValueError("Unexpected CSV headings.")
        for row in reader:
            if not row:
                continue
            device_id, kind, status, owner = [value.strip() for value in row]
            device_id = device_id.upper()
            kind = kind.title()
            status = status.title()
            if not (device_id and kind and owner):
                raise ValueError(f"Incomplete device on line {reader.line_num}.")

            # Only merge matching records. Never guess between conflicting values.
            if device_id in devices:
                _, old_kind, old_status, old_owner = devices[device_id]
                if (kind, owner) != (old_kind, old_owner):
                    raise ValueError(f"Conflicting device details for {device_id}.")
                if status and old_status and status != old_status:
                    raise ValueError(f"Conflicting statuses for {device_id}.")
                status = status or old_status
            devices[device_id] = (device_id, kind, status, owner)

    for device_id, _, status, _ in devices.values():
        if status not in ("Active", "Repair", "Spare"):
            raise ValueError(f"Missing or unknown status for {device_id}.")
    return sorted(devices.values())


def main():
    database = FOLDER / "devices.db"
    if database.exists():
        raise SystemExit("Keep your existing database safe. Use a fresh folder to rebuild.")
    rows = clean_devices()
    clean_file = FOLDER / "devices_clean.csv"
    with clean_file.open("w", encoding="utf-8", newline="") as target:
        writer = csv.writer(target)
        writer.writerow(FIELDS)
        writer.writerows(rows)

    connection = sqlite3.connect(database)
    try:
        with connection, clean_file.open(encoding="utf-8", newline="") as source:
            reader = csv.reader(source)
            next(reader)  # Skip the headings.
            connection.execute("""
                CREATE TABLE devices (
                    device_id TEXT NOT NULL PRIMARY KEY CHECK(length(trim(device_id)) > 0),
                    device_type TEXT NOT NULL CHECK(length(trim(device_type)) > 0),
                    status TEXT NOT NULL CHECK (status IN ('Active', 'Repair', 'Spare')),
                    assigned_to TEXT NOT NULL CHECK(length(trim(assigned_to)) > 0)
                )
            """)
            connection.executemany("INSERT INTO devices VALUES (?, ?, ?, ?)", reader)
    finally:
        connection.close()
    print(f"Imported {len(rows)} devices into devices.db.")


if __name__ == "__main__":
    main()
