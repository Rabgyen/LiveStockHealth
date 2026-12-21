# Early Identification of Livestock Health Problems: Practice Analysis

**All farm-level data here is SYNTHETIC (simulated). These results describe no real farm and must not be presented as field findings.**

## Question and data
What livestock do farmers keep, which health problems occur, how do farmers respond, and how complete are records? Data: the repository CSV files. Health cases run 1 Aug to 27 Oct 2026; signs were checked on 5 Nov 2026 (goats only).

## Findings
1. **Holdings (77 farms):** goats are kept by 75% of farms (336 animals, mean 5.8), cattle by 57% (128, mean 2.9), chickens by 49% (961, mean 25.3), buffalo by 43% (76, mean 2.3).
2. **Reported illness:** 71 of 336 goats (21.1%). Respiratory 25%, digestive 21%, parasitic 21%, other 20%, hoof 13%. 80% recovered, 15% still ill, 4% died. Only 20% were vet-confirmed.
3. **Signs (336 goats, 71 with a sign):** reduced appetite 8.0%, diarrhoea 6.3%, coughing 6.3%, lameness 5.1%, inactivity 4.8%, nasal discharge 3.3%.
4. **Delay (51 cases with advice):** mean 4.2 days, median 3, range 0 to 16. In 20 cases (28%) no advice was sought.
5. **Milk per animal (average L/day):** cattle (106) mean 6.09, median 6.12, SD 1.53; buffalo (66) mean 5.08, median 5.16, SD 1.61.
6. **Costs:** NPR 89,290 in total (1 Aug to 12 Nov 2026). Medicine 53%, visits 29%, transport 18%. Per farm with spending (40): mean 2,232, median 1,800. Per treated animal (51): mean 1,751, median 1,640.
7. **Services and prevention (80 farms):** 65% can reach a vet within a day, 38% always vaccinate and 26% sometimes, 44% deworm regularly.
8. **Records:** written illness records 24%, vaccination records 30%, vet visit records 30%, milk or egg records 43%. Medicine name missing in 67% of treatment entries and withdrawal information in 80%.

## Interpretation
In this simulated sample, delayed or no advice and weak record-keeping are the main gaps. Better written records and earlier contact with a vet or technician are sensible areas to study further.

## Limitations
- Simulated data; nothing generalises to Nepal or any community.
- Health cases exist only for goats. Zero cases in other species means no data, not healthy animals.
- Farmer reports are not diagnoses, and dates from memory are estimates.
- No before-and-after production comparison: the reported cases are goats and the milk data is cattle and buffalo. There is no egg or weight data.
- The practice survey covers 80 farms but the inventory has 77.
- Descriptive patterns do not show cause.

## For veterinary follow-up
Which goat cases need examination or lab testing? Are the 3 deaths linked? What withdrawal advice do farmers receive?

Tables are in `outputs/tables/`, charts in `outputs/figures/`, code in `analysis/analyze.py`.
