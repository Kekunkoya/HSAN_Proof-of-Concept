# HSAN Proof of Concept v6

Static, client-side research prototype for the Housing Stability AI Navigator (Ekunkoya, Harrisburg University). Nothing entered is stored or sent.

## Run locally
`npx serve .` or open `index.html`. No build step, no server, no API keys. All logic runs in the browser.

## Host as a free demo on GitHub Pages
1. Create a new GitHub repository and upload every file in this folder (including `.github/` and `.nojekyll`).
2. Repository Settings > Pages > Build and deployment > Source: **GitHub Actions**.
3. Push to `main`. The workflow `.github/workflows/pages.yml` publishes the site at `https://<user>.github.io/<repo>/`.
All paths are relative, so it works under a repository sub-path. Alternative: Settings > Pages > Deploy from branch `main`, folder `/ (root)`.


## Tabs
1. Individual - county risk, five domains, tipping points, routes (public county data).
2. Agency - ranked counties/boroughs and allocation-priority layer.
3. Developer - data, model results, limitations.
4. Household (public survey) - NEW in v6.

## HSAN score
The HSAN score is the STGNN + opinion-dynamics (OD) model on the 70-unit county panel (65 PA counties + 5 NYC boroughs). Persistence, rule, LR, GB, RF, LR+OD and STGNN-only are foundational baselines.

## Household tab (v6)
- Purpose: lookalike screen. Renters already behind on rent show a pattern; the model checks how closely a household's answers resemble it.
- Data: U.S. Census Bureau Household Pulse Survey public use files, 9 waves (Week 52 through Phase 4 Cycle 09; 2022-2024), 126,429 renter households, 12,048 behind on rent. https://www.census.gov/programs-surveys/household-pulse-survey/data.html
- Outcome: renter not caught up on rent (RENTCUR = 2). Eviction-threat and months-behind items are excluded as outcome-adjacent.
- Model: logistic regression on 11 non-demographic items (income, expense difficulty, food sufficiency, paid work, lost income, energy cutbacks, unsafe temperature, distress, household size, children, education). Weighted by the survey household weight.
- Held-out weighted AUC, PA+NY 2024 (train outside PA/NY): LR 0.730, RF 0.735, GB 0.752, single-item rule 0.690.
- Shown to the user: percentile among PA+NY renters and observed band rates. Raw probabilities are not shown because the model is under-calibrated in PA/NY.
- Race, ethnicity, gender, age, veteran status and language are not inputs; they are used only in the subgroup audit.
- Not 211 data. PA 211 was dropped. The county HSAN score is unchanged and is not combined with this tab.
- Files: `hhdata.js` (model coefficients, percentile grid, band rates, validation, audit), `hh.js` (tab UI).

## Not implemented
Community Sentiment Index (NLP), bifurcation terms (no unemployment/wage data), national pre-training, hypergraph self-supervised learning, tract/NTA graph, linkage of household answers to county HSAN (the survey has no county identifier), calibrated probabilities.

## Reactivity (v5.1, unchanged)
Individual tab recomputes as you type; county share slider; "What moves this score" table.

## Analysis code
`analysis/` holds the scripts that built the household model (`step1` to `step4`), the methods note and the validation figure. The raw Census files are not included; download them from the Census Bureau Household Pulse Survey page and adjust paths.
