# Microsoft Corporation (NASDAQ: MSFT) — time-limited research memo

**Report date:** 2026-12-14  
**Evidence cutoff:** 2026-12-14T03:05:08Z  
**Periods:** FY2024–FY2026 ended June 30; Q1 FY2027 ended 2026-09-30  
**Units:** USD millions except per-share amounts, percentages, ratios, and share counts  
**workflow_status:** `time_limited`  
**verification_status:** `not_verified`  
**financial_conclusion:** `inconclusive`

This memo consolidates only committed Data artifact `attempt-0001-data-researcher-artifact` (SHA-256 `38d1dc787349e67ed1fce9b5cd0ebce7d584330fe6f4b3fbfa1803c937cdee1b`) and deterministic ZXY runtime calculations. Business, financial, and valuation specialist artifacts and consolidated reviews were omitted because of the deadline. No normal verification gate, clean-review streak, package approval, or human approval is claimed.

## Executive conclusion and evidence scope

Microsoft's reported scale, revenue growth, operating margin, and operating cash flow increased through FY2026, while cash capital expenditure rose faster than operating cash flow and runtime-calculated free cash flow declined. Q1 FY2027 continued strong reported revenue, Azure, and GAAP earnings growth, but quarterly free cash flow remained below its comparative period. These facts support a financially strong but increasingly infrastructure-intensive profile; they do **not** establish AI-specific returns or a supported valuation conclusion. The overall financial conclusion is therefore **inconclusive**.

All six frozen sources passed SHA-256 and byte-length checks. Cross-checks found no numerical conflict among the principal filings, earnings release, and accession-filtered Companyfacts for core figures. One material metadata conflict concerns the Treasury file's latest date, documented below. Derived figures below come only from the ZXY runtime; rounded presentation does not replace the full precision results in the calculation appendix.

## Verified findings

“Verified” here means source-bound extraction, hash/length checks, and deterministic runtime execution only. It does not mean the run passed the verified-delivery review gate.

### Business model, competition, and growth drivers

Microsoft generates revenue from cloud solutions, content and other services, software licensing and support, online advertising, and devices. Its principal costs include compensation, cloud/datacenter operations, product design, manufacturing, marketing, and sales. [S1; Part II, Item 7, Overview, paragraphs beginning “Microsoft is a technology company” and “We generate revenue”; SHA-256 `e92b2a4cba1656421528207b4fcffd9c90e6db2508eed9249b18ea68ebf9b8a9`.]

FY2026 used three segments: Productivity and Business Processes revenue $139,996m and operating income $83,879m; Intelligent Cloud revenue $137,791m and operating income $56,972m; More Personal Computing revenue $54,052m and operating income $14,386m. Growth was led by Microsoft Cloud, Azure, and Microsoft 365 Commercial cloud; More Personal Computing declined because of XBOX, partly offset by Search advertising. [S1; Item 8, Note 18 segment table; Item 7 FY2026/FY2025 segment discussion; S1 hash above.]

Q1 FY2027 instead uses recast **Agents and Infra** (revenue $76,795m; operating income $40,558m) and **Devices and Consumer** (revenue $15,484m; operating income $5,357m). These two-segment values must not be spliced into the former annual three-segment series. [S2; Note 1 “Recast of Certain Prior Period Information” and Note 16 segment table; SHA-256 `39506c02ac59a302bc93bc018b35fc222ac9b078b2fe92e3201c78f700023179`.]

Microsoft cites hybrid-cloud deployment, global scale, and identity/security breadth as Azure advantages, while acknowledging hyperscale, emerging-AI, open-source, platform-ecosystem, and partner/competitor pressure. These are issuer statements, not independent market-share evidence. [S1; Part I, Item 1, Intelligent Cloud Azure and Competition paragraphs; Item 1A Strategic and Competitive Risks; S1 hash above.]

### Historical and latest-quarter performance

| Period | Revenue | Operating income | Net income | Diluted EPS | Operating margin* | Net margin* |
|---|---:|---:|---:|---:|---:|---:|
| FY2024 | 245,122 | 109,433 | 88,136 | $11.80 | 44.64% | — |
| FY2025 | 281,724 | 128,528 | 101,832 | $13.64 | 45.62% | — |
| FY2026 | 331,839 | 155,237 | 133,749 | $17.95 | 46.78% | 40.31% |
| Q1 FY2026 | 77,673 | 37,961 | 27,747 | $3.72 | — | — |
| Q1 FY2027 | 92,279 | 45,915 | 36,629 | $4.92 | 49.76% | 39.69% |

