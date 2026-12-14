# Microsoft Corporation (NASDAQ: MSFT) financial research

**As of:** 2026-12-14  
**Primary fiscal period:** FY2026 ended 2026-06-30  
**Latest quarter:** Q1 FY2027 ended 2026-09-30  
**Market-data date:** 2026-12-11  
**Currency and scale:** USD; millions except per-share amounts, ratios, and share counts expressly identified otherwise  
**Integration candidate:** `microsoft-fy2026-v1`

**Citation convention.** Bracketed citations provide a source key and exact locator. Each source key resolves to a committed `source_id`, `document_id`, and `sha256` in the evidence appendix. Derived values carry committed `calculation_id` references. Issuer statements, derived values, analyst judgments, gaps, and workflow status are kept distinct.

## Executive conclusion and evidence scope

**Integrated financial conclusion: positive, with rising capital-intensity and execution risk.** Microsoft’s reported revenue growth accelerated in FY2026 and remained strong in Q1 FY2027. Operating-margin ratios expanded even as gross-margin ratios compressed, and operating cash flow exceeded net income in every measured period. The counterweight is a substantial increase in cash capital expenditure: analyst-defined free cash flow (FCF) declined in each annual period and fell year over year in Q1 FY2027 despite higher operating cash flow. Liquidity remained adequate on the measured current ratio but moderated. These conclusions concern historical financial performance; they are not a price target, forecast, or investment recommendation. [S1 — Part II, Item 8, Income Statements and Cash Flows Statements, FY2024–FY2026; S2 — Part I, Item 1, Income Statements and Cash Flows Statements, Three Months Ended September 30, 2026 and 2025; calculations `FIN-CALC-002`, `FIN-CALC-009`, `FIN-CALC-013`, `FIN-CALC-017`, `FIN-CALC-022`, `FIN-CALC-024`, `FIN-CALC-027`, `FIN-CALC-029`, `FIN-CALC-032`, and `FIN-CALC-033`.]

The research boundary is the frozen, non-synthetic six-source snapshot retrieved through **2026-12-14T03:05:08Z**. It covers FY2024, FY2025, and FY2026, each ended June 30, plus the unaudited three months ended September 30, 2026 and the comparative quarter ended September 30, 2025. No later information, analyst consensus, peer dataset, forward guidance, or new forecast was introduced. The December 11, 2026 MSFT close and latest preserved Treasury observation are used only as valuation context. [S1–S6 — source identities and exact hashes in the evidence appendix; committed Data artifact `attempt-0001-data-researcher-artifact`.]

The integration uses four committed worker artifacts and all 36 committed Financial calculations. Comparable-company valuation and DCF were both assessed and found inapplicable under the committed evidence; no numerical target or fair-value conclusion is asserted. **Workflow status is separate:** this is a staged normal-integration candidate with `open_findings=[]`, not a verified final delivery. Independent review, final package verification, and explicit human approval remain distinct downstream gates.

## Business model, segments, competition, and growth drivers

### Business model and revenue mix

Microsoft generates revenue from cloud-based solutions, content and other services, software licensing and support, online advertising, and devices. Major expenses include employee compensation, cloud and datacenter operations, product design, manufacturing, marketing and sales, and income taxes. [S1 — Part II, Item 7, Overview, paragraphs beginning “Microsoft is a technology company” and “We generate revenue”; Business claim `BM-01`.]

Service and other revenue increased from **USD 180,349 million in FY2024** to **217,778 million in FY2025** and **267,143 million in FY2026**, while product revenue was **64,773 million**, **63,946 million**, and **64,696 million**, respectively. Total revenue was **245,122 million**, **281,724 million**, and **331,839 million**. This reported mix shift is consistent with cloud and services being the principal growth engine, but the mix itself does not prove product-level profitability. [S1 — Part II, Item 8, Income Statements, “Year Ended June 30,” Product revenue, Service and other revenue, and Total revenue rows, FY2024–FY2026.]

### Annual segment performance: former three-segment presentation

The following are issuer-reported GAAP segment amounts in **USD millions**. Segment operating income is the CODM profitability measure and reflects issuer-defined allocations. [S1 — Part II, Item 8, Note 18—Segment Information and Geographic Data, segment revenue and operating-income table, FY2024–FY2026; Business claim `BM-02`.]

| Former segment | FY2024 revenue | FY2025 revenue | FY2026 revenue | FY2024 operating income | FY2025 operating income | FY2026 operating income |
|---|---:|---:|---:|---:|---:|---:|
| Productivity and Business Processes | 106,820 | 120,810 | 139,996 | 59,661 | 69,773 | 83,879 |
| Intelligent Cloud | 87,464 | 106,265 | 137,791 | 37,813 | 44,589 | 56,972 |
| More Personal Computing | 50,838 | 54,649 | 54,052 | 11,959 | 14,166 | 14,386 |

