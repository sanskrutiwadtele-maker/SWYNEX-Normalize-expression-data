import pandas as pd
from pathlib import Path

# Project folder
folder = Path(__file__).parent

# Input file
input_file = folder / "practice-data (1).csv"

# Required columns
required_columns = [
    "sample_id",
    "gene_id",
    "condition",
    "raw_count",
    "library_size"
]


def normalize_expression(data):
    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    result = data.copy()

    # Check missing values
    if result[required_columns].isnull().any().any():
        raise ValueError("Missing or empty input values found.")

    # Convert numeric columns
    result["raw_count"] = pd.to_numeric(
        result["raw_count"], errors="raise"
    )

    result["library_size"] = pd.to_numeric(
        result["library_size"], errors="raise"
    )

    # Check invalid values
    if (result["raw_count"] < 0).any():
        raise ValueError("Raw counts cannot be negative.")

    if (result["library_size"] <= 0).any():
        raise ValueError("Library size must be greater than zero.")

    # CPM normalization
    result["normalized_count_cpm"] = (
        result["raw_count"] / result["library_size"]
    ) * 1000000

    return result


# Read original dataset
data = pd.read_csv(
    input_file,
    dtype={
        "sample_id": "string",
        "gene_id": "string",
        "condition": "string"
    }
)

# Normalize expression data
normalized = normalize_expression(data)

# Save normalized output
output_file = folder / "normalized_counts.csv"
normalized.to_csv(output_file, index=False)

# Inspect zero counts
zero_count = (normalized["raw_count"] == 0).sum()

report = (
    f"Total records: {len(normalized)}\n"
    f"Zero raw counts: {zero_count}\n"
    f"Non-zero raw counts: "
    f"{len(normalized) - zero_count}\n"
)

(folder / "zero_count_report.txt").write_text(report)

# Validation tests
validation = []

def record_test(test_id, test_case, expected, function):
    try:
        observed = function()
        passed = observed == expected
    except ValueError as error:
        observed = str(error)
        passed = isinstance(expected, str) and observed == expected

    validation.append({
        "test_id": test_id,
        "test_case": test_case,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": "Python validation test"
    })


# T01: Normal input
record_test(
    "T01",
    "Normal input",
    100000.0,
    lambda: normalize_expression(
        pd.DataFrame({
            "sample_id": ["S1"],
            "gene_id": ["G1"],
            "condition": ["control"],
            "raw_count": [100],
            "library_size": [1000]
        })
    )["normalized_count_cpm"].iloc[0]
)

# T02: Missing input
record_test(
    "T02",
    "Missing or empty input",
    "Missing or empty input values found.",
    lambda: normalize_expression(
        pd.DataFrame({
            "sample_id": ["S1"],
            "gene_id": ["G1"],
            "condition": ["control"],
            "raw_count": [None],
            "library_size": [1000]
        })
    )
)

# T03: Constraint violation
record_test(
    "T03",
    "Constraint violation",
    "Raw counts cannot be negative.",
    lambda: normalize_expression(
        pd.DataFrame({
            "sample_id": ["S1"],
            "gene_id": ["G1"],
            "condition": ["control"],
            "raw_count": [-5],
            "library_size": [1000]
        })
    )
)

# Save validation results
validation_file = folder / "validation_results.csv"
pd.DataFrame(validation).to_csv(
    validation_file, index=False
)

print("Normalization completed successfully!")
print(f"Total records: {len(normalized)}")
print(f"Zero raw counts: {zero_count}")
print(f"Output saved: {output_file.name}")
print(f"Validation saved: {validation_file.name}")