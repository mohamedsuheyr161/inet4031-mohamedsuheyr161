# Harborlight Staffing Recommendation

## Executive Summary

This project analyzed 10,000 synthetic support incidents
over 90 days to determine whether Harborlight's current
team of six support agents is sufficient.

Based on the analysis, I recommend retaining six agents
rather than immediately increasing or reducing staffing.

## Key Findings

- Average daily incident volume: 111.11 incidents.
- Business-hour incidents: 6,689.
- Average business-hour arrival rate: 7.43 incidents per hour.
- Busiest average hour: 4 PM to 5 PM.
- Peak average arrival rate: 7.83 incidents per hour.
- Login issues were the most frequent category, with
  3,030 incidents, representing 30.3% of all tickets.
- Hardware issues had the longest median resolution time
  of 20.33 hours and a 90th percentile of 56.70 hours.

Weekly incident volume increased from 527 incidents in
Week 1 to 979 incidents in Week 12.

## Statistical Analysis

Linear regression produced the following results:

- Slope: 39.31 additional incidents per week.
- P-value: 4.17438e-08.
- R-squared: 0.9559.

The results show a statistically significant increasing
trend within the synthetic dataset. The final partial
week was excluded from the statistical test.

## Staffing Calculation

The staffing model uses the following assumptions:

- Active handling time: 15 minutes per incident.
- Agent utilization: 80%.
- Business hours: 8 AM to 6 PM daily.
- Future incident growth scenario: 20%.

Formula:

Required agents = Hourly arrivals x Handling time / Utilization

Average business-hour demand:

7.43 x 0.25 / 0.80 = 2.32 (rounded up to 3 agents)

Busiest average hour:

7.83 x 0.25 / 0.80 = 2.45 (rounded up to 3 agents)

With 20% growth:

7.83 x 1.20 x 0.25 / 0.80 = 2.94
(rounded up to 3 agents)

Resolution time is not the same as active handling time.
The 15-minute handling time is an assumption rather
than a measured value.

## Recommendation

Harborlight should retain its current team of six agents
and aim to schedule at least three agents concurrently
during business hours under the modeled demand.

The remaining staffing capacity can support shift
rotation, breaks, after-hours coverage, complex incidents,
and unexpected increases in ticket volume.

The organization should also consider automating common
login issues and improving hardware troubleshooting
procedures.

## Limitations

The dataset is synthetic and contains intentionally
generated patterns. The staffing calculation does not
account for actual employee schedules, service-level
targets, or measured handling times.

The busiest average hour does not represent the maximum
observed hourly demand. Actual staffing requirements
should be validated using real operational data.

## Conclusion

The analysis supports retaining six agents as a
provisional staffing recommendation. Harborlight should
monitor incident volume, active handling time, backlog,
and agent utilization before making permanent staffing
changes.
