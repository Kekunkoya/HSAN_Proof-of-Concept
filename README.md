# HSAN Proof of Concept 

## New in v17:
| Tab | Who | Content |
|---|---|---|
| 1. Household app (public) | A person or household | Own answers, lookalike screening from public Census Household Pulse data, county HSAN card, "share with an agency" mock-up (design only) |
| 2. Agency case view (staff) | Agency staff | Situation score, Housing Agency prediction, homelessness-flag baseline, human sign-off, case log, optional loader for a shared household summary |
| 3. County dashboard | Managers and grant writers | County HSAN score, rank, tipping zone, eviction-filing evidence, grant-text summary table (copy text, CSV) |
| 4. Developer | Researcher | Methods, results, audits, new section 14 |

Two limits
1. Person-level agency predictions were trained on people who already contacted the agency. They are not applied to the public app. The public app shows only own-answer screening and the county HSAN card.
2. The app-to-agency link needs consent, a secure handoff, agency agreements and pending data-use approval. The share step is a design mock-up: nothing is stored or sent.

Other notes
- County HSAN = probability of being a high eviction-filing county (cutoff 6.32 filings per 100 renter households). It is not homelessness.
- Agency contact counts by county are not added (data-use approval pending).
- Moved: county ranking by horizon and eviction/sentiment county views now sit in the County dashboard; the case log sits in the Agency case view.
- No score or model changed from v16. v16 is unchanged.

## New in v17: tabs restructured by who uses them
| Tab | Who | Content |
|---|---|---|
| 1. Household app (public) | a person or household | own answers, lookalike screening from public Census Household Pulse data, county or borough HSAN card, "share with an agency" mock-up (design only) |
| 2. Agency case view (staff) | agency staff | Situation score, Housing Agency prediction, homelessness-flag baseline, human sign-off, case log, optional loader for a shared household summary |
| 3. County dashboard (managers and grant writers) | managers, grant writers | county HSAN score, rank, tipping zone, eviction-filing evidence, grant-text summary table (copy text and CSV) |
| 4. Developer | researcher | methods, results, audits |

- Household app asks for location in two steps: Pennsylvania (63 counties) or New York City (5 boroughs), then the county or borough. The two are kept separate; the card shows the rank in the combined list and within Pennsylvania or New York City. Place is not an input to the screening result.
- Limit 1: the Housing Agency prediction and homelessness-flag baseline were trained on people who had already contacted an agency, so they are not shown in the public app.
- Limit 2: the app-to-agency link needs consent, a secure handoff and agency agreements, and the data-use approval is pending. The share step is a design mock-up; nothing is stored or sent.
- County HSAN score = STGNN + opinion dynamics, probability of a high eviction-filing county. It is not homelessness. Agency contact counts by county are not included (data-use approval pending).
- Moved: county ranking by horizon and the LSC/sentiment county views go to the County dashboard; the case log goes to the Agency case view.
- No score or model changed. v16 is unchanged.


