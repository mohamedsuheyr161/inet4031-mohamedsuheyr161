# QA Report - Applied Data Science Capstone

## Test Information

Environment: Local Ubuntu VM
Track: Applied Data Science
Tester: Mohamed Osman
Status: Test cases drafted before implementation

## Test Case 1: Dataset Size and Date Range

Criterion: Dataset contains 10,000+ incidents over 90+ days.
Type: Positive

Preconditions: Dataset generator has been implemented.
Steps:
1. Run the Python dataset generator.
2. Open data/incidents.csv.
3. Count the records and check the earliest and latest dates.

Expected Result:
At least 10,000 records covering at least 90 days.

Actual Result: Generated 10,000 incidents covering 90 days.
Status: PASS

## Test Case 2: Required Data Fields

Criterion: Every incident has a category, and every closed incident
has a resolution time.
Type: Positive

Preconditions: Dataset exists.
Steps:
1. Load incidents.csv.
2. Check for missing categories.
3. Check closed tickets for missing resolution times.
4. Check for duplicate ticket IDs.

Expected Result:
Zero missing categories, zero closed tickets missing resolution
times, and zero duplicate ticket IDs.

Actual Result: Zero missing categories, zero closed tickets missing resolution times, and zero duplicate IDs.
Status: PASS

## Test Case 3: Analysis Outputs

Criterion: Three analysis CSV files.
Type: Positive

Preconditions: Analysis pipeline has been implemented.
Steps:
1. Run the analysis command.
2. Check the output folder.

Expected Result:
Three CSV files showing weekly incident volume, resolution
times by category, and category rankings.

Actual Result: Generated weekly_volume.csv, resolution_by_category.csv, and category_counts.csv. Verified their contents.
Status: PASS

## Test Case 4: Charts

Criterion: Three labeled PNG charts.
Type: Positive

Preconditions: Analysis pipeline has been implemented.
Steps:
1. Run the analysis command.
2. Check the output folder.

Expected Result:
Three PNG charts with titles and labeled axes.

Actual Result: Generated and visually inspected all three PNG charts. Each contains a title, labeled axes, and appropriate units.
Status: PASS

## Test Case 5: Statistical Check and Staffing Report

Criterion: Statistical evidence and staffing recommendation.
Type: Positive

Preconditions: Analysis has been completed.
Steps:
1. Review the statistical results.
2. Review report.md.

Expected Result:
At least one numerical statistical check with a plain-English
interpretation and a report recommending a specific number of agents.

Actual Result: Statistical check completed. Slope: 39.31 incidents per week. P-value: 4.17438e-08. R-squared: 0.9559. Staffing report completed in capstone/data-science/report.md. Recommendation: retain six agents, with at least three agents working concurrently during business hours.
Status: PASS

## Test Case 6: Invalid Data

Criterion: Data validation.
Type: Negative

Preconditions: Data validation has been implemented.
Steps:
1. Provide a dataset with a missing category.
2. Run the validation process.

Expected Result:
The validation detects the missing category and reports a failure.

Actual Result: Invalid dataset with one missing category was rejected. Validation reported FAIL and returned exit code 1.
Status: PASS

## Rebuild Verification - Week 13

Run the pipeline on a rebuilt VM and confirm that the dataset,
analysis CSVs, charts, and statistical results can be regenerated.

Expected Result:
The rebuilt VM produces the required outputs successfully.

Actual Result: Successfully regenerated the dataset, three analysis CSV files, three PNG charts, and statistical results using a fresh Python virtual environment. All five data quality checks passed. Evidence saved in capstone/data-science/rebuild-verification.txt. Full clean VM rebuild was not performed.
Status: PARTIAL

## Final Sign-Off

Overall Status: Six test cases PASS. Fresh Python environment verification PASS. Full VM rebuild skipped.
Date: 2026-12-09