FY2026 growth was driven by Microsoft Cloud: Intelligent Cloud benefited from Azure, Productivity and Business Processes from Microsoft 365 Commercial cloud, and More Personal Computing declined because of XBOX, partly offset by Search advertising. [S1 — Part II, Item 7, Fiscal Year 2026 Compared with Fiscal Year 2025, consolidated revenue paragraph and Reportable Segments discussion; Business claim `GROW-01`.]

Selected FY2026 product/service revenue included Server products and cloud services **USD 129,425 million**, Microsoft 365 Commercial products and cloud services **101,997 million**, XBOX **21,790 million**, LinkedIn **19,817 million**, Windows and Devices **17,084 million**, Search advertising **15,176 million**, Microsoft 365 Consumer products and cloud services **9,175 million**, Dynamics products and cloud services **9,006 million**, and Enterprise and partner services **8,260 million**. Product/service categories are a different presentation from reportable segments and must not be treated as segment equivalents. [S1 — Part II, Item 8, Note 18, “Revenue, classified by significant product and service offerings,” FY2026 column.]

### Q1 FY2027: recast two-segment presentation

Beginning FY2027, Microsoft changed to Agents and Infra and Devices and Consumer and recast prior-period segment information. These amounts must not be spliced directly into the annual former-segment series. [S2 — Part I, Item 1, Note 1—Accounting Policies, “Recast of Certain Prior Period Information,” and Note 16 opening and segment table; Business claim `BM-02`.]

| Recast segment; USD millions | Q1 FY2027 | Q1 FY2026 recast comparative | Issuer-reported revenue growth |
|---|---:|---:|---:|
| Agents and Infra — revenue | 76,795 | 61,672 | 25% |
| Agents and Infra — operating income | 40,558 | 32,718 | — |
| Devices and Consumer — revenue | 15,484 | 16,001 | -3% |
| Devices and Consumer — operating income | 5,357 | 5,243 | — |

[S2 — Part I, Item 1, Note 16 segment table, Three Months Ended September 30, columns 2026 and 2025; S3 — Business Highlights, Agents and Infra and Devices and Consumer revenue-growth bullets.]

### Competitive position and growth drivers

Microsoft identifies hybrid-cloud deployment, global scale, and a broad identity/security portfolio as Azure competitive advantages. It also acknowledges competition from cloud providers, hyperscalers, emerging AI competitors, open-source offerings, and current or potential partners. These are **issuer-stated advantages**, not independently established moat facts: the frozen evidence contains no independent market-share, market-sizing, churn, customer-win/loss, pricing-power, or peer operating-benchmark dataset. [S1 — Part I, Item 1, Operating Segments—Intelligent Cloud, Azure and Competition paragraphs; Business claim `COMP-01`; gap `G-BA-01`.]

The supported growth drivers are Azure consumption, Microsoft 365 commercial-cloud upsell and usage-based services, LinkedIn, Dynamics 365, and Search advertising. Their sustainability remains sensitive to demand, capacity, pricing, competition, execution, and macroeconomic conditions. No forward growth rate is inferred from the historical evidence.

## Historical financial performance, profitability, liquidity, leverage, and returns

### Reported income-statement performance

**Annual GAAP; USD millions except diluted EPS.** [S1 — Part II, Item 8, Income Statements, “Year Ended June 30,” FY2024–FY2026 named rows.]

| Metric | FY2024 | FY2025 | FY2026 |
|---|---:|---:|---:|
| Total revenue | 245,122 | 281,724 | 331,839 |
| Gross margin | 171,008 | 193,893 | 225,465 |
| Operating income | 109,433 | 128,528 | 155,237 |
| Net income | 88,136 | 101,832 | 133,749 |
| Diluted EPS, USD per share | 11.80 | 13.64 | 17.95 |

**Unaudited three-month GAAP; USD millions except diluted EPS.** [S2 — Part I, Item 1, Income Statements, Three Months Ended September 30, columns 2026 and 2025, named rows.]

| Metric | Q1 FY2026 | Q1 FY2027 |
|---|---:|---:|
| Total revenue | 77,673 | 92,279 |
| Gross margin | 53,630 | 62,559 |
| Operating income | 37,961 | 45,915 |
| Net income | 27,747 | 36,629 |
| Diluted EPS, USD per share | 3.72 | 4.92 |

### Derived growth and margins

All ratios below are dimensionless decimal ratios produced by the committed runtime calculations; annual and three-month periods are not directly comparable.

| Measure | Period | Result | Calculation ID |
|---|---|---:|---|
| Total-revenue growth | FY2025 versus FY2024 | 0.1493215623240671991906071262 | `FIN-CALC-001` |
| Total-revenue growth | FY2026 versus FY2025 | 0.1778868679984665843165651489 | `FIN-CALC-002` |
| Total-revenue growth | Q1 FY2027 versus Q1 FY2026 | 0.1880447517155253434269308511 | `FIN-CALC-013` |

