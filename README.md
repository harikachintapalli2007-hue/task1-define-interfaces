# Task 1 – Define Interfaces
**Embedded Systems Internship | Simulated Sensor Monitor**

## Objective
Define a file-based virtual sensor interface using fictional practice data.

## Files
- `practice-data.csv` – original six-column input, 24 records
- `sensor-interface-output.csv` – original fields plus unit metadata
- `interface-spec.md` – interface fields, units, assumptions, and constraints
- `validation-template.csv` – three validation cases
- `validate.py` – local validation script
- `workflow.md` – workflow and reproduction instructions
- `validation-log.txt` – sample successful test output

## Assumed unit mapping
- Voltage: V
- Current: A
- Temperature: degC

These are interface-design assumptions only; they are not verified physical units.

## Run
Use Python 3.8 or newer:
```bash
python validate.py
```
The script checks the 24 input records, rejects an empty dataset, rejects an unsupported sensor, and writes the output CSV.

## Validation
T01 Normal input – PASS  
T02 Empty input – PASS  
T03 Unsupported sensor – PASS

## Limitation
This is a CSV-based virtual interface. It does not communicate with physical hardware, calibrate sensors, define electrical protocols, or establish safe operating ranges.
