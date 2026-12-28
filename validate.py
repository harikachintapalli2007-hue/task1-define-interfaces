import csv
from datetime import datetime
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "practice-data.csv"
OUTPUT = ROOT / "sensor-interface-output.csv"
UNITS = {"voltage": "V", "current": "A", "temperature": "degC"}
ALLOWED_STATUS = {"open", "pending", "closed"}
REQUIRED = {"sample_id", "timestamp", "sensor", "value", "threshold", "status"}
OUTPUT_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold",
                 "status", "value_unit", "threshold_unit"]


def validate_record(row):
    missing = [key for key in REQUIRED if key not in row or row[key] is None or row[key].strip() == ""]
    if missing:
        raise ValueError("Missing required field(s): " + ", ".join(sorted(missing)))
    if row["sensor"] not in UNITS:
        raise ValueError("Unsupported sensor: " + row["sensor"])
    if row["status"] not in ALLOWED_STATUS:
        raise ValueError("Unsupported status: " + row["status"])
    try:
        float(row["value"])
        float(row["threshold"])
    except (TypeError, ValueError):
        raise ValueError("value and threshold must be numeric")
    try:
        stamp = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("timestamp must be ISO 8601")
    if stamp.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    return UNITS[row["sensor"]]


def read_input(path):
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("Input is empty or has no header")
        if not REQUIRED.issubset(set(reader.fieldnames)):
            raise ValueError("Required CSV columns are missing")
        records = list(reader)
    if not records:
        raise ValueError("Input contains no data records")
    seen = set()
    for row in records:
        validate_record(row)
        if row["sample_id"] in seen:
            raise ValueError("Duplicate sample_id: " + row["sample_id"])
        seen.add(row["sample_id"])
    return records


def create_output(records):
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        for row in records:
            unit = UNITS[row["sensor"]]
            output_row = dict(row)
            output_row["value_unit"] = unit
            output_row["threshold_unit"] = unit
            writer.writerow(output_row)


def main():
    # T01: Normal supplied input and output mapping
    records = read_input(INPUT)
    if len(records) != 24:
        raise AssertionError("Expected 24 records; found " + str(len(records)))
    if validate_record(records[0]) != "V":
        raise AssertionError("SAMPLE-0001 should map to V")
    create_output(records)
    print("T01 Normal input: PASS - 24 records accepted; SAMPLE-0001 unit = V")

    # T02: Empty dataset must be rejected
    with tempfile.TemporaryDirectory() as temp_dir:
        empty_path = Path(temp_dir) / "empty-test.csv"
        empty_path.write_text(",".join(sorted(REQUIRED)) + "\n", encoding="utf-8")
        try:
            read_input(empty_path)
            raise AssertionError("Empty input unexpectedly accepted")
        except ValueError as exc:
            if str(exc) != "Input contains no data records":
                raise
            print("T02 Empty input: PASS - rejected as expected (" + str(exc) + ")")

    # T03: Unsupported sensor must be rejected
    invalid = dict(records[0])
    invalid["sensor"] = "humidity"
    try:
        validate_record(invalid)
        raise AssertionError("Unsupported sensor unexpectedly accepted")
    except ValueError as exc:
        if str(exc) != "Unsupported sensor: humidity":
            raise
        print("T03 Unsupported sensor: PASS - rejected as expected (" + str(exc) + ")")


if __name__ == "__main__":
    main()
