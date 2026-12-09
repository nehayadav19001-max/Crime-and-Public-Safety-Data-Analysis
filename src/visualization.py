import matplotlib.pyplot as plt

def create_charts(df):
    """Generate charts showing crime patterns."""

    # Chart 1: Crime type distribution
    df["crime_type"].value_counts().plot(
        kind="bar", figsize=(9, 5)
    )

    plt.title("Crime Distribution by Type")
    plt.xlabel("Crime Type")
    plt.ylabel("Number of Incidents")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("output/charts/crime_by_type.png")
    plt.show()
    plt.close()

    # Chart 2: District-wise crime distribution
    df["district"].value_counts().plot(
        kind="bar", figsize=(9, 5)
    )

    plt.title("District-wise Crime Distribution")
    plt.xlabel("District")
    plt.ylabel("Number of Incidents")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("output/charts/crime_by_district.png")
    plt.show()
    plt.close()

    # Chart 3: Severity distribution
    df["severity"].value_counts().plot(
        kind="pie", autopct="%1.1f%%", figsize=(7, 7)
    )

    plt.title("Crime Severity Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("output/charts/crime_severity.png")
    plt.show()
    plt.close()

    # Chart 4: Monthly crime trend
    monthly_counts = df.groupby(
        df["date"].dt.to_period("M")
    ).size()

    monthly_counts.index = monthly_counts.index.astype(str)

    monthly_counts.plot(
        kind="line", marker="o", figsize=(10, 5)
    )

    plt.title("Monthly Crime Trend")
    plt.xlabel("Month")
    plt.ylabel("Number of Incidents")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("output/charts/monthly_crime_trend.png")
    plt.show()
    plt.close()

    print("All four charts generated successfully!")
