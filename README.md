CPI-C Retail Inflation Analysis (India)
## Project Overview

This project analyzes year-wise retail inflation in India based on the
Consumer Price Index – Combined (CPI-C) for the period 2017–18 to 2022–23.

The analysis is performed using a modular Python data pipeline that:

Fetches official data from the Data.gov.in API

Cleans and processes the dataset

Computes descriptive statistics and year-on-year changes

Generates visualizations for reporting

The entire workflow is executed using a single entry point (main.py).

## Data Source

Provider: Government of India – Data.gov.in

Dataset: Year-wise Retail Inflation Rate based on CPI-Combined

Period: FY 2017–18 to FY 2022–23

Access Method: REST API (JSON)

## Project Structure
cpi_c_inflation_analysis/
│
├── data/
│   ├── raw/            # Raw API data (CSV)
│   └── processed/      # Cleaned and processed data
│
├── report/
│   └── figures/
│       ├── inflation_trend.png
│       └── yoy_change.png       # Generated plots (PNG)
│
├── src/
│   ├── __init__.py
│   ├── config.py       # Configuration & safe paths
│   ├── fetch_data.py   # API data extraction
│   ├── clean_data.py   # Data cleaning & preprocessing
│   ├── analysis.py     # Statistical analysis
│   ├── visualize.py    # Plot generation
│   └── main.py         # Pipeline entry point
│
├── .env
├── requirements.txt
└── README.md

# Virtual Environment Setup (Recommended)

Using a virtual environment ensures dependency isolation and reproducibility.

Create a virtual environment
python -m venv venv

Activate the virtual environment

Windows (CMD / PowerShell):

venv\Scripts\activate


Linux / macOS:

source venv/bin/activate


Once activated, (venv) will appear in the terminal.
## Requirements

Python 3.8 or higher

Python Dependencies

Install using:

pip install -r requirements.txt


requirements.txt:

pandas>=1.5
requests>=2.28
matplotlib>=3.6
numpy>=1.23
python-dotenv>=1.0

## API Key Setup (Required)

This project uses a .env file to securely store the API key.

Step 1: Create .env in project root
.env

Step 2: Add API key
DATA_GOV_API_KEY=your_api_key_here


✔ No quotes
✔ No spaces
✔ File must be in project root

Step 3: Security

Add .env to .gitignore:

.env

# How to Run the Project
Step 1: Navigate to project root
cd cpi_c_inflation_analysis

Step 2: (Optional) Activate virtual environment
venv\Scripts\activate   # Windows

Step 3: Run the pipeline
python -m src.main

# Execution Flow

Running the project performs the following steps automatically:

Fetch Data

Retrieves CPI-C inflation data from Data.gov.in API

Saves raw data to:

data/raw/inflation_raw.csv


Clean Data

Renames columns

Converts data types

Extracts financial year start

Saves clean data to:

data/processed/inflation_clean.csv


Analyze Data

Computes average, minimum, and maximum inflation

Identifies highest and lowest inflation years

Calculates year-on-year change

Visualize Data

Line chart: CPI-C inflation trend

Bar chart: Year-on-year inflation change

Saves figures to:

report/figures/


## Outputs
# Data Files
data/raw/inflation_raw.csv
data/processed/inflation_clean.csv

# Visualizations
report/figures/
├── inflation_trend.png
└── yoy_change.png

## Key Insights Generated

Retail inflation declined slightly in 2018-19

Significant increase observed from 2019-20 to 2020-21

Temporary moderation in 2021-22

Inflation peaked in 2022-23 (April–February)

## Limitations

Small sample size (annual data only)

No monthly or category-wise inflation breakdown

Forecasting not included due to limited observations

2022-23 data is provisional (April–February)

# Academic Relevance

This project demonstrates:

API-based data collection

Data cleaning and preprocessing

Statistical analysis using Python

Visualization for economic interpretation

Modular, reproducible code structure



## References

Government of India – Data.gov.in
Year-wise Retail Inflation Rate based on CPI-Combined