| Period | Gross-margin ratio / calculation | Operating-margin ratio / calculation | Net-margin ratio / calculation |
|---|---|---|---|
| FY2024 | 0.6976444382797137751813382724 / `FIN-CALC-004` | 0.4464429957327371676144940071 / `FIN-CALC-007` | 0.359559729440849862517440295 / `FIN-CALC-010` |
| FY2025 | 0.688237423861651829450100098 / `FIN-CALC-005` | 0.4562195624085984864619272763 / `FIN-CALC-008` | 0.3614601524896707415768624611 / `FIN-CALC-011` |
| FY2026 | 0.6794409337058031153661866146 / `FIN-CALC-006` | 0.4678081840892722073053498835 / `FIN-CALC-009` | 0.403053890591521792194407529 / `FIN-CALC-012` |
| Q1 FY2026 | 0.6904587179586213999716761294 / `FIN-CALC-014` | 0.4887283869555701466404027139 / `FIN-CALC-016` | 0.3572283805183268317175852613 / `FIN-CALC-018` |
| Q1 FY2027 | 0.6779332242438691359897701536 / `FIN-CALC-015` | 0.4975671604590426857681596029 / `FIN-CALC-017` | 0.3969375480878639777197412196 / `FIN-CALC-019` |

Gross-margin ratios declined across FY2024–FY2026 and in the quarterly comparison, while operating-margin ratios increased. Net-margin ratios also rose, but FY2026 and Q1 GAAP comparisons include OpenAI investment effects and are not pure operating-improvement measures. Q1 FY2027 adjusted non-GAAP net income was **USD 36,422 million** versus **30,833 million** in Q1 FY2026; the derived growth ratio was **0.1812668245062108779554373561** (`FIN-CALC-037`). This issuer non-GAAP measure excludes OpenAI investment impacts and is not interchangeable with GAAP. [S3 — Opening GAAP-to-non-GAAP reconciliation table, Three Months Ended September 30, 2026 and 2025, Adjusted net income row and Non-GAAP Definition—Impact from investments in OpenAI.]

### Liquidity, leverage components, and returns

Current ratios use current assets divided by current liabilities. FY2024 balance-sheet inputs come from the preserved Companyfacts accession `0000950170-25-100235`; later annual inputs come from the FY2026 10-K and Q1 inputs from the 10-Q. [S4 — `facts.us-gaap.AssetsCurrent` and `LiabilitiesCurrent.units.USD[accn=0000950170-25-100235;end=2024-06-30]`; S1 — Part II, Item 8, Balance Sheets, June 30 columns 2026 and 2025; S2 — Part I, Item 1, Balance Sheets, September 30 and June 30, 2026.]

| Date | Current assets, USD millions | Current liabilities, USD millions | Current ratio | Calculation ID |
|---|---:|---:|---:|---|
| 2024-06-30 | 159,734 | 125,286 | 1.274954903181520680682598215 | `FIN-CALC-030` |
| 2025-06-30 | 191,131 | 141,218 | 1.353446444504241668909062584 | `FIN-CALC-031` |
| 2026-06-30 | 207,710 | 168,825 | 1.230327261957648452539612024 | `FIN-CALC-032` |
| 2026-09-30 | 186,137 | 151,968 | 1.224843388081701410823331228 | `FIN-CALC-033` |

Issuer-reported cash, cash equivalents, and short-term investments were **USD 94,565 million** at June 30, 2025, **76,843 million** at June 30, 2026, and **64,509 million** at September 30, 2026. Current portion of long-term debt was **2,999**, **9,227**, and **4,391 million** on those respective dates; long-term debt was **40,152**, **31,067**, and **31,090 million**. Total liabilities were **275,524**, **315,989**, and **308,894 million**, while total stockholders’ equity was **343,479**, **442,387**, and **470,509 million**. [S1 — Part II, Item 8, Balance Sheets, named rows; S2 — Part I, Item 1, Balance Sheets, named rows.]

No debt-to-equity or debt-to-assets ratio is asserted: the committed raw figures preserve current and noncurrent debt separately, and this integration does not manufacture a sourced total-debt subtotal. Finance leases and future commitments are also kept separate from debt.

Return on average stockholders’ equity was **0.3328082411153743079567812065** in FY2025 (`FIN-CALC-034`) and **0.3403862745048137977721392706** in FY2026 (`FIN-CALC-035`). FY2024 ROAE was not calculated because opening FY2023 equity is absent; Q1 ROAE was not annualized. FY2026 ROAE uses total-company GAAP net income, includes OpenAI investment effects, and is not an AI-return measure. [S1 — Part II, Item 8, Income Statements Net income and Balance Sheets Total stockholders’ equity; S4 — `facts.us-gaap.StockholdersEquity.units.USD[accn=0000950170-25-100235;end=2024-06-30]`.]

