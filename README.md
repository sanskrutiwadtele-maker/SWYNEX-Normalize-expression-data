ask 2: Normalize Expression Data

Project Overview

This project performs normalization of simulated gene expression data using Counts Per Million (CPM).

The dataset contains 160 records and five input columns.

Objectives

- Normalize raw gene expression counts by library size.
- Inspect zero counts.
- Validate normal and invalid input cases.
- Save normalized results.

Input Dataset

File: practice-data (1).csv

Columns:

- sample_id
- gene_id
- condition
- raw_count
- library_size

Methodology

CPM normalization was used.

Formula:

CPM = (raw_count / library_size) × 1,000,000

Python and Pandas were used for data processing.

Results

- Total records: 160
- Zero raw counts: 0
- Non-zero raw counts: 160
- Normalization completed successfully.

Validation

Three validation cases were performed:

1. T01 – Normal input: PASS
2. T02 – Missing or empty input: PASS
3. T03 – Constraint violation: PASS

Output Files

- normalized_counts.csv
- zero_count_report.txt
- validation_results.csv

Assumptions and Limitations

- The supplied dataset contains simulated practice data.
- CPM was selected as the normalization method.
- Library sizes must be greater than zero.
- Raw counts cannot be negative.
- Missing input values are rejected.
- Results are educational and are not clinical or experimental evidence.

Tools Used

- Python 3.11.0
- Pandas 3.1.2
- Visual Studio Code

Conclusion

The simulated gene expression dataset was successfully normalized using CPM. Zero counts were inspected, and all three validation tests passed.