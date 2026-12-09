import numpy as np
import pandas as pd

def analyse_data(df):
    """Calculate descriptive statistics and crime distributions."""

    analysis = {}

    analysis["total_records"] = len(df)

    analysis["start_date"] = str(df["date"].min().date())
    analysis["end_date"] = str(df["date"].max().date())

    # NumPy statistical calculations
    daily_counts = df.groupby("date").size().to_numpy()

    analysis["mean_daily_incidents"] = np.mean(daily_counts)
    analysis["median_daily_incidents"] = np.median(daily_counts)
    analysis["standard_deviation"] = np.std(daily_counts)
    analysis["minimum_daily_incidents"] = np.min(daily_counts)
    analysis["maximum_daily_incidents"] = np.max(daily_counts)

    # Pandas frequency calculations
    analysis["crime_distribution"] = (
        df["crime_type"].value_counts().to_dict()
    )

    analysis["district_distribution"] = (
        df["district"].value_counts().to_dict()
    )

    analysis["severity_distribution"] = (
        df["severity"].value_counts().to_dict()
    )

    analysis["status_distribution"] = (
        df["status"].value_counts().to_dict()
    )

    # Identify most frequent crime type
    analysis["most_common_crime"] = (
        df["crime_type"].value_counts().idxmax()
    )

    # Monthly crime distribution
    monthly_data = (
        df.groupby(df["date"].dt.to_period("M"))
        .size()
    )

    analysis["monthly_distribution"] = {
        str(month): int(count)
        for month, count in monthly_data.items()
    }

    return analysis