## Cash flow, capital expenditure, free cash flow, and capital allocation

FCF is an **analyst-defined** measure: GAAP net cash from operations plus the cash-flow-statement Additions to property and equipment line, retaining capex as a negative outflow. It excludes noncash finance-lease asset additions and is not AI-only cash flow. Cash conversion is CFO divided by GAAP net income. [S1 — Part II, Item 8, Cash Flows Statements, FY2024–FY2026; S2 — Part I, Item 1, Cash Flows Statements, Three Months Ended September 30, 2026 and 2025.]

| Period | CFO, USD millions | Cash capex, USD millions | FCF, USD millions / calculation | CFO/net income / calculation |
|---|---:|---:|---|---|
| FY2024 | 118,548 | -44,477 | 74,071 / `FIN-CALC-020` | 1.345057638195516020695289099 / `FIN-CALC-025` |
| FY2025 | 136,162 | -64,551 | 71,611 / `FIN-CALC-021` | 1.337123890329169612695419907 / `FIN-CALC-026` |
| FY2026 | 182,935 | -115,948 | 66,987 / `FIN-CALC-022` | 1.367748543914347023155313311 / `FIN-CALC-027` |
| Q1 FY2026 | 45,057 | -19,394 | 25,663 / `FIN-CALC-023` | 1.623851227159692939777273219 / `FIN-CALC-028` |
| Q1 FY2027 | 58,000 | -39,367 | 18,633 / `FIN-CALC-024` | 1.583444811488165115072756559 / `FIN-CALC-029` |

CFO exceeded net income throughout, a positive cash-quality indicator. Nevertheless, annual FCF declined from USD 74,071 million to 71,611 million and then 66,987 million. Q1 FY2027 FCF was below Q1 FY2026 despite higher CFO because cash capex was substantially higher. No FCF growth rate or quarterly annualization is introduced.

### Capital allocation

Annual common-stock repurchases were cash outflows of **USD 17,254 million**, **18,420 million**, and **22,271 million** in FY2024–FY2026; common-stock cash dividends paid were **21,771 million**, **24,082 million**, and **26,445 million**. Acquisition of companies, net of cash acquired and divestitures, and purchases of intangible and other assets were outflows of **69,132 million**, **5,978 million**, and **1,743 million**. [S1 — Part II, Item 8, Cash Flows Statements, named rows, FY2024–FY2026.]

In Q1 FY2027, repurchases were **USD 4,379 million**, dividends paid **6,757 million**, debt repayments **4,850 million**, and net cash used in financing **16,640 million**. The earnings release separately states that Microsoft returned **USD 10.2 billion** through dividends and repurchases. That issuer aggregate is not silently reconciled to the cash-flow paid/repurchase lines because timing and definitions differ. [S2 — Part I, Item 1, Cash Flows Statements, Q1 FY2027 named rows; S3 — Business Highlights—Devices and Consumer, final paragraph, “Microsoft returned $10.2 billion”; Business claim `CAP-01`.]

Noncash finance-lease right-of-use assets obtained in exchange for lease obligations were **USD 11,633 million**, **20,511 million**, and **24,608 million** in FY2024–FY2026. They are excluded from the cash-capex line and derived FCF. [S1 — Part II, Item 8, Note 11—Leases, supplemental cash-flow table, Finance leases row.]

## Azure, AI commercialization, and AI infrastructure returns

### Azure and Microsoft Cloud growth

Annual Microsoft Cloud revenue was **USD 137.7 billion in FY2024**, **168.9 billion in FY2025**, and **214.4 billion in FY2026**. Its annual definition includes Microsoft 365 Commercial cloud, Azure and other cloud services, the commercial portion of LinkedIn, and Dynamics 365. FY2026 Azure and other cloud services revenue increased an issuer-reported **41%**, but annual absolute Azure revenue was not disclosed. [S1 — Part II, Item 8, Note 18 paragraph following the product-revenue table; Part II, Item 7, Overview Azure and Microsoft Cloud bullets and Key Metrics definition.]

Q1 FY2027 Azure product revenue was **USD 33,165 million**, versus **22,384 million** in Q1 FY2026; derived growth was **0.4816386704789135096497498213** (`FIN-CALC-036`), consistent with the issuer’s rounded 48% disclosure. The Q1 metric is Azure-only and must not be spliced into the broader annual Azure and other cloud services metric. [S2 — Part I, Item 1, Note 16, revenue by significant product and service offering, Azure row; S3 — Business Highlights—Agents and Infra, Azure bullet.]

Q1 Microsoft Cloud revenue was **USD 63.9 billion**, versus **49.1 billion** a year earlier, with issuer-reported growth of **30%** and constant-currency growth of **31%**. The Q1 definition changed to Azure, Microsoft 365 commercial cloud, and Industry solutions cloud; it is not directly comparable with the annual definition. [S2 — Part I, Item 1, Note 16 paragraph after the product-revenue table and Part I, Item 2, Overview and Key Metrics; S3 — Business Highlights and constant-currency reconciliation.]

