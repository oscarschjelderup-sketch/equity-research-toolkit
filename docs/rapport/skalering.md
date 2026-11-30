# Scaling the report to a new company

Phase 4 of the report-generator mission (2 November 2026). What a new company needs before `build_report.py` produces a
report that passes the gate, which inputs are the same for every company and which depend on the sector, a checklist per
sector, and three candidates from the watchlist.

## 1. The inputs every company needs

| Block | File | What goes in | Source | Effort |
|---|---|---|---|---|
| History | `<co>_data.py` → `HIST`, `SEG_REV/VOL/LOC`, `YEARS` | Seven years (or as many as exist) of P&L, balance sheet, condensed cash flow and segment KPIs; costs negative; `simulate()` must balance | Annual and Q4 reports | 1 day for a first company in a sector, half a day after |
| Market data | `MARKET` | Price and date (last close), shares and dilution, net debt, cash and leases at the last balance-sheet date, 52-week range, segment names, Yahoo symbols | Latest interim report, Yahoo | 1 hour |
| Forecast drivers | `BASE`, `SCENARIO_ADJ`, `TERMINAL`, `WACC_INPUTS`, `COST_CAPITAL`, `ENGINE` | Eight years of drivers, bear/bull deltas, terminal settings, WACC inputs, fixed-cost shares and the revenue engine | The analyst, from the company's guidance and history | The judgement – 1 day |
| View | `CONSENSUS`, `CONSENSUS_Q`, `VARIANT`, `SCENARIO_STORIES`, `KILL`, `PEERS`, `PEER_GROUPS`, `META` | Public consensus (company page, Yahoo), where we differ and when we find out, scenarios as stories, five kill criteria, 6-10 peers in two groups, audit metadata and reasons | Company IR page, Yahoo, the analyst | Half a day |
| Quarterly store | `QUARTERS` | Eight quarters of group lines and segment KPIs | The last four interim reports (comparative columns) | 2 hours |
| Calendar and record | `EVENTS`, `HISTORY` | Next events with their source; earlier calls | Financial calendar (company / NewsWeb / MFN), the judgement log | 15 minutes |
| Narrative | `<co>_deck.py` → `CT["report"]` | Memo, thesis, risks, description, targets, owners, SWOT, 2-4 deep dives with exhibits, competition tables with dated rows, macro rows, revisions, data map, flips, unknowns, sources | The analyst; `example_deck.py` shows every key | 1 day |
| Build | `build_model.py` → `excel_finalize.py` → `verify_dcf.py` → `stress_test.py` → `whatif_runs.py` (→ `sotp_runs.py`) → `build_report.py --refresh-prices` | The gate must pass; the report refuses to build otherwise | Windows with Excel for the finalise/stress/what-if steps | 20 minutes of machine time |

Rules that hold for every company: every figure has a source and a date; estimates are EST; what we do not have says
*not available*; the first build stores its estimates so the second shows revisions; the judgement-log row is the author's,
the build only proposes it.

## 2. What depends on the sector

The workbook is an FCFF model with a location engine (units × volume per mature unit × price) or a segment build
(volume × price). It fits consumer, retail, services and most industrials. Three sectors need more than a data module.

| Sector | What differs | What the toolkit has | What is missing |
|---|---|---|---|
| **Salmon** (MOWI, SALM, LSG, GSF, BAKKA) | Volume = harvest tonnes by region; price = NASDAQ salmon index / contract share; cost per kg (feed, biology); the resource-rent tax (25 % effective on top of 22 %) changes the tax line and the value of Norwegian volumes; biology (mortality, ISA, lice) is the kill criterion; EV/kg is the sector multiple | `META['sector']="salmon"` triggers the tax check (`audit.py` A16, `stress_test.py` adds a +15pp tax stress); the segment build takes tonnes × price | A price deck (forward curve vs spot) as a driver with its source; cost per kg by region in the history; EV/kg and P/NAV of licences in the valuation; a biology block in the deep dives |
| **Oil service** (SUBC, AKSO, TGS, DOFG, ODL, BORR – done 29 Nov 2026) | Revenue = backlog conversion + book-to-bill; utilisation and day rates per asset class; capex cycles and fleet renewal; the oil price is the macro driver; EBITDA less maintenance capex; peers on EV/EBITDA and backlog coverage | Segment build with volume (days / vessels) × price (day rate); `META['commodity']` for the commodity check; the oil-sensitivity study in oslo-quant for the beta | Backlog and order intake as drivers with the history; a utilisation/day-rate table per asset class; a Brent deck vs forwards (audit B22-style check exists for the deck); fleet age and newbuild commitments in capital allocation |
| **Bank** (DNB, SRBNK, SB1NO, NONG) | No FCFF: net interest income, loan growth, NIM, cost/income, loan losses, CET1 and the payout constraint; valuation by justified P/B (ROE − g)/(COE − g) and dividend discount; the kill criterion is the loss ratio or CET1 headroom | Nothing in the workbook (ANALYSE.md 1.2 lists the bank template as future work); the dashboard's light cases use justified P/B | A bank data module and workbook (balance-sheet-driven P&L, capital, payout), a bank valuation sheet; the report template works once the model exists (the sections are the same, the valuation exhibits change) |
| **Consumer / retail / services** (SATS, OUTLT, EPR, KID, ORK, XXL) | Units, like-for-like, price/mix, gross margin and own brands, store economics, working capital; the template was built on it | Everything: location engine, SOTP by concept, store-economics and capital-allocation slides, two full reports | Per company: the quarterly store, a price tracker, competitor tables with visit dates |

