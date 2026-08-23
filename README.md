# Employee Attrition Prediction

> **Portfolio project — synthetic data.** Employee records are generated
> (see `src/01_generate_data.py`) with correlations hand-tuned to mirror
> well-documented real attrition drivers (low satisfaction, overtime,
> stalled promotions). No real employee data is used.

Analysis of **10,000 employees** to answer the question every HR team
actually has: *who is at risk of leaving, and which lever should we pull
first?*

**Stack:** SQL (SQLite) · Python · pandas · scikit-learn (Logistic
Regression) · matplotlib

---

## Headline

| Metric | Value |
|---|---|
| Employees | 10,000 |
| Attrited | 2,526 (**25.3%**) |
| Avg. tenure | 3.2 years |

---

## Findings

### 1. Stalled promotions are the sharpest single trigger

![stalled promotion](outputs/figures/02_stalled_promotion.png)

Employees with **3+ years of tenure and zero promotions** attrite at
**42.3%**, more than double the **20.1%** rate for everyone else. This is
confirmed by the model: `num_promotions_5y` is a top-5 driver even after
controlling for department and overtime.

### 2. Overtime roughly doubles attrition risk

Employees flagged for overtime attrite at **39.0%** versus **18.4%** for
those who aren't — a >2x gap, and `overtime_flag` is the second-strongest
standardized coefficient in the logistic regression (+0.52).

### 3. Low satisfaction is the single strongest predictor

Employees scoring 1-2 on satisfaction (out of 5) attrite at **37.9%**,
versus **15.5-16.7%** for medium/high scorers. `satisfaction_score` has
the largest coefficient magnitude in the model (−0.54).

### 4. Customer Support is the highest-risk department

![department](outputs/figures/01_attrition_by_department.png)

Customer Support attrites at **28.5%**, the highest of the six
departments, consistent with it also carrying the highest overtime
incidence in this dataset. The department spread (23.2%–28.5%) is real
but secondary to the three drivers above.

---

## Model: what actually predicts attrition?

Logistic regression on department, tenure, salary, satisfaction,
promotions, overtime, and commute distance, scored on a held-out 25% test
set.

| Metric | Value |
|---|---|
| Accuracy | 76.7% |
| F1-score | 0.290 |
| ROC-AUC | 0.714 |
| Baseline attrition rate | 25.3% |

Top drivers by standardized coefficient: `satisfaction_score` (−0.54),
`overtime_flag` (+0.52), `department_Customer Support` (−0.31, i.e. being
in that department shifts risk independent of its overtime load),
`num_promotions_5y` (−0.28). The low F1 relative to accuracy is expected
for an imbalanced target (25% positive class) and is reported honestly
rather than hidden — this model is a **driver-ranking tool**, not a
production early-warning system.

---

## Business recommendation

1. **Trigger a promotion/career-conversation review at the 3-year mark**
   for anyone with zero promotions — this single segment attrites at
   nearly double the company rate and is the most actionable finding here
   because it is fully within managers' control.
2. **Cap or rotate overtime in Customer Support specifically** — it is
   both the highest-overtime and highest-attrition department, and the
   two effects compound in the model rather than being independent
   coincidences.
3. **Treat the annual satisfaction survey as a leading indicator, not a
   lagging one** — a satisfaction score of 1-2 predicts attrition better
   than any other single field in this dataset; routing low scorers to a
   retention conversation before their review cycle would catch risk
   earlier than tenure-based checks alone.

---

## Repository

```
hr-employee-attrition-prediction/
├── src/
│   ├── 01_generate_data.py   # synthetic employee dataset
│   ├── 02_sql_analysis.py    # loads to SQLite, runs sql/analysis.sql
│   ├── 03_model.py           # logistic regression driver analysis
│   └── 04_charts.py          # figures
├── sql/analysis.sql          # 5 queries - CTEs, window functions (RANK)
├── outputs/{tables,figures}/
└── data/{raw,processed}/
```

### Reproduce

```bash
pip install -r requirements.txt
python src/01_generate_data.py
python src/02_sql_analysis.py
python src/03_model.py
python src/04_charts.py
```

## Limitations

Synthetic data: the *shape* of the effects (promotions, overtime,
satisfaction dominate) is modeled on documented HR-analytics patterns, but
the exact percentages are not from a live workforce.
