# HSAN Proof of Concept v7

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

## New in v7: individual resilience, history and well-being profile (pilot)
An optional card at the bottom of the Individual tab (`ind-profile.js`). It records housing history (moves, prior notice, eviction, shelter), process familiarity, and pilot 1-5 items for resilience, stress, purpose and happiness, then shows a descriptive profile and support flags for a human reviewer. It does not change the HSAN score, has no fitted weights, and uses placeholder items to be replaced by licensed, validated scales. Evidence summary: Tsai et al. (2021), Cusack & Montgomery (2017), Glendening & Shinn (2017), Durbin et al. (2019), Mejia-Lancheros et al. (2021), Treglia (2016), Sutin et al. (2023). Nothing is stored or sent.

## v7 addendum: suggested help, agency log, human review

- **Individual tab:** a "Suggested help: DRAFT, pending human review" card lists agencies from simple rules (legal help, housing counseling and rental assistance, process guidance, history review, well-being support via 988). NYC, Philadelphia and the rest of Pennsylvania get different lists. The rules and cutoffs are design choices, untuned and not validated.
- **Human final review:** copying the referral summary and logging a case stay disabled until a reviewer enters initials, picks a decision (accept, modify, reject) and confirms. Any change to the case resets the confirmation. Rejected drafts cannot be copied.
- **Agency tab:** a case data-collection point (`agency-log.js`). Fields: intake source, services referred, optional audit-only demographics, later a 90-day outcome. A program summary gives draft recommendations (flagged "too few to act on" under 20 cases). Export as CSV; the log is kept in browser memory only. No names, addresses or free text.
- **Developer tab:** section 8 documents the rules, review gate, referral directory with source URLs and check date (2026-11-30), CSV data dictionary and privacy. The module does not change the HSAN score, baselines or bias audit.
- **Directory:** HUD housing counseling, NYC Right to Counsel, Housing Court Answers, NYC 311, NYC HRA Rental Assistance and Homebase, Pennsylvania Legal Aid Network, PALawHELP, Philly Tenant Hotline, 988. Confirm hours and eligibility before referring. PA 211 is not included (not verified).

## Colors and GitHub Pages

- Each tab has its own accent color (Individual teal, Agency blue, Developer purple, Household magenta). The risk-band colors (Low, Moderate, High, Urgent) and the amber warning boxes keep their meaning and were not changed. Colors are in the last block of `style.css`.
- Hosting on GitHub Pages: the site is plain static files with relative paths and no build step. Put the contents of this folder at the repository root (or in `/docs`), then Settings > Pages > Deploy from a branch > select the branch and folder. Open `index.html` locally to test first.
