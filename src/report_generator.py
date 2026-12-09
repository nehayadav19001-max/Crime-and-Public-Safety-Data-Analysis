def generate_report(analysis):
    """Save the statistical analysis as a text report."""

    report = f"""
CRIME AND PUBLIC SAFETY DATA ANALYSIS REPORT

Total cleaned records: {analysis['total_records']}

Date range:
From {analysis['start_date']} to {analysis['end_date']}

Mean daily incidents: {analysis['mean_daily_incidents']:.2f}
Median daily incidents: {analysis['median_daily_incidents']:.2f}
Standard deviation: {analysis['standard_deviation']:.2f}
Minimum daily incidents: {analysis['minimum_daily_incidents']}
Maximum daily incidents: {analysis['maximum_daily_incidents']}

Most common crime type:
{analysis['most_common_crime']}

Crime distribution:
{analysis['crime_distribution']}

District distribution:
{analysis['district_distribution']}

Severity distribution:
{analysis['severity_distribution']}

Status distribution:
{analysis['status_distribution']}

Monthly distribution:
{analysis['monthly_distribution']}
"""

    with open("output/summary_report.txt", "w") as file:
        file.write(report)

    print("Summary report saved successfully!")
