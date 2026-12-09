
# Crime and Public Safety Data Analysis

## Project Overview
This project analyses crime and public safety data using Python. It processes crime records, calculates summary statistics and generates visualisations.

The dataset is synthetic and created for educational purposes.

## Objectives
- Analyse different types of crimes.
- Examine district-wise crime distribution.
- Study crime severity.
- Identify monthly crime trends.
- Generate charts and summary reports.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Pytest

## Project Structure
- data/: Original dataset.
- src/: Python modules.
- output/: Cleaned dataset, charts and summary report.
- tests/: Automated test cases.
- main.py: Main application.
- Crime_Data_Analysis.ipynb: Jupyter Notebook.

## Installation
Install the required libraries:

pip install -r requirements.txt

## Execution
Run the application:

python main.py

## Testing
Run automated tests:

pytest -v

Four test cases were successfully passed:
1. Valid CSV input.
2. Missing file.
3. Unsupported file format.
4. Missing required columns.

## Data Ethics and Limitations
This project uses synthetic data, not actual police records. Real crime datasets should be anonymised and handled responsibly. The results should not be used to label individuals or communities.

## Future Improvements
- Use verified and anonymised real-world datasets.
- Introduce interactive dashboards.
- Add geographical crime mapping.
- Apply machine learning for trend analysis.

## Virtual Environment Setup

Create a virtual environment:

python -m venv venv

Activate it:

Windows:
venv\Scripts\activate

macOS/Linux:
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt
