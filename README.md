# INET 4031 - Applied Data Science Capstone

## Project Overview

This project analyzes 10,000 synthetic IT incidents
over 90 days to determine staffing recommendations
for Harborlight's support team.

## How to run this

### 1. Clone the repository

git clone https://github.com/mohamedsuheyr161/inet4031-mohamedsuheyr161.git
cd inet4031-mohamedsuheyr161

### 2. Install prerequisites

Use Ubuntu with Python 3.14.

sudo apt update
sudo apt install -y python3.14-venv

### 3. Create a Python virtual environment

python3 -m venv ~/data-science-venv

### 4. Install dependencies

~/data-science-venv/bin/pip install -r capstone/data-science/requirements.txt

### 5. Run the complete data science pipeline

~/data-science-venv/bin/python capstone/data-science/generate_data.py && ~/data-science-venv/bin/python capstone/data-science/analyze_data.py

### 6. Verify the results

cat capstone/data-science/output/data_quality.csv
cat capstone/data-science/output/stats.txt
ls -lh capstone/data-science/output/

All five data quality checks should report PASS.

## Generated Outputs

- incidents.csv
- data_quality.csv
- weekly_volume.csv
- resolution_by_category.csv
- category_counts.csv
- volume_trend.png
- resolution_distribution.png
- busiest_categories.png
- stats.txt

## Project Documentation

- [Data Decision](capstone/data-science/DATA.md)
- [Architecture](capstone/data-science/ARCHITECTURE.md)
- [Runbook](capstone/data-science/RUNBOOK.md)
- [Staffing Recommendation](capstone/data-science/report.md)
- [Final QA Report](docs/qa-report-final.md)

## Reproducibility

The pipeline was successfully regenerated using a fresh
Python virtual environment on the existing Ubuntu VM.
A full clean VM rebuild was not performed.

## Application Changes

This track uses synthetic CSV data and does not require
changes to the existing Flask, PostgreSQL, or Kubernetes
environment.