### Commercialization and OpenAI evidence

Microsoft attributes Q1 FY2027 Microsoft 365 commercial-cloud growth partly to higher revenue per user from premium-seat upsell including Microsoft 365 Copilot, E5 and E7, and usage-based services primarily GitHub Copilot; commercial seats grew **5%**. Consumer-cloud growth reflected revenue per user and **7%** subscriber growth. These disclosures establish monetization mechanisms, not separately reported Copilot or GitHub Copilot profit, paid seats, retention, or unit economics. [S2 — Part I, Item 2, Reportable Segments—Agents and Infra, Microsoft 365 cloud bullet; Business claim `AI-01`; gap `G-BA-02`.]

OpenAI commercial-arrangement revenue, inclusive of revenue-sharing payments, was **USD 24.1 billion in FY2026** and **10.0 billion in Q1 FY2027**. OpenAI accounts receivable were **USD 6.0 billion** at June 30, 2026 and **7.2 billion** at September 30, 2026; funded amounts were **11.9 billion** and **12.0 billion** against a **13.0 billion** total commitment. Microsoft’s approximate as-converted equity-method interest was **25%** and **24%** on those dates. These related-party amounts are not AI-only profitability or cash-return measures. [S2 — Part I, Item 1, Note 1—Accounting Policies, Related Parties, OpenAI paragraph; FY2026 comparator in S1 Note 1 Related Parties; Business claim `AI-03`.]

Commercial remaining performance obligation was **USD 678 billion** at June 30, 2026 and **677 billion** at September 30, 2026, with issuer-reported year-over-year growth of **84%** and **73%**, respectively. RPO supports demand visibility but is not revenue, profit, cash flow, or AI ROI; the annual and Q1 component descriptions differ. [S2 — Part I, Item 1, Note 2—Unearned Revenue, RPO paragraph and Part I, Item 2 Overview 73% bullet; FY2026 comparator in S1 Note 2 and Item 7 Overview 84% bullet.]

### Infrastructure investment and evidence on returns

Microsoft Cloud gross margin was an issuer-reported **66% in FY2026** and **66% in Q1 FY2027**. FY2026 compression reflected AI infrastructure investment and AI product usage, partly offset by efficiency gains; Q1 Azure mix offset product-level margin improvements. Cloud margin is not AI margin and cannot establish AI-specific ROI. [S1 — Part II, Item 7, consolidated gross-margin bullets and Intelligent Cloud gross-margin bullet; S2 — Part I, Item 2, consolidated gross-margin bullet; Business claim `AI-02`.]

The scale of investment is visible in total-company cash capex, noncash finance leases, and commitments. Total finance-lease liabilities were **USD 46,172 million** at June 30, 2025, **66,594 million** at June 30, 2026, and **70,973 million** at September 30, 2026. At June 30, 2026, future construction commitments were **34,566 million**, purchase commitments **194,060 million**, and operating and finance leases including imputed interest **443,506 million**. These are not current-period capex or a single debt subtotal. [S1 — Part II, Item 7, Liquidity and Capital Resources, future commitments table; Part II, Item 8, Note 11—Leases; S2 — Part I, Item 1, Note 10—Leases, Finance Leases—Total finance lease liabilities.]

**Judgment:** commercialization and demand evidence is favorable, but the snapshot provides no AI-only revenue, operating profit, invested capital, cash flow, utilization, or ROI. Total-company capex, cloud growth and margins, leases, RPO, and OpenAI commercial revenue cannot be combined into a supported AI return calculation. Gap `G-001` therefore remains unresolved.

## Growth prospects and material risks

### Evidence-bearing prospects, not forecasts

The historical evidence supports potential continued growth from Azure consumption, Microsoft 365 premium-seat and usage-based monetization, Dynamics 365, LinkedIn, Search advertising, and commercial RPO conversion. It also shows that growth requires substantial infrastructure spending and that accounting definitions changed across annual and Q1 presentations. No revenue, EPS, cash-flow, or target-price forecast is made because neither guidance nor consensus is preserved. [S1 — Part II, Item 7 growth drivers; S2 — Part I, Item 2 segment and RPO discussions; gaps `G-003` and `G-005`.]

### Material risks