## 3. Checklist per sector

### Consumer, retail and services
- [ ] Seven years of history from the annual reports; segment revenue, units (stores/clubs) and volume per unit per year
- [ ] Eight quarters: group lines plus revenue, segment EBITDA, units, volume and price per unit by segment
- [ ] Price tracker: list price of the comparable product each January (and the Internet Archive for the back history), with the date
- [ ] Competitor table per market: operator, format, units, price for the comparable product, binding, source, visit date
- [ ] Company targets with the source page; management; the top-20 shareholders from the annual report (dated)
- [ ] Drivers: like-for-like, price/mix, net openings, capex per unit, fixed-cost shares, working capital in % of revenue
- [ ] Kill criteria: price/mix growth, like-for-like volume, EBIT adj. margin, cash conversion, leverage
- [ ] Peer groups: same-sector operators and Nordic retail; lease basis stated
- [ ] Macro rows: policy rate, CPI, wages, consumer confidence, FX exposure – each with source and date

### Salmon
- [ ] History: harvest volume by region, achieved price vs the index, cost per kg, EBIT per kg; biology KPIs (mortality, lice treatments)
- [ ] Drivers: volume by region (licences, MAB utilisation), price deck (forward curve with date vs spot), cost per kg, contract share
- [ ] Tax: 22 % corporate plus the resource-rent tax on Norwegian sea-phase profit; `META['sector']="salmon"`
- [ ] Kill criteria: cost per kg above a level, mortality, price deck below cost, leverage
- [ ] Valuation: EV/kg of harvest, EV/EBITDA, P/NAV of licences; peers = the listed farmers; FX (EUR/NOK) on revenue
- [ ] Macro rows: supply growth (Kontali), EUR/NOK, feed prices; deep dive on supply/demand

