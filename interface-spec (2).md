# Sensor Monitor – Virtual Sensor Interface Specification

## 1. Purpose
This document defines a file-based virtual interface for a simulated sensor monitor. It uses fictional practice data only and does not connect to physical sensors or production systems.

## 2. Interface format
- Transport: CSV file, one record per sample
- Encoding: UTF-8
- Header row: required
- Input fields: `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, `status`
- Output fields: all six input fields, followed by `value_unit` and `threshold_unit`

| Field | Data type | Required | Unit / format | Description |
|---|---|---:|---|---|
| sample_id | string | Yes | Text identifier | Unique sample identifier; preserve leading zeros and text form. |
| timestamp | string | Yes | ISO 8601 with timezone | Time the sample was recorded; `Z` is accepted. |
| sensor | string | Yes | voltage, current, temperature | Virtual sensor channel. |
| value | numeric | Yes | Depends on sensor | Fictional measured value. |
| threshold | numeric | Yes | Same as value | Fictional comparison threshold. |
| status | string | Yes | open, pending, closed | Supplied workflow label; preserved unchanged. |
| value_unit | string | Output | V, A, degC | Unit assigned from the documented sensor mapping. |
| threshold_unit | string | Output | Same as value_unit | Threshold unit; must match the value unit. |

## 3. Sensor-to-unit mapping (design assumption)
- voltage → volts (`V`)
- current → amperes (`A`)
- temperature → degrees Celsius (`degC`)

The source dictionary does not define engineering units. This mapping is an explicit interface-design assumption for this exercise, not verified physical measurement metadata or calibration.

## 4. Data and validation rules
- All six source fields must be present and non-empty.
- `sample_id` is text and must be unique.
- `timestamp` must parse as ISO 8601 and include a timezone.
- `sensor` must be one of the three supported names.
- `value` and `threshold` must be numeric.
- `status` must be `open`, `pending`, or `closed`.
- Output unit fields are generated from the sensor mapping and must match.
- No arbitrary operating range is imposed because no calibrated ranges were supplied.
- Negative values are not rejected solely because of their sign.
- Missing values are rejected; they are never imputed.

## 5. Example output record
`SAMPLE-0001,2026-01-01T08:00:00Z,voltage,42,60,open,V,V`

## 6. Interface behavior and limitations
The output preserves source identifiers, timestamps, sensor names, values, thresholds, and statuses, and appends unit metadata. The status field is not recalculated from threshold comparisons.

This is a file-based virtual interface only. It does not read hardware, calibrate sensors, define electrical protocols, or establish safe operating ranges.
