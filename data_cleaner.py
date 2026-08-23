import pandas as pd


REQUIRED_COLUMNS = [
    "Name",
    "Gender",
    "Grade",
    "Math",
    "Science",
    "English",
    "Total",
]


# --------------------------------------------------
# COLUMN CLEANING
# --------------------------------------------------

def clean_column_names(df):
    """
    Standardize column names.
    """

    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    column_mapping = {
        "name": "Name",
        "gender": "Gender",
        "grade": "Grade",
        "math": "Math",
        "science": "Science",
        "english": "English",
        "total": "Total",
    }

    df = df.rename(columns=column_mapping)

    return df


# --------------------------------------------------
# NAME CLEANING
# --------------------------------------------------

def clean_names(df):
    """
    Remove surrounding quotes, extra spaces and
    normalize capitalization in student names.
    """

    df = df.copy()

    original_names = df["Name"].copy()

    df["Name"] = (
        df["Name"]
        .astype(str)
        .str.strip()
        .str.strip('"')
        .str.strip("'")
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

    changes = (
        original_names.astype(str).str.strip()
        != df["Name"].astype(str)
    ).sum()

    return df, int(changes)


# --------------------------------------------------
# GENDER CLEANING
# --------------------------------------------------

def clean_gender(df):
    """
    Normalize common gender representations.
    Missing or unrecognized values become Unknown.
    """

    df = df.copy()

    original_gender = df["Gender"].copy()

    gender_map = {
        "m": "Male",
        "male": "Male",
        "man": "Male",
        "f": "Female",
        "female": "Female",
        "woman": "Female",
    }

    cleaned_gender = (
        df["Gender"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map(gender_map)
        .fillna("Unknown")
    )

    changes = (
        original_gender.astype(str).str.strip()
        != cleaned_gender.astype(str)
    ).sum()

    df["Gender"] = cleaned_gender

    return df, int(changes)


# --------------------------------------------------
# GRADE CLEANING
# --------------------------------------------------

def clean_grade(df):
    """
    Normalize values such as 'Grade 10' and '10'
    into a numeric grade.
    """

    df = df.copy()

    original_grade = df["Grade"].copy()

    cleaned_grade = (
        df["Grade"]
        .astype(str)
        .str.strip()
        .str.replace(
            r"(?i)^grade\s*",
            "",
            regex=True
        )
    )

    cleaned_grade = pd.to_numeric(
        cleaned_grade,
        errors="coerce"
    )

    changes = (
        original_grade.astype(str).str.strip()
        != cleaned_grade.astype(str)
    ).sum()

    df["Grade"] = cleaned_grade

    return df, int(changes)


# --------------------------------------------------
# NUMERIC CLEANING
# --------------------------------------------------

def clean_numeric_columns(df):
    """
    Convert academic score columns into numeric values.
    Invalid values become missing values.
    """

    df = df.copy()

    numeric_columns = [
        "Math",
        "Science",
        "English",
        "Total",
    ]

    invalid_values = 0

    for column in numeric_columns:

        original = df[column].copy()

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        invalid_values += (
            original.notna() &
            df[column].isna()
        ).sum()

    return df, int(invalid_values)


# --------------------------------------------------
# MISSING VALUE HANDLING
# --------------------------------------------------

def handle_missing_values(df):
    """
    Handle missing academic scores.

    Missing subject marks are treated as zero because
    Total is calculated from the three subject scores.
    """

    df = df.copy()

    score_columns = [
        "Math",
        "Science",
        "English",
    ]

    missing_values = int(
        df[score_columns].isna().sum().sum()
    )

    df[score_columns] = df[score_columns].fillna(0)

    return df, missing_values


# --------------------------------------------------
# DUPLICATE REMOVAL
# --------------------------------------------------

def remove_duplicates(df):
    """
    Remove completely identical records.
    """

    df = df.copy()

    before = len(df)

    df = df.drop_duplicates(
        keep="first"
    )

    removed = before - len(df)

    return df, int(removed)


# --------------------------------------------------
# TOTAL VALIDATION
# --------------------------------------------------

def recalculate_total(df):
    """
    Recalculate Total using:
    Math + Science + English
    """

    df = df.copy()

    calculated_total = (
        df["Math"]
        + df["Science"]
        + df["English"]
    )

    incorrect_totals = (
        df["Total"] != calculated_total
    ).sum()

    df["Total"] = calculated_total

    return df, int(incorrect_totals)


# --------------------------------------------------
# COMPLETE CLEANING PIPELINE
# --------------------------------------------------

def clean_student_data(df):

    stats = {
        "original_records": len(df),
        "clean_records": 0,
        "duplicates_removed": 0,
        "name_values_cleaned": 0,
        "gender_values_cleaned": 0,
        "grade_values_cleaned": 0,
        "invalid_numeric_values": 0,
        "missing_values_handled": 0,
        "totals_recalculated": 0,
    }


    # --------------------------------------------------
    # 1. STANDARDIZE COLUMN NAMES
    # --------------------------------------------------

    df = clean_column_names(df)


    # --------------------------------------------------
    # 2. VALIDATE REQUIRED COLUMNS
    # --------------------------------------------------

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )


    # --------------------------------------------------
    # 3. CLEAN TEXT / CATEGORY VALUES
    # --------------------------------------------------

    df, name_changes = clean_names(df)
    stats["name_values_cleaned"] = name_changes

    df, gender_changes = clean_gender(df)
    stats["gender_values_cleaned"] = gender_changes

    df, grade_changes = clean_grade(df)
    stats["grade_values_cleaned"] = grade_changes


    # --------------------------------------------------
    # 4. CONVERT NUMERIC VALUES
    # --------------------------------------------------

    df, invalid_numeric = clean_numeric_columns(df)

    stats["invalid_numeric_values"] = invalid_numeric


    # --------------------------------------------------
    # 5. HANDLE MISSING VALUES
    # --------------------------------------------------

    df, missing_values = handle_missing_values(df)

    stats["Missing Cells Handled"] = missing_values


    # --------------------------------------------------
    # 6. REMOVE EXACT DUPLICATES
    # --------------------------------------------------

    df, duplicates_removed = remove_duplicates(df)

    stats["duplicates_removed"] = duplicates_removed


    # --------------------------------------------------
    # 7. RECALCULATE TOTAL
    # --------------------------------------------------

    df, totals_recalculated = recalculate_total(df)

    stats["totals_recalculated"] = totals_recalculated


    # --------------------------------------------------
    # 8. DEFAULT STATUS
    # --------------------------------------------------

    df["Status"] = "Active"


    # --------------------------------------------------
    # FINAL COUNT
    # --------------------------------------------------

    stats["clean_records"] = len(df)


    return df, stats