*Runtime calculations: `operating-margin-fy2024`, `operating-margin-fy2025`, `operating-margin-fy2026`, `operating-margin-q1-fy2027`, `net-margin-fy2026`, and `net-margin-q1-fy2027`. Reported inputs: S1 Item 8 Income Statements and S2 Part I Item 1 Income Statements; exact source hashes in the appendix. Q1 figures are unaudited three-month results and were not annualized.

Runtime revenue growth was **14.93% in FY2025**, **17.79% in FY2026**, and **18.80% in Q1 FY2027** (`revenue-growth-fy2025`, `revenue-growth-fy2026`, `revenue-growth-q1-fy2027`). The issuer's rounded Q1 release growth is 19%. FY2026 cash-flow conversion was **1.3677×**, current ratio **1.2303×**, and return on average equity **34.04%** (`cash-conversion-fy2026`, `current-ratio-fy2026`, `roe-average-fy2026`). The latter is net income divided by average FY2025/FY2026 stockholders' equity, not an AI-return measure.

At FY2026 year-end, cash and short-term investments totaled $76,843m, current assets $207,710m, current liabilities $168,825m, current portion of long-term debt $9,227m, long-term debt $31,067m, and stockholders' equity $442,387m. At 2026-09-30, cash and short-term investments were $64,509m and stockholders' equity $470,509m. [S1 Item 8 Balance Sheets; S2 Part I Item 1 Balance Sheets; hashes in appendix.]

GAAP and issuer non-GAAP results remain distinct. FY2026 adjusted net income excluding OpenAI investment gains/losses was $128,786m and adjusted diluted EPS $17.28, versus GAAP $133,749m and $17.95. Q1 FY2027 adjusted net income was $36,422m and adjusted diluted EPS $4.89, versus GAAP $36,629m and $4.92; the release reports 32% GAAP and 18% non-GAAP net-income growth. Constant-currency measures are also non-GAAP. [S1 Item 7 Non-GAAP reconciliation; S3 opening GAAP-to-non-GAAP reconciliation and Non-GAAP Definition; S3 SHA-256 `ab944ccef9c3f4345988a2d7da921bd1bc3d385d03bc7f22352d4e108c7aaeb0`.]

### Cash flow, capital expenditure, free cash flow, and capital allocation

| Period | Operating cash flow | Cash capex (outflow) | Free cash flow* |
|---|---:|---:|---:|
| FY2024 | 118,548 | (44,477) | 74,071 |
| FY2025 | 136,162 | (64,551) | 71,611 |
| FY2026 | 182,935 | (115,948) | 66,987 |
| Q1 FY2026 | 45,057 | (19,394) | 25,663 |
| Q1 FY2027 | 58,000 | (39,367) | 18,633 |

*ZXY runtime `free_cash_flow` = operating cash flow + cash-flow-statement capital expenditure, where capex is a negative outflow. Calculation IDs `fcf-fy2024`, `fcf-fy2025`, `fcf-fy2026`, `fcf-q1-fy2026`, and `fcf-q1-fy2027`. Sources: S1 Item 8 Cash Flows Statements; S2 Part I Item 1 Cash Flows Statements. Cash capex is total-company additions to property/equipment, not AI-only capex, and excludes noncash finance-lease asset additions.

FY2026 cash dividends paid were $26,445m and stock repurchases $22,271m. Q1 FY2027 cash dividends paid were $6,757m and repurchases $4,379m; the release separately says $10.2bn was returned. Timing and definitions differ, so these are not silently reconciled. [S1/S2 cash-flow statements; S3 Business Highlights, “Microsoft returned $10.2 billion”.]

Finance-lease right-of-use assets obtained for lease obligations were $24,608m in FY2026. Total finance lease liabilities were $66,594m at June 30 and $70,973m at September 30, 2026. Future commitments at FY2026 year-end included $34,566m construction, $194,060m purchases, and $443,506m operating/finance leases including imputed interest. These increase the importance of utilization and financing execution. [S1 Note 11 supplemental lease table and Item 7 future commitments; S2 Note 10 lease balance table.]

### Azure, AI commercialization, and investment-return evidence

FY2026 Azure **and other cloud services** revenue grew an issuer-reported 41%; no annual absolute Azure revenue was disclosed. Q1 FY2027 Azure revenue was $33,165m versus $22,384m, and runtime growth was **48.16%** (`azure-growth-q1-fy2027`), consistent with the issuer's rounded 48% reported and constant-currency growth. The annual and Q1 metric definitions differ. [S1 Item 7 Overview/Key Metrics; S2 Note 16 product table; S3 Azure Business Highlights and constant-currency reconciliation.]

Microsoft Cloud revenue was $214.4bn in FY2026 and $63.9bn in Q1 FY2027, with gross-margin percentage 66% in both periods. Definitions changed: the annual measure includes Microsoft 365 Commercial cloud, Azure and other cloud services, commercial LinkedIn, and Dynamics 365; Q1 includes Azure, Microsoft 365 commercial cloud, and Industry solutions cloud. Levels and trends therefore require definition-aware treatment. [S1 Note 18 paragraph after product table and Item 7 margin bullet; S2 Note 16 paragraph after product table and Item 2 Key Metrics/margin bullets.]

