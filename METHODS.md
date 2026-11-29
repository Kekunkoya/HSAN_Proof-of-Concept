# HSAN household lookalike screen: methods and results (public survey data)

**Purpose.** Test whether renters already behind on rent show a pattern that identifies similar households. Not PA 211 data. Separate from the county HSAN score (STGNN + opinion dynamics).

**Data.** U.S. Census Bureau. (2024). *Household Pulse Survey public use files* [Data set]. https://www.census.gov/programs-surveys/household-pulse-survey/data.html. Nine waves (Week 52, 56, 60, 63; Phase 4 Cycles 01, 03, 05, 07, 09; 2022-2024). 126,429 renter households; 12,048 (9.5% unweighted; 11.8% weighted) not caught up on rent. PA: 3,192 renters; NY: 3,855.

**Outcome.** RENTCUR = 2 (not caught up on rent). EVICT, TMNTHSBHND and RENTCHNG excluded as outcome-adjacent.

**Features (11, non-demographic).** Income band, expense difficulty, food sufficiency, any paid work, lost employment income, energy cutbacks, unsafe temperature, distress (mean of anxiety and depressed-mood items), household size, children, education. Race, ethnicity, sex, age: audit only.

**Models.** Logistic regression (deployed), random forest (300 trees), histogram gradient boosting (scikit-learn 1.5.2), single-item rule baselines. Survey weights (normalized within wave). 300-rep bootstrap 95% CIs.

**Held-out weighted AUC.**

| Split | Test n (behind) | Rule (expense difficulty) | LR | RF | GB |
|---|---|---|---|---|---|
| S1: train outside PA/NY 2022-23, test PA+NY 2024 | 4,019 (415) | 0.690 | 0.730 | 0.735 | 0.752 |
| S2: train outside PA/NY, test PA+NY all waves | 7,047 (771) | 0.713 | 0.761 | 0.769 | 0.781 |
| S3: train 2022-23 all states, test 2024 all states | 70,870 (6,824) | 0.721 | 0.771 | 0.776 | 0.786 |

**Deployed output.** Percentile among PA+NY renters and observed band rates (share behind on rent): 0-50th 4.0%; 50-70th 11.6%; 70-80th 15.9%; 80-90th 23.1%; 90-100th 38.9%. Probabilities are under-calibrated in PA/NY and are not shown.

**Audit (S1, flag = top 20%).** Flag rates and AUC differ by group (e.g., Hispanic flag rate 40.4% vs White 22.1%; AUC 0.666 vs 0.805). Review required before any non-research use.

**Limits.** Self-reported outcome; state-level geography (no county identifier); survey ended September 2024; modest AUC; not for individual decisions.

**Code.** `household_code/step1_build.py` to `step4_deploy.py`. Figure: `hsan_household_public_survey_validation.png`.
