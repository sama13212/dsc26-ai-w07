# Drift Analysis – Nour Pharmacy

## Dataset

- Reference: 3,000 records (before supply shock).
- Current: 3,000 records (after supply shock).
- PSI threshold: 0.2.
- Numeric columns: weeks_of_cover, supplier_lead_time_days, orders_last_4w, supplier_fill_rate.
- Categorical column: therapeutic_class.

## Drift Results

| Column | PSI | Missing Rate (Reference) | Missing Rate (Current) | Drifted |
|---|---:|---:|---:|---|
| weeks_of_cover | 1.2173 | 0.00% | 0.00% | Yes |
| supplier_lead_time_days | 3.3172 | 0.00% | 0.00% | Yes |
| orders_last_4w | 0.0037 | 0.00% | 0.00% | No |
| supplier_fill_rate | 3.7145 | 3.10% | 15.67% | Yes |
| therapeutic_class | 0.0023 | 0.00% | 0.00% | No |

## Notes for Dr. Mona

1. Weeks of cover decreased significantly after the supply shock, indicating that pharmacy inventory is becoming less sufficient.
2. Supplier lead times increased considerably, suggesting delays in receiving medicines from suppliers.
3. Supplier fill rate dropped and its missing rate increased from 3.10% to 15.67%, indicating potential supplier reliability and data quality issues.
4. Orders over the last four weeks and therapeutic class distributions remained relatively stable, suggesting that the main changes are related to supply rather than demand or product mix.
5. The service should monitor these drifting features, alert pharmacists, prioritize stock replenishment for high-risk medicines, and use the fallback mechanism whenever predictions are unsafe.