### Oil service (updated 29 November 2026 after the Borr Drilling case – see examples/BORR/LÆRDOM.md)
- [ ] History: backlog (note definition changes), order intake / added backlog with its average rate, utilisation (technical, economic, fleet), average operating units, EBITDA less maintenance capex
- [ ] The fleet unit by unit from the latest fleet status report: firm days per year (state the counting rule), options priced or not, bareboat vs operated, idle units; units lost or sold leave the fleet, the backlog and the book value from the date
- [ ] Day rates per unit are rarely disclosed: every rate EST with its evidence (company averages, peers' fixtures, region); open days at a stated utilisation and deck rate per year
- [ ] Costs per unit-day by status (working, warm/cold idle, bareboat), G&A, SPS/maintenance and activation capex; reconcile the opex/day management quotes with the reported opex
- [ ] First year = nine months + a guided Q4; compare the build with the company's guidance and take the more conservative number
- [ ] Debt instrument by instrument (coupons, amortisation and premium, PIK, step-ups, converts with conversion prices), cash interest vs P&L interest, liquidity; covenants as they are tested (springing or maintenance, relief periods) with headroom per scenario
- [ ] Cash break-even day rate in three steps (operations; + interest; + amortisation) on the year's utilisation
- [ ] Terminal value for a finite-life fleet (run-off or replacement at replacement cost, RONIC = WACC – one as primary, the other as cross-check) and the newbuild-parity day rate
- [ ] NAV per share on dated public transactions (fleet deals, single-unit sales, newbuild price, insured values); broker values not available – say so; the price per unit the share price implies
- [ ] A levered equity is floored at zero; a distress scenario raises equity explicitly (price, discount, shares)
- [ ] Non-operating items: insurance claims at an expected value, JV loans, receivables from asset sales – each with a what-if at zero and in full
- [ ] Commodity: Brent spot (EIA), the dated futures curve (exchange contracts) and a forecast (EIA STEO) in one exhibit; oil as context, state the link to demand; `META['commodity']="brent"`
- [ ] USD cash flows: US 10-year Treasury, betas regressed on each peer's home index with n and SE, size premium from the NOK table at the dated FX rate; `MARKET['currency']="USD"`, `ENGINE['tax_base']="ebit"` for revenue-taxed contractors, `MARKET['round_to']`, `px_decimals`
- [ ] Kill criteria: coverage at the next report, interest cover vs covenant, liquidity, receipt of non-operating cash, counterparty receivables, issue price
- [ ] Macro rows: oil price (spot, curve, forecast), rates, FX memo; deep dives on the cycle (utilisation, order book, what is public vs paid data), the balance sheet and NAV

### Industrials and materials (added 3 November 2026 after the Elkem case – see examples/ELKEM/LÆRDOM.md)
- [ ] Perimeter first: units sold, held for sale or reclassified in the last two years, and which years exist restated
- [ ] History: fiscal years on the current perimeter (often 1-2) plus the company's own division series (CMD/CMU) with the slide as source
- [ ] Eight quarters on the current perimeter; derive Q1/Q4 from half-year, nine-month and full-year figures and mark the derivations
- [ ] Volume (tonnes) and realised price per division; index prices as dated points with source; the futures curve (GFEX/ZCE/LME) with its date
- [ ] Cost per tonne: raw materials, energy (TWh, hedging ratio, contract maturities), CO2 (allowances received, compensation received per year)
- [ ] ±10 % on the governing cost variable with disclosed quantities; say plainly when the price itself is not disclosed
- [ ] Trade measures with regulation number and date (anti-dumping, safeguards, CBAM, US AD/CVD)
- [ ] Balance sheet: covenants, maturities, rating, assets held for sale with the company's own valuation and sensitivity
- [ ] Kill criteria: division margin below x % for two quarters, leverage against the covenant, the binary event (duty decision) with its date
- [ ] Peers in two or three groups (same commodity, same customer industry, Nordic materials); betas from all, multiples only where the currencies are consistent
- [ ] Scenarios as price paths (trough persists / slow normalisation / normalisation plus duties), not ±pp on the margin
- [ ] Terminal margin against the through-cycle mean (audit A8) – on the company's own series when the accounting history is short
- [ ] Model: `_unit_cost_build()` pattern for COGS, `equity_issue_fc1` for share issues after the balance-sheet year, `DIVISION_HISTORY` for the report

### Airlines (added 29 November 2026 after the Norwegian Air Shuttle case – see examples/NAS/LÆRDOM.md)
- [ ] Perimeter first: reconstructions, acquisitions and segments in the last five years (a regional carrier, a tour operator) and which years are "history"; a deal that closes after the balance-sheet date is a fork (with / without), valued both ways per share
- [ ] History from the annual reports with the company's own definitions: ASK, RPK, passengers, load factor, yield, RASK, CASK and CASK ex fuel by segment; split the "aircraft lease, depreciation and amortisation" line from the notes (right-of-use depreciation, maintenance depreciation on leased aircraft, owned depreciation, short-term/wet leases, gains and compensation)
- [ ] Reported → underlying for every year and LTM: gains on buying leased aircraft or sale-and-leasebacks, FX on operating items, delay compensation (often undisclosed – derive an upper bound and say so), regulatory one-offs (ETS cases); after tax
- [ ] Eight quarters plus the monthly traffic series (ASK y/y, load factor, unit revenue where given) with release dates; seasonality (Q3 share of the year's EBIT); Q4E built from the drivers so the first forecast year is 9M + Q4E in every scenario
- [ ] Revenue by departure country (natural hedge) and the company's FX and fuel sensitivities with their date
- [ ] Unit build: ASK × unit revenue per segment; costs per ASK (non-aircraft unit cost by its components, the fleet cost from the fleet model), never as % of revenue
- [ ] Fuel deck against forwards: a dated Brent futures strip plus a crack spread that starts at today's level and normalises along a dated product curve (ULSD/HO or CME jet); show spot, curve, EIA/STEO and the model's path in one exhibit; consumption per ASK with the fleet mix; the hedge ladder (share and price) from the traffic reports; a calibrated non-price add-on per tonne (into-plane, regional premium, ETS, SAF, taxes); `META['commodity']="jet"`
- [ ] Pass-through as an explicit, evidenced assumption (unit revenue vs fuel per ASK in a fuel shock year), separate from the long-run margin
- [ ] Carbon and taxes: ETS (free allocation zero from 2026), SAF mandate steps, passenger taxes and airport charges – each only from the primary source; budget figures from search excerpts stay out of the model
- [ ] Fleet table and order book: deliveries by year, commitments by year (NOK), owned vs sale-and-leaseback with the evidence; SLB rent from the IBR, term and residual (EST); redeliveries; owned D&A life
- [ ] One lease basis end to end – state it on the valuation page; peers unlevered with debt on the same basis; show the other basis as a cross-check and say that it is not neutral when rent is cheaper than the WACC
- [ ] Balance sheet: net debt from the last report rolled to year-end with every bridge item (seasonal working capital: customer prepayments unwind in Q4); hybrids/perpetuals and conversions in the share count; tax losses valued at realisable value in the bridge
- [ ] Terminal value: RONIC = WACC; terminal EBIT margin argued against the company's underlying margins (post-reconstruction years only) and the peers' ten-year medians (collect them from the annual reports); TV share above 100 % of EV is normal with an order book – say why
- [ ] Cost of capital: peers regressed on their home indices (n, standard error, R²), the company's own beta beside it, rf spot and its 3-month average, size premium by the house table, D/V on the lease basis; a DCF range over the defensible choices and the WACC the price implies
- [ ] Kill criteria from the monthly traffic reports and the next report: RASK y/y, load factor vs last year for n months, CASK ex fuel guidance, hedge ratio with jet above a dated level, the competition decision with its date
- [ ] Peers in two groups (low-cost/leisure; network) with the unit basis (per ASK / seat / passenger), stage length, lease basis and period in the table; multiples only inside a stated sane range
- [ ] Scenarios as fuel-and-fare stories with capacity paths and a terminal margin each; probabilities with what they hinge on

### Banks
- [ ] A bank model first (not in the toolkit): loans and deposits, NIM, fees, cost/income, loan losses, risk-weighted assets, CET1, payout
- [ ] History: ten years of the above; the loss history through 2008-09 and 2015-16 (oil)
- [ ] Drivers: loan growth, NIM path vs the policy rate, cost growth, loss ratio, CET1 target and buffer
- [ ] Kill criteria: loss ratio, CET1 below requirement plus buffer, NIM compression beyond x bp
- [ ] Valuation: justified P/B, dividend discount, P/E vs peers; the reverse exercise is the implied ROE
- [ ] Macro rows: policy rate path, house prices, unemployment, oil (regional banks)

## 4. Outlet Group – the second company through the template

The private Outlet Group case (IPO 24 September 2026; history 2023-2025 only, no consensus, no quarterly series yet) was
run through the same builder: `EQR_CASE=outlet_data`, output to the ignored `OUTLET/report` folder. What it showed:

- The template handles a short history (blank years are left out of the tables and charts) and a company without consensus
  (every consensus cell says not available and the quarter preview falls back to the H1 reconciliation).
- The sum-of-the-parts runs (`sotp_outlet.json`) feed the valuation section automatically.
- Everything that made the SATS report convincing – the quarterly store, the since-last-edition table, the signposts – is
  data work the first edition of a case cannot have. The Outlet report is therefore an initiation shape: more company and
  unit economics, less run-rate.

## 5. Three new companies from the watchlist

Criteria: the FCFF-with-units model fits without a new template, the company discloses segment KPIs quarterly, a light
case already exists in the dashboard, and the public data lets the report fill at least eight of the eleven sections.

| Company | Why the data is good enough | What fits the template | What has to be collected |
|---|---|---|---|
| **Europris (EPR)** | Quarterly like-for-like, store count, gross margin and own-brand share since the 2015 IPO; Lekekassen and ÖoB in the segment note; company publishes consensus | Location engine (stores × revenue per store × like-for-like), working capital and the central warehouse – the SATS/Outlet pattern; the peer groups already exist | The quarterly store, a price basket vs Rusta/Biltema/Coop, the owner list |
| **Kid (KID)** | Two segments (Kid Interiør, Hemtex) with stores, like-for-like, gross margin and online share per quarter; a Pareto case exists in the user's files for the structure; dividends and leverage well disclosed | Location engine by country; SOTP by brand; the margin-bridge and inventory exhibits from the retail slides | Quarterly store, Swedish competitor table, price basket, FX (SEK, USD sourcing) rows |
| **Mowi (MOWI)** | The richest quarterly disclosure in the sector (harvest, price achievement, cost per kg by region, feed, consumer products); a light case exists; the oslo-quant oil-beta and currency work covers the EUR/NOK channel | Segment build (tonnes × price) and the report sections; the salmon audit and stress hooks exist | The sector-specific blocks of section 2: price deck with its date, cost per kg history, resource-rent tax line, EV/kg valuation, biology deep dive – the first salmon case is a template extension, not only data |

Order: Europris first (closest to the two cases already built), then Kid, then Mowi once the salmon blocks exist.
