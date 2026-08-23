# Student Data Pipeline & UI

## Overview

This project is a Streamlit-based student data processing application that cleans, validates, filters, shortlists, and exports student records from raw CSV files.

The application enforces strict data quality rules on the expected columns: Name, Gender, Grade, Math, Science, English, and Total.

## Data Quality Rules

### Name Normalization
- Removes unnecessary spaces
- Strips surrounding quotation marks
- Normalizes capitalization

### Gender Normalization
- Standardizes common representations such as M/male/Male to Male
- Standardizes F/female/Female to Female
- Missing or unrecognized values are categorized as "Unknown"

### Grade Normalization
- Extracts numeric values from strings
- Example: "Grade 10" is converted to numeric 10

### Numeric Score Conversion
- Ensures Math, Science, English, and Total columns are strictly numeric

### Missing Value Handling
- Missing scores in Math, Science, or English are treated as 0 before the total is calculated

### Exact Duplicate Removal
- Completely identical rows are removed using exact duplicate detection
- Similar names are not automatically treated as duplicates

### Total Validation & Recalculation
- Incorrect or missing Total values are overwritten using the formula:

```text
Total = Math + Science + English
```

## Shortlisting

The application features a live, dynamic shortlisting system. Users can adjust a minimum score threshold, and the shortlist updates instantly.

A student is included in the live shortlist only when they meet the following logic:

```text
Total >= Minimum Total Score
AND
Status = Active
```

The shortlist interface displays real-time statistics:

- Matched Students: The count of students meeting the criteria
- Average Total: The mean score of the shortlisted group

## Export

Users can export the processed data at any time. Three distinct CSV downloads are available:

- active_students.csv: Contains all students currently marked as "Active", regardless of their score
- debarred_students.csv: Contains all students currently marked as "Debarred"
- student_shortlist.csv: The final filtered dataset, containing only students who satisfy both Total >= Minimum Total Score and Status == Active

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Core application logic and backend development |
| Pandas | Data processing, cleaning, and transformation |
| Streamlit | Interactive web interface and frontend state management |

## Setup

Follow these commands to run the application locally:

### 1. Clone the repository

```bash
git clone https://github.com/mrinalmeena/Student-Data-Pipeline-UI.git
```

### 2. Navigate to the project directory

```bash
cd Student-Data-Pipeline-UI
```

### 3. Create a virtual environment

For macOS/Linux:

```bash
python3 -m venv venv
```

For Windows:

```bash
python -m venv venv
```

### 4. Activate the environment

For macOS/Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

By default, Streamlit will start a local server and host the application at http://localhost:8501.

## Project Structure

```text
Student-Data-Pipeline-UI/
├── app.py                # Streamlit UI, filtering, status management, shortlist, statistics, and exports
├── data_cleaner.py       # Data cleaning and validation pipeline
├── requirements.txt      # Project dependencies
├── README.md             # Project documentation
└── .gitignore            # Ignored files and directories
```

## Live Demo

Live Application: https://student-data-pipeline-ui.streamlit.app

Note: This is a placeholder; cloud deployment is pending.

## Video Demonstration

90-Second Demo: YOUR_VIDEO_URL

Note: Placeholder URL.

The video demonstration covers:

- CSV upload process
- Automated data cleaning steps
- Score total recalculation
- Applying the Minimum Total filter
- Toggling Active/Debarred status
- Live shortlist updates
- CSV dataset export functionality

## GitHub

Repository: https://github.com/mrinalmeena/Student-Data-Pipeline-UI

## Author

Mrinal Meena

Delhi Technological University

