# Decisions

One entry per decision: date, what, why, alternatives considered. Newest last. The mission (Oscar, 22 Oct 2026):
make the toolkit and oslo-quant the best analysis setup one person can have for Oslo Børs, with every judgement
logged so it can be measured. Rules: no invented numbers (estimates marked EST), sources for every "best
practice" claim, structure not wording from other analysts, no push without an explicit yes, private cases and
the research book stay out of public repositories.

## 2026-10-22 – Working method

- **One branch per phase** (`phase-1-research`, `phase-2-rules`, `phase-3-measurable`, `phase-4-routine`). The
  mission asks for one pull request per phase *and* no push without an explicit yes. The two are reconciled by
  committing each phase on its own branch with the PR description in `docs/pr/phase-N.md`; the PR is opened only
  after Oscar says yes to the push.
- **Phase 1 runs as four parallel research agents** (rankings; report structure; documented errors; the craft),
  each writing one file in `docs/research/` with a source for every claim and a section "Det som ikke lot seg finne
  offentlig". Paywalled sources (Bloomberg, FactSet, Infront, broker portals, Kapital's full ranking tables) are
  named as such, not reconstructed.
- **Copyright:** the research notes describe the structure of analyst reports (sections, order, lengths, what is
  quantified) and paraphrase arguments; no report text is reproduced beyond short attributed quotes.
- **No self-assessment of quality.** Whether a case is good is decided by the calibration report (phase 3) and
  blind judges Oscar recruits, not by the tool's author.

## 2026-10-22 – Phase 3 built ahead of phases 1-2 where it does not depend on the research

- **Judgement log lives in oslo-quant, data stays private.** Code: `osloquant/judgements.py` (public repo); data:
  `~/osloquant-home/judgements.jsonl` (private, like the research book). Append-only JSON lines, each row with the
  SHA-256 of its content and of the previous row. Alternative rejected: a git branch per log (public by default)
  and a database (edits are silent). The chain makes edits visible, not impossible; the head hash is printed on
  every write and recorded by the monthly routine (phase 4) so a rewritten file can be spotted against it.
- **What a judgement is:** date, call price, rating (BUY/HOLD/SELL), 12-month target, bear/base/bull values,
  scenario probabilities (must sum to 1; the target must lie between bear and bull), kill criteria, thesis. A
  changed view is a new row. Kill checks are their own rows (criterion, breached, action).
