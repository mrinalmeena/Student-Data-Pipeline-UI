# Student Data Pipeline & UI

A Streamlit-based application for cleaning, validating, filtering, shortlisting, and exporting student data from a raw CSV dataset.

## Overview

The application provides a simple workflow for processing raw student records:

1. Upload a student CSV file.
2. Automatically clean and normalize the data.
3. Validate and recalculate student Total scores.
4. Remove exact duplicate records.
5. Set a minimum Total score for shortlisting.
6. Manage student Active/Debarred status.
7. Automatically exclude debarred students from the shortlist.
8. Export Active students, Debarred students, or the final shortlist as CSV files.

## Features

### CSV Upload

- Upload student data directly through the Streamlit interface.
- CSV files are processed automatically after upload.

### Data Cleaning

The cleaning pipeline handles:

- Column-name normalization.
- Student-name normalization.
- Gender normalization.
- Grade normalization.
- Conversion of academic scores to numeric values.
- Missing subject scores.
- Exact duplicate records.
- Validation and recalculation of the `Total` column.

### Total Validation

The `Total` score is calculated using

```text
Total = Math + Science + English