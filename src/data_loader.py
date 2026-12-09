
import os
import pandas as pd


def load_data(file_path):
    """Load crime data from CSV or JSON files."""

    try:
        # First check the file format
        if not file_path.endswith((".csv", ".json")):
            raise ValueError(
                "Only CSV and JSON files are supported."
            )

        # Then check whether the file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError("Input file not found.")

        # Read the file
        if file_path.endswith(".csv"):
            df = pd.read_csv(file_path)
        else:
            df = pd.read_json(file_path)

        # Check required columns
        required_columns = [
            "incident_id", "date", "time", "crime_type",
            "location", "district", "severity", "status"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        print("Data loaded successfully!")
        return df

    except (FileNotFoundError, ValueError,
            pd.errors.ParserError) as error:
        print("Error:", error)
        raise
