import csv

output_file = "working_files/validation-template_working.csv"


def validate_input(data):
    required_signals = ["reset", "enable", "input_a", "input_b"]

    
    for signal in required_signals:
        if data[signal].strip() == "":
            return f"INCOMPLETE: {signal} is empty"


    for signal in required_signals:
        if data[signal] not in ["0", "1"]:
            return f"INVALID: {signal} must be 0 or 1"

    
    result = int(
        data["reset"] == "0"
        and data["enable"] == "1"
        and data["input_a"] == "1"
        and data["input_b"] == "1"
    )

    return f"VALID: calculated output = {result}"


tests = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "data": {
            "reset": "0",
            "enable": "1",
            "input_a": "1",
            "input_b": "1"
        },
        "expected": "VALID: calculated output = 1"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "data": {
            "reset": "0",
            "enable": "1",
            "input_a": "",
            "input_b": "1"
        },
        "expected": "INCOMPLETE: input_a is empty"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "data": {
            "reset": "0",
            "enable": "1",
            "input_a": "2",
            "input_b": "1"
        },
        "expected": "INVALID: input_a must be 0 or 1"
    }
]

results = []

for test in tests:
    observed = validate_input(test["data"])

    if observed == test["expected"]:
        status = "PASS"
    else:
        status = "FAIL"

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": status,
        "evidence": "validate_inputs.py terminal output"
    })

    print(
        test["test_id"],
        "| Expected:", test["expected"],
        "| Observed:", observed,
        "|", status
    )

with open(output_file, "w", newline="") as file:
    fieldnames = [
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print("\nValidation results saved successfully.")