
from pathlib import Path
import argparse
import json
import pandas as pd


def load_schema():
    project_root = Path(__file__).resolve().parents[2]
    schema_path = project_root / "config" / "dataset_schema.json"

    with open(schema_path, "r", encoding="utf-8") as file:
        schema = json.load(file)

    return schema


def validate_dataset(df, schema):
    errors = []
    warnings = []

    # 1. Check required columns
    required_columns = schema["required_columns"]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        errors.append(f"Missing required columns: {missing_columns}")
        return errors, warnings

    # 2. Check missing values
    for col in required_columns:
        missing = df[col].isna().sum()

        if missing > 0:
            errors.append(f"{col}: {missing} missing values")

    # 3. Check empty text and IDs
    for col in ["fact_check_id", "claim_text"]:
        empty = df[col].astype("string").str.strip().eq("").sum()

        if empty > 0:
            errors.append(f"{col}: {empty} empty values")

    # 4. Check duplicate IDs
    duplicate_ids = df["fact_check_id"].duplicated().sum()

    if duplicate_ids > 0:
        errors.append(
            f"Duplicate fact_check_id values: {duplicate_ids}"
        )

    # 5. Check language codes
    valid_languages = set(schema["valid_languages"])

    invalid_languages = (
        set(df["language"].dropna().unique())
        - valid_languages
    )

    if invalid_languages:
        errors.append(
            f"Invalid language codes: {invalid_languages}"
        )

    # 6. Check split values, if column exists
    if "split" in df.columns:
        valid_splits = set(schema["valid_splits"])

        invalid_splits = (
            set(df["split"].dropna().unique())
            - valid_splits
        )

        if invalid_splits:
            errors.append(
                f"Invalid split values: {invalid_splits}"
            )

    # 7. Check source URLs
    if "source_url" in df.columns:
        missing_urls = df["source_url"].isna().sum()

        if missing_urls > 0:
            warnings.append(
                f"source_url: {missing_urls} missing values"
            )

    return errors, warnings


def main():
    parser = argparse.ArgumentParser(
        description="Validate a ClaimLens dataset CSV."
    )

    parser.add_argument(
        "file",
        help="Path to the dataset CSV file"
    )

    args = parser.parse_args()
    file_path = Path(args.file)

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return

    schema = load_schema()
    df = pd.read_csv(file_path)

    print("\nCLAIMLENS DATASET VALIDATION")
    print("-" * 35)
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    errors, warnings = validate_dataset(df, schema)

    print("\nERRORS:")
    if errors:
        for error in errors:
            print("-", error)
    else:
        print("No errors found.")

    print("\nWARNINGS:")
    if warnings:
        for warning in warnings:
            print("-", warning)
    else:
        print("No warnings.")

    if not errors:
        print("\nValidation passed!")
    else:
        print("\nValidation failed. Review the errors.")


if __name__ == "__main__":
    main()
