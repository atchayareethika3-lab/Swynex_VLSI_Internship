import csv
from pathlib import Path

# Locate the original dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR.parent / "01_Original_Data" / "practice-data.csv"
OUTPUT_FILE = BASE_DIR / "validation-results.csv"

required_fields = [
    "case_id", "reset", "enable",
    "input_a", "input_b", "expected_output"
]


def validate_record(record):
    # Check for missing or empty fields
    for field in required_fields:
        if field not in record or record[field] is None or record[field].strip() == "":
            return False, f"Missing or empty field: {field}"

    # Check that all signal values are binary
    signal_fields = [
        "reset", "enable", "input_a",
        "input_b", "expected_output"
    ]

    for field in signal_fields:
        try:
            value = int(record[field])
        except ValueError:
            return False, f"Non-numeric value in {field}"

        if value not in (0, 1):
            return False, f"Constraint violation in {field}: {value}"

    # Check expected output against the design equation
    reset = int(record["reset"])
    enable = int(record["enable"])
    input_a = int(record["input_a"])
    input_b = int(record["input_b"])
    expected = int(record["expected_output"])

    calculated = (1 - reset) & enable & input_a & input_b

    if calculated != expected:
        return False, "Expected output does not match logic equation"

    return True, "Valid record accepted"


# T01: Validate the original dataset
with open(DATA_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)

normal_valid = (
    len(records) == 16
    and all(validate_record(record)[0] for record in records)
)

# T02: Simulate a missing input_a
missing_record = {
    "case_id": "TEST_MISSING",
    "reset": "0",
    "enable": "1",
    "input_a": "",
    "input_b": "1",
    "expected_output": "0"
}

missing_valid, missing_message = validate_record(missing_record)

# T03: Simulate input_a = 2
invalid_record = {
    "case_id": "TEST_INVALID",
    "reset": "0",
    "enable": "1",
    "input_a": "2",
    "input_b": "1",
    "expected_output": "0"
}

invalid_valid, invalid_message = validate_record(invalid_record)


# Prepare validation results
results = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "Valid binary inputs accepted",
        "observed": f"{len(records)} records checked; "
                    f"{'all valid' if normal_valid else 'one or more invalid'}",
        "pass_fail": "PASS" if normal_valid else "FAIL",
        "evidence": "normal_input_validation.png"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "Missing input rejected",
        "observed": missing_message,
        "pass_fail": "PASS" if not missing_valid else "FAIL",
        "evidence": "missing_input_validation.png"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Non-binary input rejected",
        "observed": invalid_message,
        "pass_fail": "PASS" if not invalid_valid else "FAIL",
        "evidence": "constraint_validation.png"
    }
]

# Save results in CSV format
with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "test_id", "test_case", "expected",
            "observed", "pass_fail", "evidence"
        ]
    )
    writer.writeheader()
    writer.writerows(results)

# Display results
print("DATA VALIDATION RESULTS")
print("-----------------------")

for result in results:
    print(
        f"{result['test_id']} | "
        f"{result['test_case']} | "
        f"{result['observed']} | "
        f"{result['pass_fail']}"
    )

print("-----------------------")
print("Validation CSV saved:", OUTPUT_FILE.name)