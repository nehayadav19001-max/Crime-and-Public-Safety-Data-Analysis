import pandas as pd

def clean_data(df):
    """Clean and preprocess the crime dataset."""

    cleaned_df = df.copy()

    # Remove records without incident ID
    cleaned_df = cleaned_df.dropna(subset=["incident_id"])

    # Convert incident IDs into text
    cleaned_df["incident_id"] = (
        cleaned_df["incident_id"].astype(str)
    )

    # Convert dates into proper date format
    cleaned_df["date"] = pd.to_datetime(
        cleaned_df["date"], errors="coerce"
    )

    # Remove records with invalid dates
    cleaned_df = cleaned_df.dropna(subset=["date"])

    # Remove duplicate incident IDs
    cleaned_df = cleaned_df.drop_duplicates(
        subset=["incident_id"], keep="first"
    )

    # Fill missing categorical values
    categorical_columns = [
        "time", "crime_type", "location",
        "district", "severity", "status"
    ]

    for column in categorical_columns:
        cleaned_df[column] = (
            cleaned_df[column].fillna("Unknown").astype(str).str.strip()
        )

    # Standardise text formatting
    for column in categorical_columns:
        cleaned_df[column] = (
            cleaned_df[column].str.title()
        )

    return cleaned_df
