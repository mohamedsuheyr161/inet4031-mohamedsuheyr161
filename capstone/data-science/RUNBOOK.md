# Applied Data Science - Runbook

## Project Overview

This project uses synthetic incident data to analyze support
ticket volume, incident categories, and resolution times.

The goal is to recommend staffing levels for a support team
that currently has 6 agents.

## Environment

- Ubuntu VM
- Python 3.14.4
- Python virtual environment
- pandas, matplotlib, scipy, csvkit
- GitHub repository: inet4031-mohamedsuheyr161
- Branch: capstone-data-science

## Environment Checkpoint

The Week 11 checkpoint verified:
- Kubernetes node was Ready
- Application and database pods were Running
- Flask health endpoint returned OK
- Prometheus targets were healthy

Evidence:
environment-checkpoint.txt

## Python Setup

Install the virtual environment package:

sudo apt update
sudo apt install -y python3.14-venv

Create the virtual environment:

python3 -m venv ~/data-science-venv

Install the required Python packages:

~/data-science-venv/bin/pip install -r capstone/data-science/requirements.txt

## Generate the Dataset

From the repository root, run:

~/data-science-venv/bin/python capstone/data-science/generate_data.py

This creates:
- data/incidents.csv
- output/data_quality.csv

## Verify the Dataset

Run:

cat capstone/data-science/output/data_quality.csv

wc -l capstone/data-science/data/incidents.csv

Expected results:
- 10,000 incidents
- 90 days covered
- 0 missing categories
- 0 closed tickets missing resolution times
- 0 duplicate ticket IDs
- All quality checks PASS

## Week 11 Baseline

The existing PostgreSQL database contained 4 tickets.

The synthetic dataset contains 10,000 tickets across 90 days.

The synthetic dataset is stored separately and does not
modify the existing PostgreSQL database.

## Future Work

Week 12:
- Generate three analysis CSV files
- Generate three PNG charts
- Perform one statistical check
- Create one command to regenerate the analysis

Week 13:
- Write the staffing recommendation report
- Complete the documentation
- Rebuild and verify the project on a clean VM

## Week 12 - Analysis Pipeline

The updated synthetic dataset includes increasing incident
volume, weekday patterns, business-hour activity, and
different resolution times by category.

### Regenerate All Outputs

From the repository root, run:

~/data-science-venv/bin/python capstone/data-science/generate_data.py && ~/data-science-venv/bin/python capstone/data-science/analyze_data.py

### Generated Outputs

- output/data_quality.csv
- output/weekly_volume.csv
- output/resolution_by_category.csv
- output/category_counts.csv
- output/volume_trend.png
- output/resolution_distribution.png
- output/busiest_categories.png
- output/stats.txt

### Analysis Results

- Total incidents: 10,000
- Days covered: 90
- Most frequent category: Login Issues (3,030 incidents)
- Longest median resolution: Hardware Issues (20.33 hours)
- Weekly volume slope: 39.31 incidents per week
- P-value: 4.17438e-08
- R-squared: 0.9559

The statistical analysis excludes the final partial week.
The results reflect intentionally generated synthetic
patterns, not actual business activity.

### QA Verification

All five data quality checks passed.
All three analysis CSVs were verified.
All three PNG charts were visually inspected.

The negative test detected one missing category,
rejected the invalid dataset, and returned exit code 1.

The staffing recommendation is complete. Full VM rebuild was skipped.

## Week 13 - Final Staffing Recommendation

The final staffing recommendation is documented in report.md.

Key findings:
- Total incidents: 10,000
- Business-hour incidents: 6,689
- Average daily incidents: 111.11
- Busiest hour: 4 PM
- Peak average hourly arrivals: 7.83
- Estimated concurrent agents needed: 3
- Recommended total staffing: 6 agents

The staffing calculation assumes 15 minutes of active
handling time per incident and 80% agent utilization.

## Final QA Testing

The QA report is located at docs/qa-report-final.md
relative to the repository root.

All six test cases passed, including the negative
test involving a missing incident category.

Fresh Python environment verification passed. Full VM rebuild was skipped.

## Regenerate All Analysis Outputs

From the repository root, run:

~/data-science-venv/bin/python capstone/data-science/generate_data.py && ~/data-science-venv/bin/python capstone/data-science/analyze_data.py

The pipeline regenerates the dataset, quality report,
three analysis CSV files, three PNG charts, and
statistical results.
