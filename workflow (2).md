# Original-to-output workflow

1. Open `practice-data.csv` and review its six source fields and 24 fictional records.
2. Keep `practice-data.csv` unchanged as the original input.
3. Read `interface-spec.md`. The sensor-to-unit mapping is documented as an assumption because the source dictionary does not provide engineering units.
4. Run `python validate.py` from this project folder. The script validates the input and creates `sensor-interface-output.csv`.
5. Confirm that the output preserves all six original fields and appends `value_unit` and `threshold_unit`.
6. Compare the console results with `validation-template.csv` and `validation-log.txt`.

## Reproduction
- Requirement: Python 3.8 or newer.
- Run from this directory: `python validate.py`
- Uses only the Python standard library (`csv`, `datetime`, `pathlib`, and `tempfile`).
- No packages, accounts, credentials, network access, or hardware are required.
- The script does not modify the original `practice-data.csv`.
