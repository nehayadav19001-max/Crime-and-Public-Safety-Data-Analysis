
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from data_loader import load_data
from preprocessing import clean_data
from analysis import analyse_data
from visualization import create_charts
from report_generator import generate_report


def main():
    """Execute the complete crime data analysis application."""

    Path("output/charts").mkdir(parents=True, exist_ok=True)

    try:
        original_data = load_data("data/crime_data.csv")
        cleaned_data = clean_data(original_data)

        cleaned_data.to_csv(
            "output/cleaned_crime_data.csv", index=False
        )

        analysis = analyse_data(cleaned_data)

        print("Total cleaned records:", analysis["total_records"])
        print("Most common crime:", analysis["most_common_crime"])

        create_charts(cleaned_data)
        generate_report(analysis)

        print("Application executed successfully!")

    except Exception as error:
        print("Application error:", error)


if __name__ == "__main__":
    main()
