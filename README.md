# Customer Churn Analysis

**Tools:** Python (pandas, matplotlib, numpy)  
**Author:** Ammar Yasser Ahmed  
**Type:** Exploratory Data Analysis · Business Insights

---

## Project Overview

Analyzes telecom customer data to identify the key drivers of churn — why customers leave and which segments are most at risk. Produces visualizations and a summary report with actionable business recommendations.

---

## Business Questions Answered

- What is the overall churn rate?
- Which contract types have the highest churn?
- Do higher monthly charges correlate with churn?
- Which customer tenure group is most at risk?
- Does internet service type affect churn likelihood?

---

## Key Findings

| Metric | Value |
|---|---|
| Overall Churn Rate | 20.4% |
| Month-to-month churn rate | 32.0% |
| Annual contract churn rate | 6.2% |
| Avg monthly charge (churned) | $72.96 |
| Avg monthly charge (retained) | $62.07 |
| Highest risk tenure group | 0–12 months (33.3%) |

---

## Business Insights

1. **Contract type is the strongest churn predictor** — month-to-month customers churn at 3–4x the rate of annual contract holders.
2. **New customers are the highest risk** — 1 in 3 customers in their first year churns.
3. **Churned customers pay more** — ~$11/month higher on average, suggesting price sensitivity is a driver.
4. **Fiber optic users churn at nearly double the DSL rate** — likely due to higher pricing.
5. **Online security reduces churn** — customers with security add-ons show significantly lower churn rates.

---

## Files

| File | Description |
|---|---|
| `generate_data.py` | Generates a realistic 1,000-customer telecom dataset |
| `churn_analysis.py` | Full EDA script with metrics, charts, and insights |
| `telco_churn.csv` | Raw customer dataset |
| `churn_summary.csv` | Churn rates and averages grouped by contract type |
| `churn_analysis.png` | 4-panel visualization of key churn drivers |

---

## How to Run

**Requirements:** Python 3.x, pandas, matplotlib, numpy

```bash
pip install pandas matplotlib numpy
python generate_data.py
python churn_analysis.py
```

---

## Visualizations

The script generates a 4-panel chart covering:
- Overall churn distribution (pie chart)
- Churn rate by contract type (bar chart)
- Monthly charges distribution: churned vs retained (histogram)
- Churn rate by customer tenure group (bar chart)

---

## Skills Demonstrated

- Exploratory data analysis (EDA) with pandas
- Data segmentation and group aggregation
- Business insight generation from raw data
- Data visualization with matplotlib
- Translating analysis into actionable recommendations