- **Calibration metrics:** total return from the *call price* (not that day's close) times the dividend factor of
  the adjusted series; excess over OSEBX; direction = sign of excess for BUY/SELL, within ±10 % for HOLD; price
  vs target; inside the bear-bull band; three-way Brier score of the scenario nearest the outcome, only after the
  horizon. Calls younger than 12 months are "provisional" and reported separately – they are not evidence.
- **First two rows logged 22 Oct 2026**, one per research-book case; the rows, their figures and the head hash
  stay in `~/osloquant-home/judgements.jsonl` (private).
- **Case gate thresholds** (`model_builder/case_gate.py`, tested in CI on the example and SATS workbooks): the
  reverse DCF must be solved, at least one market-implied driver (final-year EBIT margin or revenue CAGR) must
  differ from ours by ≥ 1.0pp, and |DCF/price − 1| ≥ 10 %. 1pp is the smallest gap that moves value by more than
  the sensitivity table's half-step (≈ NOK 4/share per pp of margin in both cases); 10 % matches the toolkit's
  BUY/SELL thresholds. Both are provisional until the phase 1-2 research says what top analysts use.
- **Blind test design:** documents under opaque ids, order shuffled per judge (seeded by initials), the key in a
  separate file never sent to judges (`*.key.json` git-ignored), fairness warnings for word counts outside ±25 %,
  differing sections or broker names. Fewer than five judges is reported as anecdote. Specs for private cases
  are git-ignored.
- **Public signal page:** `site/signals.html` in oslo-quant states that no buy signal pays after a 0.5 % round trip,
  with the scorecard, and the caveats (survivorship, overlapping windows inflate t-statistics).

## 2026-10-22 – Phase 2: rules and checks

- **ANALYSE.md is the rulebook**; every rule cites the research note, source, study or case behind it. English,
  like the rest of the repository.
- **The 30 failure modes run in Python, not as new Excel check rows** (`model_builder/audit.py`). Reason: they need
  the case's META (sector, guidance, conflicts, reasons) and must run in CI without Excel; adding 30 rows to the
  Checks sheet would change the cell map of every committed workbook. `verify_dcf.py` prints the audit when
  `EQR_CASE` is set; `stress_test.py` ends with research-driven stresses from a fresh copy of the workbook.
- **Six statuses** – PASS, WARN, FLAG, FAIL, MISSING, N/A, plus JUSTIFIED. A missing input is MISSING, never PASS.
  A judgement flag clears only with a written reason in `META['reasons']`, which keeps the judgement on the record.
- **Thresholds** (proposals from 03 §5 unless sourced): real CAGR 20 % (Base Rate Book: 18 % of small firms reach it
  over ten years), bear ≥ 25 % below base and growth spread ≥ 5pp, final margin ≤ historical max + 2pp, RONIC/WACC
  warn 1.5x / flag 2.0x, TV share 80/90 %, commodity deck ±10 % vs forwards, consensus ±2 %, price −25 % or model
  > 120 days, TSR Ke + 15/40pp, NWC/sales −5pp (or −1pp in a growth year), D/V ±5pp, ERP 4-6 % and size + specific
  ≤ 3pp (PwC/FFN 2025), exit vs Gordon ±25 %, DCF weight ≥ 50 %, balance sheet ≤ 120 days.
- **NWC release rule refined after the first run:** a business with negative working capital (SATS: prepaid
  memberships) releases cash as it grows at a stable ratio; only a falling NWC/sales ratio is flagged.
- **Margin-reversion stress uses the last three actual years**, not the full history: SATS's history includes the
  pandemic years 2020-21 and gave a meaningless NOK 1.7 per share. Result: SATS NOK 30.5 – SELL; the private case also turns SELL.
- **META reasons for SATS (public) and the private case (git-ignored data module)** are taken from the cases' own
  documented rationale and labelled so; the conflicts block is left empty for the author. B30 disclosures are filled
  in META; showing them on a disclosure slide is template work for the next deck build.
- **The reverse-DCF case gate moves into phase 2** (it is rule 1.3 of ANALYSE.md and its test sits in the same test
  file as the audit test).
- **Banks:** the FCFF template does not apply (04 R35); a bank template is listed as future work, not built.

## 2026-10-22 – Phase 4: the monthly routine

- **A scheduled Claude task, not a Windows task:** step 4 (new rankings, reports, errors) needs web research and
  judgement, which a script cannot do. The numeric steps are commands (`oq book monthly`, `audit.py`, `case_gate.py`)
  so the task only orchestrates and writes. It runs on the 2nd of the month at 09:00 local time (the 1st can be a
  holiday; the previous month's data is complete by then) and only while the desktop app is open – a missed month
  shows as a missing `monthly/YYYY-MM.md`.
- **Proposals, not changes:** the task may edit `ANALYSE.md` only on a local branch `monthly-YYYY-MM`; it never
  pushes, never opens a PR and never writes to the judgement log or the research book.
- **Recorded heads:** `oq book monthly` appends the log's head hash to `judgements-heads.txt`; a later check fails if
  any recorded head no longer matches its row – this catches a log rewritten as a fresh, internally valid chain.
- **Calibration on a common date:** returns come from the adjusted series; the quoted series is used only when it
  has the same date (it is recorded on request and lagged by three sessions on 22 Oct, which put SATS at +8.2 % instead
  of +5.8 % in the first run).

## 2026-11-02 – Report generator, phase 1: the structure of a full broker report

- **Reference document:** DNB Markets' 45-page update note on SATS (7 March 2025, Q1 and CMD preview). It is read for
  structure and method only; no sentence is reproduced, and the private copy stays outside the repository
  (`docs/rapport/struktur.md`).
- **The eleven-section template (phase 2) follows the brief, not the note's page order:** the note is a pre-results
  update, so its proportions (half the pages on self-collected data) tell us what to prompt a case author for, while the
  section list of the brief tells us what every report must contain. The data map in `struktur.md` section 5 marks each
  input Have / Collect / Missing; "Missing" prints as *not available* in the report, never as an estimate.
- **Report language English, conversation Norwegian** – the repository's existing convention; the Norwegian file names
  (`docs/rapport/`) are the brief's.
- **Rendering: HTML with print CSS, printed to PDF by headless Chrome (or Edge) – not PowerPoint and not reportlab.**
  A 25-40-page document with dense tables, footers on every exhibit and running headers is a paged document, not a deck;
  python-pptx would need PowerPoint to export a PDF, and reportlab is not installed here. HTML keeps the content testable
  on Linux CI (the test asserts on the HTML – sections, sources, EST marks, "not available" cells) while the PDF step runs
  wherever a Chromium binary exists (locally, and on GitHub's Ubuntu runners). Charts are matplotlib SVG, embedded inline
  so the HTML is one self-contained file.
- **Previous estimates must be stored to show estimate revisions.** Every report build writes the estimate table to
  `reports/<ticker>/estimates_<date>.json`; the next build diffs against the latest earlier file. The first report of a
  company shows "first report – no previous estimates".
- **Quarterly data is a new block in the data module** (`QUARTERS`: revenue, EBITDA before and after the lease
  adjustment, EBIT, net profit, EPS and the segment lines per quarter, plus the operating KPIs). The annual model is not
  changed; the quarter preview splits the annual forecast with the seasonality of the last two years and labels the
  result EST.

## 2026-11-02 – Report generator, phase 2: the template

- **One builder, eleven sections, in `deck_builder/`** (`build_report.py` + `report/`), next to the deck builder because it
  reads the same `model_map.json`, `deck_data.ModelData` and case modules. The deck is unchanged.
- **The gate is part of the builder, not a separate step:** `rb_gate.evaluate` runs the Checks sheet, `verify_dcf.py`
  (parsed), the audit, the case gate and `stress_test.py` before a single section is rendered, and the result is printed
  in the disclosures. `stress_test.py` now writes `stress_<case>.json` (the report's stress table reads it) – a
  twelve-line addition, no change to what it tests. `--skip-gate` exists for CI and layout work and is visible on the page.
- **Section 4 (quarter preview) splits the annual model, it does not forecast quarters.** Our quarter = the full-year
  forecast × the average share of that quarter in the last full years, labelled EST and explained in the exhibit note.
  A separate quarterly model would double the driver set for little gain; the honest reading is "run-rate against the
  annual estimate".
- **Consensus:** Yahoo's revenue and EPS means (annual and current quarter) are the only consensus shown; EBITDA, EBIT,
  DPS and segment consensus print *not available* with the name of the source the sell side uses.
- **Own-history multiples instead of a forward P/E history:** trailing P/E and EV/EBITDA after leases at year-end prices
  from the company's own numbers, plus today's price on our first forecast year, labelled as such. A consensus-based
  forward history needs Bloomberg and is listed under what we do not know.
- **Peer groups** come from `PEER_GROUPS` in the data module (name → peer names from `PEERS`); the implied value per
  share by group uses min / median / max of the group's NTM multiple on the model's metric for the Comps year.
- **The fictional Example Company carries the template test** (`example_deck.py`, `QUARTERS`, `PEER_GROUPS`, `META` in
  `example_data.py`): every optional block filled with invented, labelled data, so CI exercises every code path without a
  real company; SATS is filled in phase 3.
- **Outputs:** `examples/<TICKER>/report/` holds the PDF, `prices.json`, `estimates_<date>.json`, `gate.json`; the HTML
  is git-ignored (regenerated). Private cases pass `--out-dir` to an ignored folder.

## 2026-11-02 – Report generator, phase 3: SATS after the Q3 2026 report

- **Second edition of the SATS case, two drivers touched.** Norway price/mix 2026E 7.5 % (5.5 %) and fixed-cost inflation
  2026E 1.0 % (1.5 %), both to the nine-month run-rate of the Q3 report; nothing else in the forecast, the scenarios, the
  WACC or the terminal value changes. The lower 2026 cost base carries through the forecast (final-year EBIT margin 15.9 %
  against 15.1 %), which is what a fixed cost base does; the target moves from 54 to 58 and the rating stays BUY.
- **Price = last close before the model date (30 Oct 2026), not an intraday quote;** `fetch_prices` drops today's row.
- **Consensus from the company's own page.** SATS publishes a Modular Finance consensus (revenue, EBITDA, EBITDA before
  IFRS 16, net profit, members; seven contributors). It is public, so it is used for the annual and Q4 2026E lines; EPS
  comes from Yahoo (five analysts) because the company page has none. Both sources are named in the exhibit.
- **The quarterly store is eight quarters deep** (Q4 2024–Q3 2026), from the comparative columns of the four last
  reports, with country revenue, country EBITDA before IFRS 16, clubs, members and ARPM. Older quarters are a collection task.
- **Shareholders not collected:** the company page builds its table in the browser and the annual-report list was not
  retrieved; the report says so instead of copying a third-party snapshot of unknown date.
- **Page count:** the SATS report is 25 pages with the content the brief lists, at a type size readers of broker research
  are used to (10pt body). The 25–40 range of the brief assumes the self-collected pages (price tracker, multi-year KPI
  series, city competition) that the DNB note has and this edition does not; they are listed in the comparison document
  as the next edition's work, not padded.
- **The research-book row stays the author's.** The build writes a proposed row to the private case folder
  (`~/osloquant-home/cases/proposals/`) and never to `judgements.jsonl`.

## 2026-11-02 – Report generator, phase 4: scaling

- **One data module and one narrative dict per company; the template does not change per company.** What changes per
  sector is the model (`docs/rapport/skalering.md` section 2): consumer/retail/services run today; salmon and oil service
  need driver blocks (price deck, cost per kg, backlog, day rates) and sector valuation exhibits; banks need a model that
  does not exist in the toolkit. The checklists in section 3 are the collection work per sector.
- **Short histories:** a company with three audited years (an IPO prospectus) prints three-year tables and charts;
  `_hist_years()` takes the years with revenue data instead of the workbook's seven columns.
- **The private case stays out of the repository.** Its report is built into the ignored `OUTLET/` folder with the same
  command; the scaling note describes what the run showed without its figures.
- **Candidates in order:** Europris, Kid, Mowi – the first two reuse the retail pattern as it is; Mowi is the first salmon
  case and therefore a template extension.

## 2026-11-02 – Report generator, phase 5: the dashboard reads the reports

- **`build_report.py` publishes to the oslo-quant home** (`~/osloquant-home/cases/reports_pdf/<TICKER>/`: the PDF, the
  estimates snapshot and a `meta_<date>.json` with kind, title, pages and the gate result) unless `--no-publish`. The
  dashboard lists them on the stock page, shows the latest estimates against the previous edition and raises a decision
  item when a report's target differs from the research-book view. The toolkit never writes to the research book or the
  judgement log: a report is an input to a decision, not the decision.

## 2026-11-03 – Elkem: the first case outside consumer (examples/ELKEM)

- **The company in the brief no longer exists.** The brief named Silicones, Silicon Products and Carbon Solutions and Bluestar
  as owner. Elkem transferred the majority of Silicones to Bluestar on 30 April 2026 against the redemption of Bluestar's
  52.9 % stake, reclassified Elkem Iceland and the retained silicones plants as held for sale, raised NOK 1.8bn of equity and
  reports Silicon, Foundry Alloys and Carbon from Q3 2026. The case is built on the company as it is; the brief's questions
  (segments, cycle, cost, China/Bluestar, capital allocation) are answered for the new perimeter in `data/FORSTAAELSE.md`.
- **One year of history, on purpose.** Only 2025 exists restated on the current perimeter (Q3 2026 report). The workbook runs
  with `HIST_START = 6`; the 2021-2025 division series from the Capital Markets Update is kept in `DIVISION_HISTORY` and used
  in the report and in the through-cycle test (audit A8). Mixing the old structure's seven years (NOK 46bn of revenue in 2022)
  with the new 15bn perimeter would have made every growth rate and ratio wrong.
- **Segments = external revenue per division** (Silicon 8 945 + "Other" 403, Foundry Alloys 2 642, Carbon 2 976), so that the
  three segments sum to group revenue; division totals incl. internal sales (9 452 / 4 181 / 3 272) are quoted where the
  company's own margins are discussed. Volume = the division's sales volume in tonnes.
- **Cost per tonne, not cost per krone of revenue.** Raw materials and energy are built as unit cost × volume with input inflation
  (`_unit_cost_build()`), and the workbook receives the derived COGS share per year (47.5 % in 2026E falling to 45 % by 2028E as
  prices recover, rising again from 2031E with the power step). This is what makes a price recovery drop through to EBITDA; a
  fixed percentage would have hidden the operating leverage. Growth capex through sales-to-capital is switched off (s2c = 50):
  price-led revenue needs no capital and all capex sits in maintenance capex (~100 % of D&A plus Rana).
- **Base case below the company's target.** Silicon prices +10 % (2027E) and +5 % (2028E) from the trough, volumes flat to +2 %,
  Foundry Alloys and Carbon at 22 % and ~27 % margins: group EBITDA 1.9bn (13 %) in 2026E, 2.6bn (17 %) in 2027E, 3.0bn (18 %)
  in 2028E, fading to 17 % by 2033E. The >20 % target is the bull case. The bear case holds prices at the 2026 trough for eight
  years with higher power costs (probability 30 %, bull 25 % – a cyclical with a fat downside tail).
- **Non-operating assets at the company's own figures.** Held-for-sale net assets NOK 3 423m (Iceland ~1.3bn at an estimated
  fair value equal to book with a 0-3.0bn range; Roussillon 1.7bn) and 1.3 million EU ETS allowances at NOK 1 200m (zero book
  value) enter the EV bridge: NOK 13 a share, shown separately and removed in the what-if runs. The reader must be able to see
  the value with and without them.
- **Result:** DCF NOK 47.0 (WACC 8.1 %, terminal growth 2 %, RONIC 10 %), target NOK 48, BUY against a price of 30.92; the price
  implies a final-year EBIT adj. margin of 7.4 % against our 10.6 % and the 10.7 % of the trough year 2025; terminal growth is not
  solvable as a single driver (the value-driver terminal value cannot bring the DCF down to the price), which the report states.
- **Template changes made for this case, all backwards compatible:** (1) `Inputs 7 / eq_issue` – equity raised after the last
  actual year-end reduces net debt and adds to book equity in the first forecast year, with a matching cash-flow row (`cf_issue`);
  without it the 2026E leverage breached the base-case kill check; (2) the WACC peer-beta table sizes itself to `len(PEERS)` (it
  was fixed at eight rows and twelve peers overwrote the median row – Python and Excel WACC differed); (3) the terminal-growth
  solver accepts −15 % and the gate accepts an explicitly unsolvable driver; (4) `loc_g` returns 0 when the previous average is
  blank (one-year histories); (5) generic labels in the report: `QUARTERS['kpis']`, `seg_ebitda_label`, `seg_volume_label`,
  `MARKET['loc_label'/'rpu_label']`, `competition[...]['headers']` – the old fitness texts remain the defaults.
- **Not in the workbook, by design and stated as such:** segment-level costs and a segment SOTP (`sotp_runs.py` is a location
  engine); the division economics live in the deep dives and the SOTP is a table with EST multiples. Listed as the first items to
  build before the next industrial case (`examples/ELKEM/LÆRDOM.md`).
- **Consensus:** Elkem publishes none; Yahoo revenue (5-6 analysts) and EPS (3) are used and named; EBITDA/EBIT/DPS and the
  quarter are "not available". Price series: paid indices are not used; dated public points (SunSirs, Mysteel, Ferroglobe filings,
  Argus as quoted) with a note that they are points, not a series.
- **Prices from the oslo-quant store, not Yahoo directly** (`prices.json` written from the store's adjusted closes and its OSEBX
  series), as the brief asked; the Yahoo symbol stays in `MARKET` for the refresh path.
- **The research-book row stays Oscar's.** The build writes a proposal to `~/osloquant-home/cases/proposals/`; ELK is added to the
  dashboard watchlist with the three things to watch (Silicon margin, EU review, leverage).

## 2026-11-03 – The case factory: a new company starts from the statements the dashboard already holds

`model_builder/new_case.py CODE --name --sector` reads `~/osloquant-home/cases/<CODE>.statements.json` (every annual and
quarterly line Yahoo Finance reports, exported by `oq case export` in oslo-quant) and writes four files: the data module
with the history filled in, the report narrative with every key present and empty, and `KILDER.md` / `FORSTAAELSE.md`
with the sector checklist from `docs/rapport/skalering.md` pasted in as questions. Three rules decided how far it goes:

- **It invents nothing.** Where Yahoo does not split what the workbook splits (personnel vs other opex, leases, inventories
  vs receivables, current vs non-current debt) the figure sits on one line and the line says so; the financing line of the
  cash flow is a named PLUG that ties it to the balance sheet; year-end DPS is marked DERIVED. Yahoo's totals are kept, so
  the balance sheet balances and the workbook builds at once.
- **The drivers are the fictional Example Company's, and say so.** `BASE`, `SCENARIO_ADJ`, `TERMINAL`, `WACC_INPUTS` and
  `COST_CAPITAL` are imported from `example_data` and marked TEMPLATE; the kill list has the five usual criteria with no
  thresholds; peers, consensus, variant and stories are empty.
- **A scaffold cannot become a report.** The module carries `SCAFFOLD = True`; `rb_gate.scaffold_block` makes the build
  gate fail on it, so the first report of a new company is only built after every TODO/PLUG/TEMPLATE has been replaced
  and the flag removed. The workbook, by contrast, builds immediately, so the history can be read in Excel on day one.

Tested on a fictional export (`tests/fixtures/XSC.statements.json`): the module imports beside the template, balances,
and `build_model.py` builds a workbook from it. Dekning 2026-11-03, part 3 (the dashboard side is oslo-quant D38-D40).

## 2026-11-05 – Base rates in the report (the night of the head of analysis, oslo-quant D47)

An estimate is an inside view; the outside view asks how often companies have done it (Kahneman and Lovallo 1993;
Mauboussin, Callahan and Majd, *The Base Rate Book*, Credit Suisse 2016). `deck_builder/report/rb_baserate.py` looks
the model's revenue growth a year over the first three estimate years up in the book's distribution of three-year
sales growth (Exhibit 2, p. 22: the top 1,000 global companies 1950–2015, real 2015 dollars, 53,266 observations),
after deflating the nominal forecast by 2 % (Norges Bank's target, EST) – the book warns that its figures are real
(p. 26). The table is `deck_builder/report/base_rates.yaml`, transcribed with source and page; the book's size-class
column for $325–700m is not used (its shares are divided by the wrong total). The report prints the share of
companies that grew at least as fast in "What we do not know", with the EBITDA margin path beside the book's
persistence figure (r = 0.79 over three years, p. 59; the book has no distribution of margin changes). Below 20 %
the exhibit says the case must explain why, and the build gate marks the line `[flag]` – a flag, never a failure:
the case may be the exception, and the report is where it says so. SATS (2 Nov estimates): +5.7 % a year, real
+3.6 %, 59 % of companies did at least as much – no flag. The dashboard runs the same check against the Oslo Børs
store as a second reference class (oslo-quant D47).

## 2026-11-27 – Elkem second edition: the first edition rebuilt after review, and five template changes so it cannot happen again

Three reviews of the first Elkem edition (sell-side, corporate finance, facts since 3 Nov; private working files) found three fatal errors – 2026E
contradicted the nine months already reported, the forecast balance sheet still held Silicones, the scenarios moved costs with revenue – plus a
what-if file carried over from SATS and a kill criterion breached before publication. The advisor's decisions were implemented on branch
`case-elkem-2`; where a reviewer and the source disagreed the source was used (examples/ELKEM/LÆRDOM.md §4).

- **Result.** Price NOK 31.32 (27 Nov 2026 close), DCF NOK 47.0 → **25.8**, target 48 → **28**, BUY → **SELL** (expected total return −11 %
  against Ke 10.1 %). The bridge is a model run per change (verify_dcf.py replica, cumulative, reconciling to the Excel DCF): leases +2.8, 2026E as
  9M + Q4E +3.9, costs per tonne −1.0, Silicon price −1.3, Silicon volume −3.8, unit costs −2.5, FA/Carbon −0.8, D&A/capex/NWC −1.9, CO2
  compensation 50 % after 2030 −7.6, WACC 8.5 % −2.7, non-operating items −6.8, dates/market +0.5 (price 27 Nov). Scenarios 5.7 / 25.8 / 50.7 (30/45/25 %).
- **The case gate.** At the 26 Nov close (30.20) the case gate failed: the final-year margin gap to the market was 0.94pp (rule ≥ 1pp). Nothing in
  the model was changed for it. The session was interrupted and finished on Sun 29 Nov; the report (model date 29 Nov) uses the last close,
  27 Nov (31.32), by the same convention as the first edition, and the gate PASSED (margin gap −1.2pp, DCF −18 % vs price; verify, audit, what-if check C3 and stress all ok – gate.json, 29 Nov 2026). The margin variant is thin either way and the report says so: the view that remains is about the discount rate, the balance sheet and
  the CO2 compensation after 2030.
- **Template changes, all backwards compatible (zero/one defaults; SATS and the example rebuilt with identical DCF and target: 54.42/58 and
  139.11/146):** (1) Inputs 7 first-forecast-year items – `netfin_fc1`, `special_fc1`, `eq_other_fc1`, `other_cf_fc1`, `ncl_chg_fc1` – with
  other non-current assets absorbing the balance and the cash flow showing the outside-FCFF cash under acquisitions/disposals; (2) COGS basis 2:
  cost per unit per segment (last actual COGS split by `ENGINE['cogs_split']`) × volume with a unit-cost inflation driver, and a `grant` driver row
  credited to COGS; (3) `SCENARIO_PATHS` – Drivers section G with per-year bear/bull paths that replace the base path for any driver (applied before
  the fix_real branch); (4) `WACC_INPUTS['beta_peers']` – a subset of peers for the beta median, the others shown as excl.; (5) a 7th element on
  KILL rows with a dated latest observation; `MARKET['w_dcf']`; deep-dive exhibits marked `wide`; `valuation_exhibits` in the report; the quarter
  preview = full year less the reported quarters when the case has a `YTD` block.
- **Process checks (the three fatal errors as checks):** audit C1 (first forecast year vs year to date), C2 (forecast equity vs the last reported
  equity), C4 (kill criteria breached at publication, or a 0 that is probably missing) – FLAG when wrong, WARN when the input is missing and the
  balance sheet is inside the first forecast year (SATS now shows two WARNs: it has no YTD block and no `equity_q`), N/A otherwise; and gate item
  C3 – the what-if file carries `_meta.case`; a file from another case, or a run the text cites (`whatif_cited`) that is missing, fails the gate;
  runs that change nothing are flagged. `whatif_runs.py` reads `WHATIF_RUNS` from the data module (a small operation language) and keeps the
  built-in SATS list otherwise. `stress_test.py` #4 uses `META['margin_hist_ebit_adj']` when the workbook has fewer than three history years.
  Tests: `tests/test_review_checks.py` (7), the audit test now expects 33 checks.
- **Judgement calls left to Oscar** (andre_utgave.md): the held-for-sale haircut, the CO2 compensation after 2030, the kill thresholds, whether to
  log a new view. Nothing was written to the judgement log or the research book; the build was run with `--no-publish`.

## 2026-11-27 – Europris: two segments with opposite economics (examples/EPR)

- **The case question decides the structure.** At NOK 84.60 the market pays ~10x Norway's EBIT and nothing for ÖoB, so the report answers in
  that order: what Norway is worth, what ÖoB is worth in each outcome, what the price implies – with a sum of the parts (Norway estate /
  Norway openings / pure play / ÖoB / net debt) per scenario that adds up to the DCF.
- **A segment build drives the workbook.** The workbook has one COGS share and one cost base; `europris_data._build()` models Norway and ÖoB
  separately (revenue, gross margin, opex, rent, D&A, capex, cash tax) and hands the workbook the group drivers they imply (price/mix per segment,
  COGS from the mix, variable cost shares and rent inflation solved). A Python copy of the Model sheet checks that the workbook reproduces the build;
  the same build values the parts and the bear/bull story runs. Segments: A = Europris chain, B = ÖoB, C = Norway's pure plays (A + C = the company's
  segment Norway). The perimeter breaks in 2024 (ÖoB 20 % associate from June 2018, settled in shares on 13 Dec 2019, consolidated from 2 May 2024).
- **Base case deliberately below the company's targets:** Norway like-for-like 2.5 % (market growth, not 'above market'), three net openings a year
  (delivered 2024-26) instead of five, opex growing with 4 % wages, gross margin back to the 2020-2025 mean after the 2027 FX tailwind; ÖoB on the
  remodelling arithmetic (+12.5 % sales, +2.5pp gross margin) with costs rising with Swedish wages and CPI, which lands at ~1 % EBIT from 2029 – not
  the ~3 % of the advisor's framing (that needs costs flat in real terms; 2026 showed opex +6 % in SEK). Flagged for Oscar.
- **Elkem-review lessons applied:** 2026E = 9M reported + an explicit Q4E (same Q4 in model, text and preview); the net-debt roll from 30 Sep 2026 is
  shown as a bridge, and the Q4 cash flow the stub misses is in the EV bridge (EST, NOK 628m; a what-if removes it); the what-if file is written for
  this case (`whatif_europris.py`); kill criteria are dated and exported (`KILL_TEXT`); historical multiples on each year's own share count.
- **Result:** DCF NOK 100.1 (WACC 7.8 %, g 2 %, RONIC 12 %), peer value 106.5, target NOK 107, BUY by the house rule (expected total return 30 % vs
  Ke 8.2 %); bear / base / bull 60 / 100 / 140 (25 / 55 / 20 %). The price implies a WACC of 8.9 % or ~1.6 % Norway like-for-like. Gate passed;
  36 pages. The rating rests on the discount rate: WACC +1pp still BUY (NOK 85), 10 % HOLD.
- **Template changes, minimal and backwards compatible:** (1) `rb_sections.quarter_preview`: opt-in `QUARTERS['q4_residual']` (Q4 = year less
  reported Q1-Q3) and `QUARTERS['preview_lines']`; (2) `mb_inputs`/`mb_model`: segment growth rows return blank instead of #DIV/0! when the
  previous year is zero (segments that start later). SATS and the example are unchanged; tests green.
- **Not in the template yet (examples/EPR/LÆRDOM.md):** segment EBITDA rows, a 'cash flow after the balance-sheet date' input, scenario adjustments
  per segment with an exit-cost line, a data-driven what-if runner, Comps sized to the peer list, line-wrapping key-value tables.

## 2026-11-29 – Europris after the committee review: the case gate refuses the reviewed edition

- **Review (`review_1_redteam.md`, 0 fatal, 9 major, 17 minor) implemented, with the advisor's decisions:** beta from the four Nordic peers regressed on
  their home indices (median Blume-unlevered 0.855; Europris's own 0.62/0.42 shown, international discounters as memo), rf spot 4.165 % with the
  3-month average 4.46 % as a sensitivity, size premium 0 % per ANALYSE.md 1.2 with the 0.75 %/1.0 % flips shown, RONIC 10 %, peer value on EV/EBIT +
  forward P/E × 2027E on the Nordic set (Clas Ohlson's EV rebuilt with leases), like-for-like/gross-margin/opex what-ifs on the segment build, the
  scenario switch from 2027E solved to the story runs (one bear and one bull target), ÖoB's own opex growth (+5.6 % in SEK), new ÖoB kill lines,
  weighted-average EPS in the history, the stock's own trading multiples and the DCF over the WACC choices in the valuation summary, facts and citations.
- **Result:** WACC 7.81 % → 8.35 %, DCF 100.1 → 88.9, peer value 106.5 → 98.0, target 107 → 96 (a marginal BUY on the target rule); bear/bull 53/124.
- **The case gate fails and the report is not built:** DCF +5.1 % from the price; final-year margin +0.39pp and growth +0.20pp from what the price
  implies (rule: ≥ 10 % and ≥ 1pp). No threshold or assumption was changed to pass it; the decision is the author's (case.md). The committed first-build
  PDF (27 Nov) stays in the repository as the superseded first build.
- **Template changes in this pass (opt-in, SATS/Elkem outputs unchanged):** `ENGINE['scenario_from_year2']` (mb_inputs), `MARKET['peer_year_by']` (mb_val
  Comps and the report's peer ranges), `report['valuation_extra_rows']`, `MARKET['beta_blume_column']`, `[text](url)` links in `md()`, `EQR_PREV_ESTIMATES`;
  and one generic fix: Excel's locale decimal comma in the variant 'in numbers' line.

## 2026-11-29 – Borr Drilling: the first oil-service case and the first USD case (examples/BORR)

- **The case question decides the structure.** Borr's equity (~USD 1.3bn) sits under ~USD 2.3bn of net debt at 7.4x LTM EBITDA, so the report
  answers in order: (a) what the fleet earns in 2027-28 rig by rig (the fleet status report of 18 Nov 2026, an EST rate per contract with its
  evidence, open days at a stated utilisation and deck), (b) whether that services the debt (cash break-even day rate in three steps, the debt
  schedule instrument by instrument, the covenants as they are tested – the leverage test is springing, interest cover binds), (c) what the rigs
  are worth on dated transactions (NAV per anchor; broker values not available), (d) what the price implies (USD ~125m per rig, open-day rates
  ~USD 5k above our deck). Page 1 carries the leverage arithmetic (±10 % on EV = ±27 % on the equity).
- **Judgement calls, all flagged for Oscar:** 2027E = the guidance ("broadly in line with 2026", USD 290m) because the evidence-based build was
  ~USD 21m above it; opex USD 75k per working rig-day (reported opex, not management's 55-60k); a finite-life run-off at 35 years as the primary
  terminal value (RONIC = WACC; replacement at the last newbuild price as the cross-check); WACC 10.6 % with a 1 % specific premium (flip shown);
  the Prospector 5 claim at an expected USD 165.5m (EST); scenario probabilities 25/50/25.
- **Result:** DCF USD 3.08 (WACC 10.6 %, run-off), peer value USD ~0.3 (median EV/EBITDA 7.9x on trough EBITDA), target USD 2.5, SELL by the
  house rule (expected return -40 % vs Ke 12.6 %); bear / base / bull DCF 0 / 3.08 / 10.31; NAV 0 at the 2026 fleet deals, 2.25 at book, 7.21 at
  newbuild parity. Robust to the discount rate (WACC -1pp still SELL); the open-day rate decides it (+10 % gives ~6). The probability-weighted
  DCF (~4.1) is close to the price: the market prices the bull tail. At the 2023-25 mean margin (stress #4) the DCF is ~5.0 (HOLD) – the bull side.
- **Template changes, minimal, generic and backwards compatible (SATS, EPR and the example unchanged; tests green):** (1) `mb_core.put()`/`band()`
  write labels in `MARKET['currency']` (one parameter instead of ~400 edits); (2) `rb_core.last_pass()` does the same for the report, with
  `[[NOK]]` for real kroner and an opt-in `report['relabel']` list; (3) `ENGINE['tax_base']='ebit'` (tax on operating profit, no interest tax
  shield in the net-debt roll; `mb_model`, `mb_fin`); (4) `ENGINE['scen_from']` (scenario switch from the second forecast year; `mb_inputs`);
  (5) `DCF!dcf_ps`, the sensitivity formula and verify_dcf floor the equity at zero (limited liability); (6) `BASE['special']` fills the forecast
  special-item cells; (7) `MARKET['round_to']`, `MARKET['norm_tax']`, `WACC_INPUTS['rf_label'/'rf_note'/'erp_note']`; (8) `audit.py` converts
  the equity value to NOK at `META['fx']['nok_per_unit']` before the size-premium table; (9) `verify_dcf.py` handles segments without volume or
  locations, and the Checks row 'Utilisation … (location mode)' returns 0 instead of #DIV/0! for such segments (`mb_out`), so the stress test's
  location-mode switch does not error; (10) `rb_core.PX_DEC` / `MARKET['px_decimals']` for per-share decimals in the report (front page, scenario
  values, the sensitivity heat maps and the implied-multiples grid in `rb_sections`).
- **Not in the template yet (examples/BORR/LÆRDOM.md):** a debt and covenant sheet, a finite-life terminal method, NAV as an optional leg, tax as a
  share of revenue, automatic labels for cases without leases or locations, the what-if runs as data.

## 2026-11-29 – Norwegian Air Shuttle: the first airline, a deal fork and a gate that says no (examples/NAS)

- **The case question decides the structure:** what the group earns on a normal year once the one-offs are stripped (underlying EBIT 6.1 % / 6.5 % /
  5.5 % for 2024 / 2025 / LTM; the undisclosed delay compensation shown as a DERIVED upper bound), what NLTG adds per share, what fuel does to 2027,
  what the price implies.
- **A unit build drives the workbook (segment mode):** Norwegian and Widerøe as ASK × revenue per ASK; fuel = ASK × burn per ASK (MAX share) × (hedged +
  unhedged jet price) × USD/NOK + a calibrated add-on per tonne; non-aircraft unit cost per ASK; the fleet cost from a fleet model (the Boeing order at
  50 % owned / 50 % sale-and-leaseback, leased 737-800s redelivered); NLTG from 2027E as revenue × EBITA margin from the company-published LTM (SGAAP).
  The workbook receives the cost lines as shares of revenue; a Python replica reproduces it to 1e-11.
- **The jet price is anchored on the dated futures curve** (NYMEX Brent and NY Harbor ULSD settlements of 27 Nov 2026 via Yahoo): Brent strip + a jet crack
  that starts at today's level (EIA Gulf Coast, 24 Nov) and moves with the ULSD futures crack to ~USD 20/bbl by 2031. Spot, curve, EIA and our paths in one exhibit.
- **One lease basis** (operating cost) stated on the valuation page; leases-as-debt is an EST cross-check (NOK 9.1 vs 13.9) – the basis is not neutral when
  rent is cheaper than the WACC; fleet financing (all owned 6.5 / all SLB 21.3) is the largest single judgement after fuel.
- **Cost of capital:** eight peers regressed weekly on their home indices (n = 260), asset beta median 0.91 (debt excl. leases); Norwegian's own beta 0.38
  (R² 1 %) shown and not used; rf 4.165 % (3-month average 4.46 % as a sensitivity); size premium 0 % by the table; WACC 8.65 %; RONIC = WACC; terminal
  airline EBIT margin 6.0 % argued against Norwegian's post-reconstruction margins and the peers' ten-year medians (collected from their annual reports).
- **Result:** DCF NOK 13.9 with the deal (1 353.7m shares), 9.5 stand-alone – the deal is worth +4.3 a share; target NOK 14, HOLD; bear / base / bull
  2.7 / 13.9 / 21.8 (30 / 50 / 20 %). **The build gate failed** on the case gate (DCF +4.9 % vs the price, no driver ≥1pp from the market's). Nothing was
  tuned; the report was built as a labelled draft with a new `--draft` flag. The stress test also reports an ERROR on one switch – revenue mode 2
  (the location engine, which this segment-mode case does not use: the utilisation check of ASK per aircraft against the historical peak) – reported, not suppressed.
- **Template changes, all opt-in and backwards compatible** (SATS, Elkem, Europris and the example unchanged; tests green): Inputs `acq_fc1`,
  `shares_issue_ye1`, `seg_entry_<s>` (from MARKET keys) with the matching Model/Output formulas; `BASE['special']` for forecast special items;
  `ENGINE['adj_from']` so the scenario switch can start in the second forecast year; `verify_dcf.py` handles a segment with no volume and one that
  enters later; `build_report.py --draft`; `rb_sections`: `QUARTERS['report_date']`, `report['growth_labels']`, `report['driver_rows']`.
- **Corrections to the research pack:** the state sold all its NAS shares on 4 Jun 2025 (NewsWeb 648311); Avinor's 2027 charges, the 2027 CO2 tax and the
  2027 PSO budget could not be verified on a primary source and are left out; the price is 13.235, not 13.31.

## 2026-11-30 – Borr Drilling after review 1: the rating anchors on the expected value

- **What the review found (examples/BORR, `review_1_redteam.md` in the analysis folder):** the history and debt terms were right (60 figures
  checked); the rating construction was not. The first build (29 Nov: SELL, TP USD 2.5) anchored on the base-case DCF and used all eight drillers'
  trailing EV/EBITDA on trough 2026E EBITDA (USD 0.30 a share) – the house rule rates on the *expected* return, and ANALYSE.md §3 values drilling on
  probability-weighted scenarios.
- **Decisions (advisor):** target = 70 % probability-weighted DCF + 30 % peer value, rolled at Ke; the bear valued as an option (Merton, EST) with 0
  as the floor, the bull diluted (converts if-converted, options by the treasury method); scenarios symmetric on the levers (open-day rates ±10 %,
  utilisation ±5pp); opex per working rig-day reconciled from the filings (73.7k, 9M 2026 incl. amortised mobilisation, ex the Odin preparation); no
  debt tax shield in the WACC (interest shields no tax) and no specific premium (the risk sits in the bear weight – 1 % is a what-if); the WACC grid
  re-values the run-off; kill criteria not breached by our own base.
- **Rejected with reason:** the peer leg on 2028E EBITDA as the main basis – the peers' trailing multiples sit on their own trough EBITDA, so applying
  them to Borr's recovered 2028E counts the recovery twice, and no forward peer consensus is public. The leg is the four jack-up contractors' trailing
  median on Borr's trailing (LTM) EBITDA; the 2028E variant is shown with its bias. Capex 2027 stays at 100 (the guided ~90 excludes reactivation).
- **Result:** base DCF USD 3.26, probability-weighted 3.83, Merton base 3.23, peer leg 3.85, TP USD 4.3 (+3 %), SELL by the rule – marginal (the SELL
  line is Ke − 5pp = +7.0 %; a HOLD needs 4.46: ~0.8k/day lower opex or ~0.7 % higher open-day rates). Gate passed; first-build estimates kept so the
  revisions section shows 29 → 30 Nov.
- **Template changes (opt-in, backwards compatible):** `MARKET['pw_uplift']` / `['peer_ext']` add Inputs cells for the DCF leg (base + uplift) and an
  external peer leg (`mb_inputs`, `mb_model`); `WACC_INPUTS['tax_shield']=0` (`mb_model`, `verify_dcf`); the report reads `SCENARIO_VALUES` (the case's
  story runs) and the target legs (`rb_data`, `rb_sections`: `tp_leg_labels`, `valuation_ranges`, `football`); CSS keeps an h2 with its first lines.

## 2026-11-30 – Norwegian after the red-team review: NLTG at its own margin, a lease-consistent cost of capital, an earned terminal margin

The review (2 fatal, 8 major, 13 minor; 38 company figures checked, one mismatch – October RASK +2.7 %, not 2.4 %) was verified point by point; the
advisor's decisions were implemented:
- **NLTG at its LTM margin held flat (4.5 %)**; the company's +2pp is the bull case; the Middle East hit and integration costs have no company figure
  ("not available", what-ifs). The valuation shows side by side: our NLTG value (NOK 7.4bn, 10.1x LTM EBITA), the price paid (6.2bn, 8.4x), the
  tour operators (TUI/Jet2/On the Beach forward P/E median 7.8x → ~3.5bn) and the deal-neutral value per share (6.2). The deal adds +2.9 a share, of
  which +2.0 is the transfer from issuing shares above our stand-alone value.
- **Leases:** the base stays on the template's operating basis, but the WACC uses a beta for Norwegian's own lease intensity (peers unlevered incl.
  leases, relevered for lease liabilities of 0.99x equity): 9.70 % (8.65 % before). The capitalised valuation (cohort roll-forward, NLTG's book acquired
  once) replaces the first edition's `_ifrs16_check` and is the cross-check (5.1). Owned vs leased: 4.7 / 5.5 capitalised (narrow), 1.6 / 12.6 on the
  operating basis (the artefact of discounting debt-like rent at the WACC – explained in the report). One economic life for owned aircraft (25 years,
  15 % residual); the SLB half of the 2032-33 replacements now pays rent.
- **Terminal margin earned, not forced:** the 2031-33 convergence is removed; fuel passes through in full with a one-year lag (bear 80 %, bull 75 % of
  falls); one long-run real unit-revenue drift is set on the base to the central 5.5 % (the clean 2024-LTM record) and held fixed everywhere.
- **EPS:** the planned bond's carry (EST coupon 6.5 %) and NLTG's IFRS 16 front-loading are on the special-items line from 2027E (2027E EPS 1.03).
- **Result:** DCF 7.1 with the deal (13.9 before), 4.2 stand-alone (9.5), target 8 (8.0 unrounded; SELL line 13.8), **SELL**; probability-weighted
  7.6 (bear floored at zero) also SELL. Bridge in case.md.
- **Template changes (opt-in / generic):** `mb_out.py` utilisation check wrapped in IFERROR (identical to the Borr branch's line, so the two merge);
  `rb_sections`: optional `report['cap_rows']` for the page-1 capital structure.
- **Gate (30 Nov build):** Checks OK (4 warnings), verify_dcf Python = Excel (7.125; 2 round trips, 2 drivers not solvable), audit no FAIL/FLAG,
  stress test no ERROR – **case gate FAILED**: the reverse DCF's revenue-growth driver is outside Sensitivity table 5's range (the price would need more
  growth than the grid covers), and `case_gate.py` requires both margin and growth. The margin IS solved (implied 5.0 % vs ours 3.5 % EBIT adj.,
  +1.5pp) and the DCF is 46 % below the price, so the substance of the gate is met; the gate code was not changed. Report built as a labelled draft.
  Two script fixes for an unsolvable driver: `verify_dcf.py` prints it as not solvable (as it already did for terminal growth), `stress_test.py` skips
  its round trip instead of crashing.
- **Not changed:** the decimal comma in the variant table's "In numbers" text (Excel's FIXED in a Norwegian-locale Office – a template issue for every
  case); the WACC × g table (identical rows when RONIC = WACC – template).

## 2026-11-30 – Four cases on one branch (cases-2026-11-30)

The four case branches of 27–30 November were merged in the order Elkem (second edition) → Europris → Borr Drilling →
Norwegian, as merge commits so each case keeps its history. Every template switch the cases added is opt-in and
documented in the entries above; the test suite (66 tests: the three earlier cases, the review checks C1–C4 and one
file per new case) passes on the merged branch.

- **Not done.** The workbooks and reports were not rebuilt through Excel on the merged branch: the machine that held
  the work was lost before that step, and the branches were recovered from a file copy. The committed workbooks and
  reports are the ones each case built on its own branch. The Python replicas, which the tests pin, agree with them.
  The next build of any case on this branch is the check that the merged template still reproduces it in Excel.
- **Europris.** The first build's report (27 November, BUY at NOK 107) is removed from the examples: the review
  showed its rating rested on the discount rate, and the case gate refuses the reviewed edition. The reviewed draft
  takes its place, labelled as a draft.
- **Three switches for one idea, now one.** `scenario_from_year2` (Europris), `ENGINE['scen_from']` (Borr) and
  `ENGINE['adj_from']` (Norwegian) all keep the first forecast year at nine months reported plus Q4E in every
  scenario. The merge put them behind `mb_inputs.scen_from()`: `ENGINE['scen_from']` is the name to use, the other
  two are aliases so the three cases build unchanged.

## 2026-12-03 – SATS third edition: nine months booked, the balance sheet rolled from 30 September, the cost of capital by the house rules

The second edition (2 Nov 2026: price 43.95, DCF 54.4, target 58, BUY) predates the lessons of the four reviewed cases. This edition
applies them to SATS and lets the numbers land (branch `case-sats-3`).

- **Result.** Price NOK 46.45 (2 Dec 2026 close), DCF 54.4 → **63.2**, peer value 60.5, target 58 → **67**, **BUY** by the house rule
  (expected total return 48 % vs Ke 9.2 %). Bear / base / bull 12-month values 49 / 67 / 85 (DCF 41.5 / 63.2 / 85.0; 25/50/25 %). The price
  implies a 2033 EBIT margin before IFRS 16 of 12.6 % against ours 16.5 % (2026E 14.3 %, 2025 11.7 %), or a WACC of 10.6 %. Gate passed in
  full (Checks, verify_dcf Python = Excel 63.164, audit no FAIL/FLAG with C1, C2, C4 PASS, case gate, base rates, what-if C3, stress).
- **Bridge, measured** (verify_dcf replica, cumulative; `examples/SATS/data/bridge_2026-12-03.json`): valuation date +0.21; shares after
  the Oct-Nov buybacks and their cash +0.06; 2026E = 9M + Q4E with the variable cost shares re-based +2.27 (+8.24 for the 2026 drivers alone,
  −5.97 for re-basing 2027-33 – read together); Q4E cash in the EV bridge +1.23; home-index fitness betas −6.64; rf 4.71 % → 4.217 % +3.69;
  size premium 1.0 % → 0 % +7.92. Cash flows +3.8, cost of capital +5.0. At the second edition's WACC the new cash flows give 58.2.
- **2026E = 9M reported + one Q4E**, built per country (Q4 2025 × Q3 2026 local growth × the further NOK strengthening, Oct 1-Dec 2 FX) and per
  cost line; the location engine's 2026 drivers are solved in `sats_data._fit_2026()`. The 9M lease cost and owned D&A are taken on the
  company's APM basis (derived from the quarterly EBITDA/EBIT before IFRS 16) so the model, the quarter preview and the text carry the same Q4
  (revenue 1 434, EBITDA after leases 265, net profit 147). One fixed-cost inflation must fit the lease line, so the variable personnel share
  is re-based to 12.6 % of revenue for every year (11.2 % before) – a judgement listed for the author; the 11.2 % run is a what-if (69.6).
- **The balance sheet rolls from 30 Sep 2026 with no free plug:** 2026E net debt 898 = 1 065 − Q4E cash 285 + buybacks 53 (Oct-Nov) + 65
  (December, EST); equity 1 384 = 1 355 + 147 − 118. Inputs 7 carries the items one by one; the one derived line (+76.7) is the gap between
  the driver-based free cash flow and the cash reported for 9M + Q4E. The Q4E cash the stub does not value is in the EV bridge (EST, +236 less
  the Oct-Nov buybacks 53).
- **Cost of capital:** beta = median of the four listed fitness operators regressed on their home indices (5y monthly, n = 61, standard
  errors shown; Blume; unlevered ex leases) 0.88 → relevered 1.00; SATS's own 0.69 (s.e. 0.34, R² 6 %) shown, not used; rf = Norway 10y on the
  valuation date (4.217 %), 3-month mean 4.443 % as a what-if; **size premium 0 % as ANALYSE.md 1.2's table gives above NOK 5bn** – the first
  two editions' 1.0 % was not the table; it is a what-if (55.2 / TP 61 BUY; with the 3-month rf 53.5 / 60 BUY). WACC 8.55 % (9.06 %).
- **Other rules applied:** `ENGINE['scen_from'] = 1`; the what-if file is written from `WHATIF_RUNS` in the data module (27 runs; the 15 the
  text cites exist; runs that change nothing were dropped); kill criteria dated with their latest observation and none breached (KILL 7th
  element, KILL_TEXT, KILL_OBS); peer value reproduced step by step in the report; one bear and one bull value (49 / 85); page 1 states
  where we differ from consensus (near term we do not: ±1 %; the long-run margin) and that the upside is mostly earnings, ~a third discount rate.
  Historical multiples stay on each year's own year-end share count (EPS 2025 2.39 on year-end shares vs 2.35 reported on the weighted count).
- **Template changes (opt-in, backwards compatible; the other cases' workbooks unchanged, maps regenerated with keys added only):**
  (1) `MARKET['div_fc1']`, `['bb_fc1']`, `['bb_fc1_after']` – Inputs 7 items for distributions already paid in the first forecast year
  (`mb_inputs`, `mb_model`: dividends, buybacks and the first-year share count); (2) `Comps|iv_*` cells in the map (`mb_val`) and an opt-in
  `report['peer_value_table']` exhibit that rebuilds the peer value (`rb_sections`); (3) `MARKET['cons_tp_source']` for the front-page
  consensus-target label; (4) the own-history chart's last label "Now (fwd)" → "Fwd" (it ran into the last year's label).
- **Left to the author:** the size premium (house table 0 % vs the case's earlier 1.0 %), the personnel re-basing, the December buyback EST,
  whether to log a new view. Nothing was written to the research book or the judgement log; the builder published the report to the
  dashboard home (`cases/reports_pdf/SATS/`).

## 2026-12-03 – SATS third edition after the red-team review: margin capped at 15 %, EPS on weighted shares, kill lines at the bear

An independent review of the first build of the day (1 fatal, 5 major, 17 minor, 8 layout faults; 46 figures checked, 7 off) was checked
point by point and implemented with the advisor's decisions.

- **Result.** DCF 63.2 → **57.7**, target 67 → **62**, **BUY** (expected total return 37 % vs Ke 9.2 %; the BUY line is a target of ~51.4). Bear /
  base / bull 12-month values 43 / 62 / 82 (DCF 36.7 / 57.7 / 78.8); deep bear = stress #4 (2023-25 mean margins) DCF 36.1 / TP 40, SELL. The price
  implies a 2033 margin of 12.4 % (ours 15.0 %) or a WACC of 10.0 %. Gate passed in full (verify_dcf Python = Excel 57.698).
- **Bridge from the first build (measured):** margin cap −5.47 on the DCF (target 66.60 → 62.42 unrounded); EPS on weighted shares −0.17 (P/E leg
  60.49 → 59.86, DPS 1.53 → 1.49); the 12-month dividend in the roll-forward −0.17 (1.53 → 1.66); target 62. From the second edition (2 Nov): 54.4 →
  57.7 = cost of capital +4.5, cash flows −1.2 (2026 booked +3.8, the cap −5.0).
- **Terminal margin (F3, advisor):** the drivers give 16.5 % in 2033, above every listed company-operated fitness peer (Life Time 13.5 %, fitness
  median 9.4 %, lease-adjusted). The base glides from 2027E's 14.85 % to 15.0 % in 2033 through the variable other-opex share (a stated peer
  ceiling, solved by a Python copy of the engine in `sats_data._wb_forecast`); the uncapped path, 16 / 14 % glides, flat at 2026E, flat at 13.0 /
  12.5 % and fixed personnel costs at wage growth (+0.75pp a year) are what-if runs and a table on the valuation page. B19 and A4 answered.
- **EPS on the weighted-average share count (F1, advisor):** history = reported basic EPS (Hist shares = weighted averages from note 4 of the Q4
  reports; year-end counts in `SHARES_YE` for market caps); 2026E on 195.43m weighted diluted shares (EST from the 9M 196.47m), later years on the
  average of opening and closing shares. **Audit A11 still reports PASS** – not because an estimate differs: the check counts the consensus lines
  that are not available (EBIT, year 3) as "not within ±2 %". On the available lines every gap is within ±2 % (revenue +0.3 / +0.4 %, EBITDA +0.8 /
  +0.2 %, EPS +0.3 / −1.0 %). audit.py, ANALYSE.md and the gate were not changed; the policy question is listed for the author.
- **Kill lines at the bear (F2):** FY2027 EBIT adj. margin below 14.0 % and currency-adjusted ARPM growth below +2.5 % for FY2027, both judged at the
  Q4 2027 report; members per club and cash conversion kept; reported-NOK price/mix and leverage are watch lines. Our bear's 2027E margin is
  14.03 % – it sits on the 14.0 % line, not below it; the ARPM line trips (bear ~2.45 %).
- **Bear coherent (F4):** the peer leg moves with the scenario's exit-multiple de-/re-rating (`MARKET['peer_scen_derate']`), so the bear's 12-month
  value is 43 (SELL), not 49; page 1 shows the bear DCF, its total return against Ke and names stress #4 as the deep bear.
- **Facts (F8-F12, F17):** 52-week closes 46.95 / 38.60 (unadjusted), clubs 273 → 268 (net −5; the "3 openings, 6 closures" was not in the source),
  738 000 insider shares (two-thirds of the holding), rf 7 Oct 4.682 % (the second edition's 4.71 % kept in its bridge step, relabelled), opex
  "+6 % cc against revenue +7 % cc", 2027E net profit 4 % below consensus, one 2026E EBITDA-before-IFRS-16 number (1 030), the target's dividend =
  the next twelve months.
- **Rejected or not done, with reason:** F14 (drop fitness EV/EBIT) – kept the all-peer leg and printed the peer-group sensitivity (fitness 66.9,
  Nordic 56.2) instead; F20 (segment-mode stress) – reported as it comes out, not removed (stress_test.py is generic); F21 (lease-consistent beta) –
  stated as an open assumption, peers' lease intensities not collected; F19 (stale pitch deck) – labelled in the README, not rebuilt.
- **Template changes (opt-in unless noted; the other cases' workbooks and maps unchanged):** `MARKET['shares_avg_fc1']` (weighted EPS),
  `['dps_paid_fc1']` (12-month dividend), `['peer_scen_derate']` (peer leg in scenarios), VARIANT metric key `margin_gap`, `SHARES_YE` for market
  caps in the own-history exhibit, `report['owners_note']`, `MARKET['rpu_fmt']`, competition/macro `date`. Generic report fixes: `md()` renders
  *italic*; source lines lose a doubled "Source:" and full stop; raw floats in audit text rounded; the stress table explains its asterisk; range-bar,
  fan and line charts keep their labels inside; **`kv()` lets long values wrap** – the disclosures box had pushed the page wider than A4, so Chrome
  printed the whole report shrunk to fit (the reason the SATS reports were ~25 pages). At true size the report is 38 pages and the key-figures
  table moves to page 2 (as in the Europris and Norwegian reports). Other cases with long key-value rows will print at true size when rebuilt.

## 2026-12-03 – A first forecast year that is mostly reported: small template additions from a private case's update

A private case was brought up to date after its Q3 report with 2026E = nine months reported + an explicit Q4. Four things the
template could not express without a plug, and two layout faults, were fixed generically; every change is opt-in or a layout
fix, and the committed examples build unchanged (69 tests, three new in `tests/test_partly_reported_year.py`, fictional data only).

- **Rent for the first forecast year from Inputs 7** (`MARKET['lease_fc1']`, `mb_inputs`, `mb_model`, `verify_dcf.py`): in location
  mode the rent row grows last year's rent with inflation and the openings, so nine months of actual lease payments could only be
  matched by bending CPI (which also drives the fixed cost base). The first year now reads the reported year to date plus the forecast
  quarter, and later years grow from that level. Absent the key, the layout and every formula are as before.
- **C1 against last year's seasonality** (`audit.py`): with `YTD['prior']` (the same months of the last actual year, on the model's
  basis) the expected rest of the year is the year to date × (last full year / same period last year − 1) instead of a straight-line
  run-rate. A retailer whose fourth quarter is the largest flagged on the run-rate although its Q4 matched last year's pattern; without
  `prior` the check is unchanged.
- **Quarter preview from the YTD totals** (`rb_sections.quarter_preview`): a company with no quarterly history before the reported
  period (an IPO prospectus gives full years and H1 only) has no Q1–Q2 rows; when the YTD block covers exactly those months, its totals
  stand in for the rows and the previewed quarter is still the full year less what is booked.
- **SOTP from a later year** (`sotp_runs.py`, `SOTP['from_year']`): the "existing estate" step zeroed the openings of every forecast
  year, including openings already made in a year that is mostly reported; `from_year=1` keeps the first year as in the base case.
- **Layout:** the report's SOTP exhibit printed the keys of `sotp_<case>.json` (case, price, shares …) instead of its steps – it now
  shows each step, what it adds and the cumulative value; the disclosures box and the front-page rail let long values wrap. Before
  this, a table wider than the page made Chrome shrink every page of the PDF to fit, so reports built earlier are printed smaller than
  the CSS says; a rebuild prints them at their designed size and longer.
- **Excel busy** (`xl_retry.py`, called by `excel_finalize`, `stress_test`, `whatif_runs`, `sotp_runs`): on the new PC hidden Excel
  instances intermittently answer COM calls with RPC_E_CALL_REJECTED, which failed the build gate's stress test on a model that passes
  it. pywin32 has no message filter, so the script reruns itself (at most three attempts, only on exactly that error, closing the Excel
  processes the failed attempt started); any other failure passes through unchanged.

## 2026-12-03 – After the review of the same case: kill criteria in every year, seasonal borrowing, a size-premium band-edge rule

An independent review of the private case's update (above) led to these generic changes; all opt-in or backwards compatible, the
committed examples unchanged (C5 passes on all six committed workbooks), tests in `tests/test_partly_reported_year.py`.

- **Audit C5 – the base case against its own kill criteria in every forecast year.** The workbook's Checks row tests the next year
  only, so a base case that breached its own cash-conversion kill in years two and three passed the gate. C5 reads every forecast year
  of each KILL row that points at a model row; a row may carry `dict(from_year=YYYY)` as its 7th element when the criterion applies
  only from a later year. A breach is a FLAG (the gate refuses) unless `META['reasons']['C5']` explains it.
- **Seasonal borrowing** (`MARKET['seasonal_debt']`, opt-in): interest is charged on opening net debt, which for a retailer that builds
  stock in H1 and releases it at Christmas understates the year's interest. The input is the average intra-year draw above the year-end
  net debt as a share of revenue, charged at the debt rate from the second forecast year (the first has `netfin_fc1`). P&L only: FCFF
  and the DCF are unchanged.
- **SOTP rows by step** (`SOTP['rows_by_step']`): driver rows set at a given step of `sotp_runs.py`, so a cost share that depends on the
  store mix (a segment with its own margin) follows each step; the last step must leave the base case.
- **Report:** a case without year-end prices in its history (listed this year) prints one line instead of empty trailing-multiple charts;
  `report['owners']` may be a sentence explaining why the list is missing (no author instruction on the page); the segment history shows
  one row when volume and locations are the same series; the company row in the peer table is labelled as our estimate years; the
  stress-test line names the research stresses that flag by design; the Excel retry also covers DISP_E_MEMBERNOTFOUND while a hidden
  Excel is still opening the workbook.
- **House-method proposal (not code): the size premium near a band edge.** ANALYSE.md 1.2 maps the equity value to a premium in bands
  (> NOK 5bn 0 %, 2–5bn 1 %, …). Read on one day's close, a price 3 % higher can move a case across an edge and its target by 10 %+.
  Proposed rule: look the band up on the average market value since the listing (or the last three months for listed companies), and
  do not switch band on a single close; show the other band only as a flip. A liquidity premium for a recently listed, thinly traded
  share (within the 3pp cap) is a separate, stated judgement. Applied in the private case; the ANALYSE.md text is left for the author.
