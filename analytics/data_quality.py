
import pandas as pd


REQUIRED_COLUMNS = [
    "Id",
    "Product_Name",
    "User_Comment",
    "Date",
    "Feature_Type"
]


def validate_dataset(df: pd.DataFrame) -> dict:
    """
    Validate an uploaded Safety Insights dataset.

    Returns a structured quality report.
    Does not modify the original DataFrame.
    """

    errors = []
    warnings = []
    checks = []

    total_records = len(df)
    columns = list(df.columns)

    # 1. Check whether the dataset is empty
    if df.empty:
        errors.append("The uploaded dataset is empty.")

    # 2. Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in columns
    ]

    if missing_columns:
        errors.append(
            f"Missing required columns: {missing_columns}"
        )
    else:
        checks.append({
            "check": "Required columns",
            "status": "passed",
            "details": "All required columns are present."
        })

    # Stop column-dependent checks if required columns are missing
    available_required = [
        col for col in REQUIRED_COLUMNS
        if col in columns
    ]

    # 3. Check missing and blank values
    for col in available_required:

        missing_count = int(df[col].isna().sum())

        blank_count = int(
            df[col]
            .astype("string")
            .str.strip()
            .eq("")
            .fillna(False)
            .sum()
        )

        total_missing = missing_count + blank_count

        if total_missing > 0:

            message = (
                f"{col} contains {total_missing} "
                "missing or blank values."
            )

            if col in ["Id", "User_Comment", "Date"]:
                errors.append(message)
            else:
                warnings.append(message)

        else:
            checks.append({
                "check": f"{col} completeness",
                "status": "passed",
                "details": "No missing or blank values."
            })

    # 4. Check duplicate feedback IDs
    if "Id" in columns:

        ids = df["Id"].astype("string").str.strip()

        duplicate_ids = int(
            ids[ids.notna() & ids.ne("")]
            .duplicated()
            .sum()
        )

        if duplicate_ids > 0:
            errors.append(
                f"Found {duplicate_ids} duplicate feedback IDs."
            )
        else:
            checks.append({
                "check": "Unique feedback IDs",
                "status": "passed",
                "details": "No duplicate feedback IDs found."
            })

    # 5. Check duplicate complete rows
    duplicate_rows = int(df.duplicated().sum())

    if duplicate_rows > 0:
        warnings.append(
            f"Found {duplicate_rows} duplicate complete rows."
        )
    else:
        checks.append({
            "check": "Duplicate rows",
            "status": "passed",
            "details": "No duplicate complete rows found."
        })

    # 6. Validate dates
    if "Date" in columns:

        parsed_dates = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

        invalid_dates = int(parsed_dates.isna().sum())

        if invalid_dates > 0:
            errors.append(
                f"Found {invalid_dates} missing or invalid dates."
            )
        else:
            checks.append({
                "check": "Date validity",
                "status": "passed",
                "details": "All dates are valid."
            })

    # 7. Check unexpected columns
    unexpected_columns = [
        col for col in columns
        if col not in REQUIRED_COLUMNS
        and col not in ["customer_id", "user_kind"]
    ]

    if unexpected_columns:
        warnings.append(
            f"Unexpected columns found: {unexpected_columns}"
        )

    # 8. Specifically flag exported DataFrame index columns
    unnamed_columns = [
        col for col in columns
        if str(col).startswith("Unnamed:")
    ]

    if unnamed_columns:
        warnings.append(
            f"Possible exported index columns found: "
            f"{unnamed_columns}. Review before analysis."
        )

    # 9. Build final report
    quality_status = "failed" if errors else "passed"

    return {
        "quality_status": quality_status,
        "ready_for_analysis": len(errors) == 0,
        "total_records": total_records,
        "total_columns": len(columns),
        "missing_columns": missing_columns,
        "duplicate_rows": duplicate_rows,
        "errors": errors,
        "warnings": warnings,
        "checks": checks
    }