- **AI investment return and capital intensity.** Cloud/AI investments are large and accelerated and precede fully developed revenue streams. Returns depend on demand, utilization, pricing, monetization, adoption, financing, and customers continuing AI workloads on Azure; expected returns may not materialize. [S1 — Part I, Item 1A, Strategic and Competitive Risks, paragraph beginning “Our cloud and AI strategy requires substantial investments” and following paragraphs; `RISK-01`.]
- **Capacity, supply, power, and execution.** Overestimated capacity can cause underutilization and impairment; insufficient capacity can limit service. Land, permits, affordable power, networking, GPUs, components, skilled labor, and third-party facilities are constraints. [S1 — Part I, Item 1A, AI-demand paragraph and Operational Risks infrastructure, electrical-power, and supply paragraphs; `RISK-02`.]
- **Competition.** Intense competition, platform-ecosystem rivalry, rapid technological change, and low barriers in some businesses can pressure volumes, prices, R&D, marketing, and sales costs. [S1 — Part I, Item 1A, Strategic and Competitive Risks—Competition in the technology sector, platform ecosystems, and business-model competition; `RISK-03`.]
- **Cybersecurity, privacy, and outages.** Cyberattacks, vulnerabilities, personal-data misuse, AI-expanded attack surfaces, third-party weaknesses, and cloud outages can reduce revenue, increase costs, create liability, and harm reputation. [S1 — Part I, Item 1A, Cybersecurity, Data Privacy, and Platform Abuse Risks; `RISK-04`.]
- **AI legal and reputational exposure.** Model flaws, biased or insufficient data, harmful outputs, autonomous-agent actions, misuse, IP claims, privacy concerns, and divergent regulation can cause liability, regulatory action, reputational harm, or weak adoption. [S1 — Part I, Item 1A, AI-development/deployment risk and Intellectual Property Risks; `RISK-05`.]
- **Regulation and litigation.** Privacy, cybersecurity, data, advertising, online-safety, and other regulation can require product or business-model changes and increase costs; claims and lawsuits can produce damages or injunctions. [S1 — Part I, Item 1A, Legal, Regulatory, and Litigation Risks; `RISK-06`.]
- **Tax.** The IRS seeks an additional **USD 28.9 billion plus penalties and interest** for 2004–2013, principally transfer pricing. Final resolution may differ from recorded amounts and adversely affect results. [S1 — Part I, Item 1A, “We may have additional tax liabilities,” IRS NOPA paragraph; `RISK-07`.]
- **Macroeconomic, geopolitical, and financial exposure.** Weakness in demand, interest rates, FX, trade restrictions, tariffs, sanctions, geopolitical conflict, and investment-market, credit, and liquidity risks may affect spending, costs, operations, collections, and impairment. [S1 — Part I, Item 1A, General Risks and related market/credit/liquidity paragraphs; `RISK-08`.]

## Valuation, assumptions, and limitations

### Sourced context only

MSFT’s historical unadjusted close on **2026-12-11** was **USD 439.91 per share**. The latest exact preserved common-share count is **7,426,194,552 at 2026-10-22**; the September 30, 2026 balance-sheet count is rounded to **7,427 million**. Neither share count is exact at the market-price date, so no market capitalization is calculated. [S5 — `data.tradesTable.rows[date=12/11/2026]`, close field; S4 — `facts.dei.EntityCommonStockSharesOutstanding.units.shares[accn=0001193125-26-436133;end=2026-10-22;filed=2026-10-28], val=7426194552`; S2 — Part I, Item 1, Balance Sheets, Common stock and paid-in capital row.]

The actual latest preserved Treasury CSV row is **2026-12-11**, with a **4.88% 10-year par yield**; the manifest-described **2026-12-03** row separately reports **5.08%**. Conflict `C-001` is preserved. A par yield is context, not a complete cost of equity or WACC. [S6 — CSV rows Date=12/11/2026 and Date=12/03/2026, 10 Yr column; manifest source_ref locator/limitation.]

### Comparable-company valuation: inapplicable under committed evidence

The snapshot contains only the subject company’s close. It lacks a reliable peer universe, consistently dated peer prices and financial measures, observed trading or transaction multiples, and analyst-consensus forward denominators. A subject-only trailing price/EPS ratio would not constitute comparable-company valuation or establish fair value. Required missing inputs are enumerated in committed Valuation artifact `attempt-0010-valuation-analyst-artifact`, gaps `G-003`, `G-004`, and `G-006`.

### DCF: inapplicable under committed evidence

Historical FCF of **USD 66,987 million in FY2026** (`FIN-CALC-022`) and **18,633 million in Q1 FY2027** (`FIN-CALC-024`) is not a forecast. The evidence lacks a supported explicit forecast horizon and cash-flow series, normalized terminal cash flow, terminal growth, equity-risk premium, beta, cost of debt, capital-structure weights, complete WACC, and a consistently dated enterprise-to-equity bridge. The Treasury yield cannot fill those gaps. No DCF base case exists, so no WACC-versus-terminal-growth test or plus/minus one-percentage-point sensitivity is numerically supportable. [Committed Valuation artifact `attempt-0010-valuation-analyst-artifact`, `valuation_inapplicability`, gaps `G-005`, `G-006`, and `VA-G-007`.]

