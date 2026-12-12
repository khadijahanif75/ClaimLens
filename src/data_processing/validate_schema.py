
from pathlib import Path
import argparse
import pandas as pd


# Common ClaimLens dataset schema
REQUIRED_COLUMNS = [
    "fact_check_id",
    "claim_text",
    "language"
]

OPTIONAL_COLUMNS = [
    "title",
    "article_text",
    "verdict",
    "publisher",
    "source_url",
    "published_at",
    "original_id",
    "source_dataset",
    "split"
]

VALID_LANGUAGES = {"eng", "urd", "roman_urdu"}
VALID_SPLITS = {"train", "dev", "test", "unassigned"}


def validate_dataset(df):
    errors = []
    warnings = []

    # 1. Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        errors.append(f"Missing required columns: {missing_columns}")
        return errors, warnings

    # 2. Check missing values
    for col in REQUIRED_COLUMNS:
        missing = df[col].isna().sum()

        if missing > 0:
            errors.append(
                f"{col}: {missing} missing values"
            )

    # 3. Check empty text and IDs
    for col in ["fact_check_id", "claim_text"]:
        empty = (
            df[col].astype("string").str.strip().eq("").sum()
        )

        if empty > 0:
            errors.append(
                f"{col}: {empty} empty values"
            )

    # 4. Check duplicate IDs
    duplicate_ids = df["fact_check_id"].duplicated().sum()

    if duplicate_ids > 0:
        errors.append(
            f"Duplicate fact_check_id values: {duplicate_ids}"
        )

    # 5. Check language codes
    invalid_languages = (
        set(df["language"].dropna().unique())
        - VALID_LANGUAGES
    )

    if invalid_languages:
        errors.append(
            f"Invalid language codes: {invalid_languages}"
        )

    # 6. Check split values, if column exists
    if "split" in df.columns:
        invalid_splits = (
            set(df["split"].dropna().unique())
            - VALID_SPLITS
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

    df = pd.read_csv(file_path)

    print("\nCLAIMLENS DATASET VALIDATION")
    print("-" * 35)
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    errors, warnings = validate_dataset(df)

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