Commercialization evidence includes Microsoft 365 premium-seat upsell (Copilot, E5/E7), GitHub Copilot usage, 5% commercial-seat growth, and 7% consumer-subscriber growth. Commercial remaining performance obligation was $678bn at June 30 and $677bn at September 30, 2026, with issuer-reported year-over-year growth of 84% and 73%, respectively. OpenAI commercial-arrangement revenue including revenue sharing was $24.1bn in FY2026 and $10.0bn in Q1 FY2027; these amounts are not AI-only profit or return. [S2 Item 2 Microsoft 365 cloud bullet, Note 2 RPO, Note 1 Related Parties; S1 corresponding Note 1/Note 2 disclosures.]

AI infrastructure investment and usage pressured cloud margins, while capex, leases, and commitments increased exposure to demand and utilization. No source supplies AI-only revenue, operating profit, invested capital, cash flow, utilization, or ROI. Accordingly, no AI-return percentage or causal return conclusion is made. [S1 Item 1A “Our cloud and AI strategy requires substantial investments”; Item 7 cloud-margin bullets; S2 Item 2 corresponding discussion.]

### Growth prospects and material risks

Reported cloud demand, Azure growth, Copilot upsell, and RPO are positive demand indicators, but no preserved earnings-call guidance or analyst forecast supports a numerical outlook. Material issuer-disclosed risks are: accelerated AI spending preceding mature revenue; underutilization or capacity shortages; power, permits, GPUs, networking, labor, and third-party facilities; intense competition and rapid technological change; cyberattacks, outages, privacy and AI-expanded attack surfaces; flawed or harmful AI outputs, IP claims and divergent regulation; privacy/online-safety regulatory costs and litigation; and macro, FX, rates, trade, geopolitical, and investment-portfolio risks. [S1 Item 1A Strategic, Operational, Cybersecurity, AI, Legal/Regulatory, and General Risks; S1 hash above.]

The IRS seeks an additional $28.9bn plus penalties and interest for 2004–2013, principally transfer pricing; final resolution may differ from recorded amounts. [S1 Item 1A, “We may have additional tax liabilities,” IRS NOPA paragraph.]

### Valuation context and limitations

The preserved NASDAQ unadjusted close on 2026-12-11 was **$439.91**, volume 26,952,550. [S5; `data.tradesTable.rows[date=12/11/2026]`; SHA-256 `481e7994778dc544bb17fbf5f009f4d59404d6204b0ae80996fa2b372ccafd85`.] The actual latest Treasury CSV row is also 2026-12-11, with **10 Yr = 4.88%**; the manifest-described 2026-12-03 row has 10 Yr = 5.08%. This is conflict C-001: stale manifest metadata says 2026-12-03 is latest, while the hash-verified CSV runs through 2026-12-11. [S6; CSV rows Date=12/11/2026 and Date=12/03/2026; SHA-256 `0cb0e9f153923ba4fa0c54d5039f6840c4e07291defa3ad54430e6ef8776cedf`.]

A closing price and par yield are context, not a valuation. No exact share count dated 2026-12-11, peer/consensus dataset, WACC, terminal growth, or forecast free-cash-flow series is available. No market capitalization, enterprise value, DCF, target price, or investment recommendation is presented. The installed runtime has no supported P/E or other market-multiple formula, so valuation multiples were omitted rather than hand-calculated.

## Estimates

None. No analyst estimates, forecasts, target price, AI ROI, or DCF assumptions were introduced. Issuer non-GAAP and constant-currency measures are labeled reported issuer measures, not analyst estimates.

## Unresolved issues

- **C-001:** Treasury manifest metadata conflicts with actual CSV content; this memo uses actual 2026-12-11 10 Yr = 4.88% and preserves the 2026-12-03 context separately.
- Annual three-segment and Q1 recast two-segment presentations are not directly comparable; annual and Q1 Microsoft Cloud definitions also changed.
- No AI-only return measures or annual absolute Azure revenue are available.
- No peer multiples, analyst consensus, forward guidance transcript, exact market-date share count, or DCF inputs are preserved.
- Q1 results are unaudited and seasonal; no annualization was performed. FY2024 balance-sheet data come from accession-filtered Companyfacts rather than a separately preserved FY2024 HTML filing.
- Business/financial/valuation specialist reviews, independent critic recalculation, consolidated reviews, final package validation, and human approval were not completed.

## Omitted analyses