**Valuation conclusion:** no selected numerical method, price target, fair-value range, enterprise value, peer multiple, expected return, or investment recommendation is produced. This is an evidence-sufficiency conclusion, not a claim that Microsoft cannot be valued with additional evidence.

## Robustness checks, unresolved issues, and evidence appendix

### Robustness checks performed

1. **Frozen-source integrity:** all six source files were hash- and byte-length-verified in the committed Data artifact; no raw source or manifest was modified.
2. **Cross-checks:** the Data artifact records three cross-checks covering FY2024–FY2026 income/cash-flow values, Q1 FY2027 income/cash-flow values, and agreement between the Q1 10-Q and earnings release. No numerical conflict was found in those checks.
3. **Calculation reproducibility:** the Financial artifact contains 36 unique runtime calculations across eight versioned formulas, with decimal-string inputs, 74 raw source figures, exact periods, units, accounting definitions, and code hash `64fd4ae2e9c7443954707343db57befb21907b8d0f66fb12cf22881470a8056e`. Lead validation independently reproduced all 36 records. This integration adds no new arithmetic.
4. **Period and definition discipline:** annual and quarterly data are separated; annual former-segment and Q1 recast-segment presentations are not spliced; annual and Q1 cloud definitions are not treated as identical; GAAP, issuer non-GAAP, and constant-currency measures remain distinct.
5. **Cash-flow discipline:** cash capex retains its negative sign; noncash finance-lease additions are excluded from FCF; the Q1 USD 10.2 billion capital-return aggregate is not silently reconciled to cash-flow lines.
6. **Valuation discipline:** no unsupported peer, forecast, discount-rate, share-count, or terminal assumption was substituted for missing evidence.
7. **Review state:** no critic findings are open in this staged candidate. This does not mean independent review has occurred or that verified-delivery gates have passed.

### Limitations and unresolved evidence issues

- **Q1 comparability:** Q1 FY2027 and Q1 FY2026 are unaudited three-month periods. No quarterly metric was annualized; seasonality prevents simplistic extrapolation.
- **Segment and cloud definitions:** annual/recast segments and annual/Q1 Microsoft Cloud and Azure definitions differ. Product/service categories are distinct from reportable segments; segment assets and separately identifiable segment depreciation/amortization are unavailable.
- **FY2024 balance sheet:** values come from Companyfacts accession `0000950170-25-100235`, not a separately preserved FY2024 HTML filing.
- **`G-001`:** AI-only revenue, profit, invested capital, cash flow, utilization, and ROI remain unavailable.
- **`G-002`:** annual absolute Azure revenue remains unavailable under a consistent definition.
- **`G-003`:** analyst-consensus revenue, EPS, forecasts, and target-price data remain unavailable.
- **`G-004`:** comparable peer, price, financial, and multiple evidence remains unavailable.
- **`G-005`:** no preserved earnings-call transcript or forward-guidance source is available.
- **`G-006`:** no exact 2026-12-11 share count is available.
- **`FA-G-007`:** FY2024 ROAE lacks opening FY2023 equity; Q1 returns were not annualized; no raw total-debt subtotal was invented.
- **`VA-G-007`:** DCF forecasts, terminal-value inputs, and complete WACC remain unavailable.
- **`G-BA-01` / `G-BA-02`:** independent competitive/industry evidence and separate Copilot/GitHub product economics remain unavailable.
- **`C-001`:** Treasury manifest metadata calls 2026-12-03 the latest observation, while the verified CSV contains rows through 2026-12-11. Both observations remain separately identified.
- **Workflow:** streamlined or incomplete evidence would not qualify as verified delivery. Here, full worker analysis is integrated, but independent critic review, final package verification, and human approval are still separate requirements.

### Committed artifact appendix

| Role | Committed artifact ID | Run-relative path | SHA-256 |
|---|---|---|---|
| Data | `attempt-0001-data-researcher-artifact` | `attempts/attempt-0001-data-researcher/artifact.json` | `18258ee381cce03a59e9d4d4abc49ea84628af8c3d88c44b6dd7e3ce88d0e9bf` |
| Business | `attempt-0003-business-analyst-artifact` | `attempts/attempt-0003-business-analyst/artifact.json` | `fd29488e8306d5e2b1e0d05859ee2ebdc76dacea07538e7bd3c3f851dcb3fba1` |
| Financial | `attempt-0007-financial-analyst-artifact` | `attempts/attempt-0007-financial-analyst/artifact.json` | `57f3a30adf36af5cf1702154f90c5e39f8fa0987b8530ed6063dc11c8ba4e15a` |
| Valuation | `attempt-0010-valuation-analyst-artifact` | `attempts/attempt-0010-valuation-analyst/artifact.json` | `3bbee3ca901d290bf48fb750ad0e744e596984dba1312c113fdfa7eb299fb781` |

### Calculation appendix

