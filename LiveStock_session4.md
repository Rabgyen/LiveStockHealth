# Livestock Health: What the Data and Session 4 Ask For

Prepared for Rabgyen · 22 December 2026

## Summary

The repository asks for a **descriptive and diagnostic study** of livestock health: what farmers keep, which health problems they report, how they respond and how well they keep records. Session 4 then looks for patterns behind these results on goat farms, using correlation and drill-down.

Herd size does not clearly explain illness, September has the most cases, and delay may be linked to worse outcomes. None of this proves a cause. The farm-level data is synthetic and describes no real farm.

## What is in the two folders

| File | What it records |
|---|---|
| Data/livestock_inventory.csv | Species, numbers, age group and purpose |
| Data/animal_health_observations.csv | Signs seen in goats |
| Data/reported_health_cases.csv | 71 reported cases, dates, category and outcome |
| Data/livestock_production_records.csv | Daily milk from cattle and buffalo |
| Data/veterinary_service_records.csv | Provider and costs |
| Data/treatment_and_medicine_records.csv | Completeness of medicine records |
| Data/preventive_health_practices.csv | Vet access, prevention and records on 80 farms |
| Data/REAL_nsca_2021_22_national_livestock.csv | Real national census counts |
| Session4/livestock_data.csv | One row for each of 58 goat farms |
| Session4/Livestock_Health_Report.pdf | Diagnostic report and student to-do list |

## What the data is meant to answer

| Question | Answer from the practice data |
|---|---|
| What do farmers keep? | Goats 75% of 77 farms, cattle 57%, chickens 49%, buffalo 43% |
| How often is illness reported? | 71 of 336 goats (21.1%) |
| Which signs are most common? | Reduced appetite 8.0%, diarrhoea and coughing 6.3% each |
| How long before seeking advice? | Median 3 days; no advice in 28% of cases |
| How does milk production vary? | Cattle average 6.09 L a day, buffalo 5.08 L |
| How much is spent? | NPR 89,290, of which 53% is medicine |
| Are services and prevention used? | 65% can reach a vet within a day; 44% deworm regularly |
| Are records complete? | 24% keep written illness records; medicine name missing in 67% of entries |

## What Session 4 asks

### Do bigger herds have higher illness rates?

There is not enough evidence that they do (r = −0.20, p = 0.14).

| Goats per farm | Farms | Ill / total goats | Illness rate |
|---|---|---|---|
| 1–4 | 16 | 14 / 50 | 28.0% |
| 5–6 | 20 | 25 / 113 | 22.1% |
| 7–8 | 17 | 17 / 126 | 13.5% |
| 9 or more | 5 | 15 / 47 | 31.9% |

The rate shows no steady pattern. The largest group has only 5 farms.

### When, where and in which age group is illness highest?

In the Session 4 table, September has the most cases (31 of 71). Ward 3 has a higher average farm rate than Ward 2 (26.7% against 14.9%), but the difference could be chance (p = 0.18). No age group clearly stands out.

### Do delayed cases end worse?

Possibly. The groups are small, and how ill the animal was may affect both the delay and the outcome.

| Delay before advice | Cases | Still ill or died |
|---|---|---|
| 0–2 days | 23 | 17.4% |
| 3–5 days | 13 | 7.7% |
| 6 days or more | 15 | 26.7% |
| No advice | 20 | 25.0% |

## What you are asked to hand in

1. **Prepare the data:** check 58 rows, 10 columns and no empty cells, confirm the monthly counts add up, and explain three rows.
2. **Herd size:** make a prediction, calculate illness rates, draw a scatter plot, report r and p, and list other possible factors.
3. **Month, ward and age:** make tables and a month bar chart, compare illness rates, and explain why counts alone do not show risk.
4. **Delay and outcome:** make a table and bar chart, and explain why this does not prove that delay is the cause.
5. **Finish:** interpret each result using “is associated with” rather than “causes”, and note what is missing.

## Problems to resolve before submitting

The Session 4 table matches the Data folder on overall totals (58 goat farms, 336 goats, 71 cases) but **not farm by farm**.

| Item | Data folder | Session 4 table |
|---|---|---|
| Months with cases | August 19, September 31, October 21 | July 17, August 23, September 31 |
| Wards among goat farms | Wards 1 to 4 | Wards 2 and 3 only |

Using the Data folder, Wards 3 and 4 have higher average farm rates (26.4% and 25.8%) than Wards 1 and 2 (17.1% and 16.5%). The herd-size result stays about the same (r = −0.20, p = 0.14), and so do the delay percentages. Ask your instructor which dataset is the official one.

Also, analysis/analyze.py reads from a folder named data, while the repository folder is named Data. This stops the script on case-sensitive systems such as Linux.

## Recommendations

- Encourage farmers to seek advice early and tell them whom to contact.
- Keep dated records of signs, advice, treatment and outcome.
- Report illness rates as well as case counts.
- Check whether the September peak repeats before explaining it.
- Leave diagnosis and treatment decisions to qualified animal-health professionals.