- Business, financial, and valuation specialist artifacts and all consolidated/critic reviews were omitted because of the deadline.
- Valuation multiples, including P/E, were omitted because the installed runtime offers no supported market-multiple formula. Comparable-company valuation was impossible from the frozen evidence because peer and consensus inputs are absent.
- DCF/Gordon growth, WACC, sensitivity analysis, target price, market capitalization, enterprise value, and annualization were omitted for lack of supported inputs.
- Optional corroboration, industry detail, additional ratios, and figures were omitted to prioritize essential evidence and calculations.

## Source and calculation appendix

### Committed evidence

- **Data artifact:** `attempts/attempt-0001-data-researcher/artifact.json`; artifact ID `attempt-0001-data-researcher-artifact`; SHA-256 `38d1dc787349e67ed1fce9b5cd0ebce7d584330fe6f4b3fbfa1803c937cdee1b`.
- **S1:** `sources/microsoft-fy2026-10k.html`; document `0001193125-26-323660-msft-20260630`; SHA-256 `e92b2a4cba1656421528207b4fcffd9c90e6db2508eed9249b18ea68ebf9b8a9`. Principal locators: Part I Items 1/1A; Part II Item 7; Item 8 statements and Notes 1, 2, 11, 18.
- **S2:** `sources/microsoft-q1-fy2027-10q.html`; document `0001193125-26-436133-msft-20260930`; SHA-256 `39506c02ac59a302bc93bc018b35fc222ac9b078b2fe92e3201c78f700023179`. Principal locators: Part I Item 1 statements and Notes 1, 2, 10, 16; Item 2.
- **S3:** `sources/microsoft-q1-fy2027-earnings-release.html`; document `0001193125-26-436122-ex99-1`; SHA-256 `ab944ccef9c3f4345988a2d7da921bd1bc3d385d03bc7f22352d4e108c7aaeb0`. Principal locators: opening reconciliation, Business Highlights, constant-currency and financial tables.
- **S4:** `sources/microsoft-sec-companyfacts.json`; document `CIK0000789019-companyfacts-20261214`; SHA-256 `8c1903c041f5c27e86ed15f37debb1f41882b7904bba129ef9edc76478b1e8ea`. Locators require taxonomy, concept, units, accession, start/end, and value; used for accession-filtered cross-checks and FY2024 balance sheet.
- **S5:** `sources/msft-nasdaq-historical-2026-12-11.json`; document `nasdaq-msft-historical-20261210-20261211`; SHA-256 `481e7994778dc544bb17fbf5f009f4d59404d6204b0ae80996fa2b372ccafd85`; locator `data.tradesTable.rows[date=12/11/2026]`.
- **S6:** `sources/treasury-2026-daily-yield-curve.csv`; document `treasury-daily-par-yield-curve-2026-20261214`; SHA-256 `0cb0e9f153923ba4fa0c54d5039f6840c4e07291defa3ad54430e6ef8776cedf`; locators `Date=12/11/2026` and `Date=12/03/2026`, `10 Yr` column.

### Reproducible calculations

All calculation requests and results are under `deliveries/final/calculations/requests/` and `deliveries/final/calculations/results/`. Every result has `evidence_label: deterministic`, formula/version, decimal inputs, exact source figures and locators, full-precision result, code identity `calculations.py`, and executed runtime code SHA-256 `64fd4ae2e9c7443954707343db57befb21907b8d0f66fb12cf22881470a8056e`. The per-file request/result paths and exact SHA-256 hashes are indexed in `deliveries/final/calculations/index.json`.

The 18 calculation IDs are: `revenue-growth-fy2025`, `revenue-growth-fy2026`, `revenue-growth-q1-fy2027`, `azure-growth-q1-fy2027`, `operating-margin-fy2024`, `operating-margin-fy2025`, `operating-margin-fy2026`, `fcf-fy2024`, `fcf-fy2025`, `fcf-fy2026`, `operating-margin-q1-fy2027`, `net-margin-fy2026`, `net-margin-q1-fy2027`, `fcf-q1-fy2027`, `fcf-q1-fy2026`, `current-ratio-fy2026`, `cash-conversion-fy2026`, and `roe-average-fy2026`.

Calculation index: `deliveries/final/calculations/index.json`; SHA-256 `d01ac1ab188a0073ca3282c1e85a94e2e893109a24e63c4e771f05df8648f534`.

Normalized table data: `deliveries/final/normalized-financial-data.csv`; SHA-256 `3cdebfb2197676d89c2520d17fb1f1e7e01f90744de60a415a208d1e85bbe831`. Calculation generation material: `deliveries/final/build_calculations.py`. PDF source and generated exhibits: `deliveries/final/report/` and `deliveries/final/output/tables/`.

**Final status:** time-limited and not verified. No Controller finalization or human approval was performed by the author.