All 36 committed calculation IDs are referenced by the candidate; no additional calculation identity is introduced.

| Formula, version | Calculation IDs |
|---|---|
| `growth`, `v1` | `FIN-CALC-001`, `FIN-CALC-002`, `FIN-CALC-013`, `FIN-CALC-036`, `FIN-CALC-037` |
| `gross_margin`, `v1` | `FIN-CALC-004`, `FIN-CALC-005`, `FIN-CALC-006`, `FIN-CALC-014`, `FIN-CALC-015` |
| `operating_margin`, `v1` | `FIN-CALC-007`, `FIN-CALC-008`, `FIN-CALC-009`, `FIN-CALC-016`, `FIN-CALC-017` |
| `net_margin`, `v1` | `FIN-CALC-010`, `FIN-CALC-011`, `FIN-CALC-012`, `FIN-CALC-018`, `FIN-CALC-019` |
| `free_cash_flow`, `v1` | `FIN-CALC-020`, `FIN-CALC-021`, `FIN-CALC-022`, `FIN-CALC-023`, `FIN-CALC-024` |
| `cash_flow_conversion`, `v1` | `FIN-CALC-025`, `FIN-CALC-026`, `FIN-CALC-027`, `FIN-CALC-028`, `FIN-CALC-029` |
| `current_ratio`, `v1` | `FIN-CALC-030`, `FIN-CALC-031`, `FIN-CALC-032`, `FIN-CALC-033` |
| `return_on_average_capital`, `v1` | `FIN-CALC-034`, `FIN-CALC-035` |

### Source register

| Key | `source_id` | `document_id` | SHA-256 |
|---|---|---|---|
| S1 | `msft-fy2026-10k-sec-html` | `0001193125-26-323660-msft-20260630` | `e92b2a4cba1656421528207b4fcffd9c90e6db2508eed9249b18ea68ebf9b8a9` |
| S2 | `msft-q1-fy2027-10q-sec-html` | `0001193125-26-436133-msft-20260930` | `39506c02ac59a302bc93bc018b35fc222ac9b078b2fe92e3201c78f700023179` |
| S3 | `msft-q1-fy2027-earnings-release` | `0001193125-26-436122-ex99-1` | `ab944ccef9c3f4345988a2d7da921bd1bc3d385d03bc7f22352d4e108c7aaeb0` |
| S4 | `msft-sec-companyfacts-20261214` | `CIK0000789019-companyfacts-20261214` | `8c1903c041f5c27e86ed15f37debb1f41882b7904bba129ef9edc76478b1e8ea` |
| S5 | `msft-nasdaq-close-20261211` | `nasdaq-msft-historical-20261210-20261211` | `481e7994778dc544bb17fbf5f009f4d59404d6204b0ae80996fa2b372ccafd85` |
| S6 | `us-treasury-par-yield-20261203` | `treasury-daily-par-yield-curve-2026-20261214` | `0cb0e9f153923ba4fa0c54d5039f6840c4e07291defa3ad54430e6ef8776cedf` |

**End of staged integration narrative.**

---

## Post-review delivery addendum

This distributed report preserves the complete immutable integrated narrative above and adds the workflow outcome available after integration.

- **Consolidated Critic Lead Round 1:** clean; no findings, material concerns, specialist requests, or repairs. Committed artifact `attempt-0013-critic-lead-round-1-artifact`, SHA-256 `e4411e88a3ed605331c9754967fa9d4d80896bf17ee619703a97b96b177aee84`.
- **Consolidated Critic Lead Round 2:** clean; no findings, material concerns, specialist requests, or repairs. Committed artifact `attempt-0016-critic-lead-round-2-artifact`, SHA-256 `f247c2a6bd93488828573d8bf6d49771641a2cdf605d9f4221ca8d6237a682e9`.
- Both clean rounds cover the identical candidate SHA-256 `ef3f9c040976370af09b2c5a103cbd89b4eb4be23cb1a586f3d534172a9652c8` and evidence snapshot `evidence-afb13d6239d916565787a48c5f5dafe6775fcfb74c6b5364d8234c5e54419126`.
- Independent checks reproduced all 36 Financial calculations. Round 1 performed seven independent recalculations across six ratio formulas; Round 2 performed eight across seven, with zero mismatches.
- The financial conclusion remains **positive, with rising capital-intensity and execution risk**. Comparable-company valuation and DCF remain inapplicable under the frozen evidence; no price target or investment recommendation is produced.
- At report preparation, final package verification and explicit human approval remain separate pending gates. Statements in the immutable narrative about review not yet having occurred describe its original integration stage and are superseded only by this addendum's review facts.

The immutable integrated narrative SHA-256 is `7b77f76d00c292c3af28a75e3f1f7e785262e99ac300194cdd1600fc62e71178`. The delivered Markdown file differs from that committed narrative only by this addendum.
