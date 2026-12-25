# CDSL | The price of account growth

[![CDSL report cover with quarterly IPO and corporate action income](cover.jpg)](CDSL-Research.pdf)

**[Read the 10-page report](CDSL-Research.pdf)** &nbsp; / &nbsp; [Valuation](valuation.csv) &nbsp; / &nbsp; [Five-year forecast](forecast.csv) &nbsp; / &nbsp; [Python model](model.py)

**Ashwani Kumar Singh** | India equity research | NSE CDSL | 25 December 2026 | Unrated

## How much growth can investors count on?

CDSL added 2.83 crore demat accounts in the year to September 2026. Total income rose 22% year on year in the September quarter. IPO and corporate action fees supplied **INR 40 crore of the INR 76 crore increase**. Excluding those fees, growth was 12.9%. Treating the quarter as typical would overstate the evidence for recurring growth.

| Evidence | Implication |
| --- | --- |
| CDSL held 80.2% of investor accounts and 15.5% of listed equity value across both depositories in March 2026 [3]. | Account share measures distribution. Fee projections need eligible positions and chargeable debits. |
| FY26 sales rose INR 63 crore but operating expenses rose INR 106 crore [7]. | Test the pace of cost growth alongside new accounts. |
| At INR 1,368 per share on 24 December 2026, the trailing P/E was 56.6x [7]. | With a 40x exit P/E and a 12% annual return hurdle, EPS needs to compound at 19.4% before dividends. The base model gives 10.0%. |

### Scenario values in INR per share

| Case | Sep 2031 EPS | Exit P/E | Present value including dividends |
| --- | ---: | ---: | ---: |
| Bear | 22.02 | 25x | 363 |
| Base | 38.88 | 40x | 965 |
| Bull | 53.76 | 55x | 1,794 |

These cases test how much a premium valuation depends on future growth and multiple retention. The base case falls below the reference price. The bull case requires faster fee growth and an exit multiple close to the starting multiple. No probability weights or price targets are assigned.

## Reproduce the analysis

From this folder, run Python 3.10 or newer. The model uses the standard library and needs no network access.

~~~sh
python model.py
~~~

This validates five income and expense reconciliations, checks the trailing annual bridge, tests the reverse valuation and writes both forecast tables. Edit the growth arrays in [model.py](model.py) to test different paths. The figures in [report.py](report.py) combine model output with fixed commentary for this edition. Update the text when changing assumptions. To render the original PDF, install ReportLab and run the renderer.

~~~sh
python -m pip install reportlab
python report.py
~~~

### Measurement notes

- [Annual data](annual.csv) covers March years FY22-FY26 [7]. Sales exclude other income. CFO is operating cash flow and FCF is the provider's free cash flow. EPS is in INR.
- [Quarterly data](quarterly.csv) covers September 2025 through September 2026 [1, 2, 7]. Values are consolidated INR crore except accounts in lakh, issuers in units and custody in INR lakh crore. The debit column represents reported transaction charges. Events combine IPOs and corporate actions.
- Trailing total income = FY26 + H1 FY27 - H1 FY26 = 1,239 + 758 - 637 = 1,360. Net profit = 455 + 291 - 242 = 504 [2, 6]. Source figures are rounded.
- Each of six income lines compounds separately over five September years. Expenses grow from 688. Profit after tax equals 75% of the difference. EPS scales with group profit using the trailing ratio of 24.16 / 504, assuming stable ownership and share count.
- Present value = September 2031 EPS times exit P/E discounted for 4.77 years, plus five September dividends at 50% payout, individually discounted at 12%. This is a discounted exit-multiple exercise. The reverse calculation excludes distributions. Investment income is already in earnings.
- Growth, exit multiples, tax, payout, discount rate and review thresholds are scenario assumptions. They do not represent company guidance. The model omits dilution, major regulatory changes and severe outages.

## Source register

1. [CDSL  /  Q2 FY27 investor presentation](https://www.cdslindia.com/downloads/InvestorRels/Financial/CDSL_InvestorPresentation_Signed.pdf) - Business statistics and consolidated income and expenses, slides 11 and 18.
2. [CDSL  /  September 2026 results](https://www.cdslindia.com/Downloads/About/Media/Media%20Release%20-%20CDSL%20declares%20financial%20results%20for%20Q2%20and%20H1%20FY27_Updated.pdf) - Quarterly and half-year consolidated total income and profit, page 1.
3. [SEBI  /  Annual report 2025-26](https://www.sebi.gov.in/reports-and-statistics/publications/aug-2026/SEBI%20ANNUAL%20REPORT%202025_26.pdf#page=76) - Table 4.6, depository statistics for March 2025 and March 2026.
4. [CDSL  /  Issuer and RTA instructions](https://www.cdslindia.com/Downloads/RTA/RTA-Operating-Instructions-as-on-September-30-2026.pdf#page=43) - Chapter 6, section 6.3, annual listed issuer custody charges.
5. [CDSL  /  DP tariff schedule](https://www.cdslindia.com/DP/CurrentDPs.html) - Standard debit tariff, concessions and service-specific exemptions.
6. [CDSL  /  FY26 results](https://www.cdslindia.com/Downloads/About/Media/Financial%20Media%20Release_CDSL%20declares%20financial%20results%20for%20Q4%20and%20FY26.pdf) - Consolidated FY25 and FY26 income, quarterly and annual earnings.
7. [Screener  /  Consolidated CDSL](https://www.screener.in/company/CDSL/consolidated/) - Historical financials, cash flows, EPS and rounded market close on 24 December 2026.

Public links may update. The CSV snapshots preserve the inputs used here. This independent educational portfolio project was prepared with AI assistance and does not provide investment advice.
