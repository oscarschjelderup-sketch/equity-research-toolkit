# Equity Research Toolkit

[![CI](https://github.com/oscarschjelderup-sketch/equity-research-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/oscarschjelderup-sketch/equity-research-toolkit/actions/workflows/ci.yml)

**An Excel valuation model written entirely in Python, a pitch deck generated from it, and one real case – SATS ASA –
run through both. Every number in the deck comes from one workbook, and the workbook checks itself.**

![SATS ASA – valuation and recommendation](docs/img/sats_slide_06.png)

The toolkit grew out of the Pareto Securities equity research case competition, where a team has a few days to value a
Nordic listed company and pitch it on four slides with fixed headings: *Company overview, Market overview, Financials and
estimates, Valuation and recommendation*. The time goes on the mechanics – historicals, a three-statement forecast, a DCF
that ties, sensitivities, charts – and too little on the judgement. So the mechanics are code here:

- the **model** is built by `model_builder/` with openpyxl and finished in Excel (data tables, full recalculation) – change
  the code, rebuild, and nothing drifts;
- the **deck** and a **chart library** are built by `deck_builder/` with python-pptx from the saved workbook – native,
  editable PowerPoint charts and tables;
- a **case** is one data file: `model_builder/sats_data.py` holds seven years of SATS history from the company's own
  reports, the forecast drivers, scenarios, consensus, the thesis and its kill criteria.

The sibling project [equity-research-engine](https://github.com/oscarschjelderup-sketch/equity-research-engine) automates
the other end – one command from a ticker to a deck. This repository is the analyst's workbench: a hand-built driver model
where every assumption is visible, sourced and stress-tested.

## The SATS ASA case

| As of 2 December 2026 (close), share price NOK 46.45 – third edition after an independent review (nine months of 2026 reported, cost of capital rebuilt, terminal margin capped) | |
|---|---|
| Recommendation | **BUY**, 12-month target price **NOK 62** (+33%, 37% total return); second edition 2 Nov 2026: NOK 58 at 43.95; first edition 6 Oct 2026: NOK 54 at 39.75 |
| DCF value per share / blended fair value | NOK 57.7 / NOK 58.3 (70% DCF, 30% peer multiples) |
| Bear / base / bull (DCF today; 12-month values) | NOK 36.7 / 57.7 / 78.8; 43 / 62 / 82 |
| What the share price implies | an EBIT margin (pre-IFRS 16) of 12.4% in 2033 – we model 15.0% (capped; the drivers give 16.5%); SATS earned 11.7% in 2025 and 14.3% in 2026E (nine months reported + Q4E) |
| WACC / terminal growth | 8.6% / 2.0% (rf 4.22% on 2 Dec 2026, home-index fitness peer beta, size premium 0% per ANALYSE.md; 1.0% gives DCF 50.5, still BUY), terminal value 67% of EV |

The thesis is operating leverage: about 70% of personnel costs and 60% of other operating costs are fixed per club and
rent is indexed per club, so price increases and fuller clubs lift the margin. The market prices in little of it.
Every operating assumption sits at or below the company's own framework from its 2025 Capital Markets Day (7-8 openings
a year against a target of 8-12, NOK 9m per club against guidance of 7-8m, buybacks to 1.25x leverage against a
1.5-2.0x target range). The [red-team notes](#what-would-make-the-case-wrong) below list where the case is weakest.

| | |
|---|---|
| ![Company overview](docs/img/sats_slide_03.png) | ![Market overview](docs/img/sats_slide_04.png) |
| ![Financials and estimates](docs/img/sats_slide_05.png) | ![What the market is pricing in](docs/img/sats_slide_09.png) |
| ![Scenario analysis](docs/img/sats_slide_10.png) | ![Thesis tracker and kill criteria](docs/img/sats_slide_11.png) |
| ![Growth engine](docs/img/sats_slide_13.png) | ![Club economics – company guidance vs. the model](docs/img/sats_slide_14.png) |
| ![From revenue growth to cash and shareholder returns](docs/img/sats_slide_15.png) | ![Peer group](docs/img/sats_slide_16.png) |
| ![Competitive landscape and macro backdrop](docs/img/sats_slide_18.png) | |

Files in [`examples/SATS`](examples/SATS): the workbook (third edition), the full 19-slide deck (first edition, 6 Oct 2026 – not rebuilt) (four content slides plus a twelve-slide
appendix for Q&A) and the six-slide submission version. `build_deck.py --review` builds the same deck without the team
slide and with a neutral cover for readers outside the competition. *A case exercise, not investment advice.*

## The research report

`deck_builder/build_report.py` turns the same workbook and case files into a full research report – 25–40 pages, the
structure of a sell-side initiation (`docs/rapport/struktur.md`): front page with the call and the key figures,
investment case with scenarios and kill criteria, company overview, quarter preview, deep dives on the themes that
decide the case, competition per market, macro, estimate revisions against the previous build, valuation (DCF, reverse
DCF, peer groups, implied multiples), the full statements, a page on what we do not know, and disclosures with the
build checks. The report is not built unless `verify_dcf.py`, the audit and `stress_test.py` pass; every exhibit
carries a source and a date; estimates are marked EST; data we do not have says so.

| ![Report front page](docs/img/report_example_p01.png) | ![Investment case page](docs/img/report_example_p02.png) |
|---|---|

*The fictional Example Company – every section filled with invented, labelled data (`deck_builder/example_deck.py`).*

The SATS third edition of 3 December 2026 is in [`examples/SATS/report`](examples/SATS/report) – 38 pages built through the full gate, with the second edition of 2 November beside it and the measured DCF bridge between them in `examples/SATS/data/`; `docs/rapport/sats-sammenligning.md` compares it page by page with a full-length broker note.

| ![SATS report front page](docs/img/sats_report_p01.png) | ![SATS investment case](docs/img/sats_report_p02.png) |
|---|---|

The first case outside consumer is **Elkem ASA** (3 November 2026, [`examples/ELKEM`](examples/ELKEM)): a cyclical industrial
that changed shape in 2026 (Silicones sold to Bluestar, three new divisions, one year of restated history). The report is 24
pages through the full gate; `examples/ELKEM/data/KILDER.md` lists every source, `data/FORSTAAELSE.md` is the understanding
written before the model, and `LÆRDOM.md` records what in the template did not fit a commodity producer and what was changed
(unit-cost COGS build, equity raised after the balance-sheet year, a peer table that sizes itself, generic labels).

| ![Elkem report front page](docs/img/elkem_report_p01.png) | ![Elkem investment case](docs/img/elkem_report_p02.png) | ![Elkem deep dive](docs/img/elkem_report_deepdive.png) |
|---|---|---|

The second consumer case is **Europris ASA** (27 November 2026, [`examples/EPR`](examples/EPR)): Norway's largest discount variety retailer and its
loss-making Swedish chain ÖoB. A segment build in the data module drives the workbook, values Norway, its openings, the pure plays and ÖoB separately and
runs the bear and bull stories. After the committee review (29 November 2026: Nordic home-index beta, RONIC 10 %) the DCF is NOK 88.9 against a price
of 84.60 and no driver differs from the market's by a percentage point, so the case gate refuses the report: there is no variant view. The reviewed
edition is kept as a labelled draft (`report/EPR_Research_Report_2026-11-29_draft.pdf`, built with the gate skipped); `report/gate.json` records the
refusal. `LÆRDOM.md` records what the template should get next.

The first oil-service case and the first in USD is **Borr Drilling Limited** (29 November 2026, [`examples/BORR`](examples/BORR)): a modern jack-up
contractor with USD 2.3bn of net debt. A rig-by-rig build from the fleet status report, the debt schedule with the covenants as they are tested, the
cash break-even day rate, a finite-life run-off terminal value and NAV per transaction anchor drive the workbook (in USD); the report goes through
the full gate. `LÆRDOM.md` records what the template should get for oil service and for non-NOK cases.

The first airline is **Norwegian Air Shuttle ASA** (29 November 2026, [`examples/NAS`](examples/NAS)): a unit build (ASK × unit revenue, fuel from a dated
futures curve, the Boeing order and its financing, the NLTG tour-operator deal as a fork) drives the workbook. Reviewed edition (30 Nov 2026, after a
red-team review): DCF NOK 7.1 with the deal and 4.2 without, target NOK 8, SELL – and the build gate **failed** on the case gate (the reverse DCF's growth
driver lies outside its grid), so the report in the folder is a labelled draft built with `--draft`.
`LÆRDOM.md` records what the template should get for airlines.

`docs/rapport/skalering.md` lists what a new company needs, what depends on the sector, and a checklist per sector
(consumer, salmon, oil service, industrials and materials, banks).

## The workbook

![Dashboard](docs/img/xl_dashboard.png)

25 sheets in five sections, laid out like a sell-side model (inputs in blue, one formula per row, years across):

| Section | Sheets | What happens there |
|---|---|---|
| Inputs | Inputs, Hist, Drivers | Market data and the EV bridge; seven years of reported figures; forecast drivers with history next to them, scenario adjustments, terminal and capital-allocation settings |
| Calculations | Model | Revenue build, costs, IFRS 16 split, capex, working capital, debt, buybacks – one engine for every scenario |
| Output | Output, Analysis | Income statement, balance sheet and cash flow that balance; margins, returns, cash conversion, per-share data |
| Valuation | WACC, DCF, Sensitivity, Comps, Football | WACC from peer betas; DCF; five sensitivity tables (three of them Excel data tables); peer multiples; football field |
| Market view | Reverse_DCF, Consensus, Thesis | What the share price implies; our estimates against consensus and the variant perception; scenario stories and kill criteria checked against the latest actuals |
| Summary | Dashboard, Deck_Feed, Checks | One-page summary, the values the deck reads, 30 integrity checks |

Choices that matter:

- **Leases are treated consistently.** Free cash flow is after lease payments (pre-IFRS 16), so lease liabilities are not
  deducted, the WACC excludes them and peer multiples are lease-adjusted too. Mixing the two bases is the most common way
  a DCF of a store or gym chain goes wrong.
- **A location engine drives revenue** (or, switchable, a simple volume × price build per segment). Revenue is
  mature-equivalent locations × volume per mature location × price; new locations ramp up over three years. Fixed costs
  and rent grow with inflation and the number of locations, not with revenue – that is where operating leverage comes
  from, and the model shows it rather than assuming a margin.
- **Growth has to be paid for.** Growth capex is openings × capex per location; the terminal value uses the value-driver
  formula, so terminal growth needs reinvestment at a stated return on new capital.
- **Capital allocation is modelled.** Cash above a target leverage goes to buybacks; the WACC can follow the modelled
  capital structure.
- **The rating is earned.** BUY or SELL only when the expected total return beats or misses the cost of equity by 5pp.

![Reverse DCF](docs/img/xl_reverse_dcf.png)

## How the numbers are checked

- **30 integrity checks** in the workbook: the balance sheet balances, the cash flow ties to net debt, the sensitivity
  centre equals the DCF, data-table inputs are blank, terminal value share, RONIC above WACC, utilisation of locations,
  the reverse DCF is solved, the base case does not breach its own kill criteria … Errors must be fixed; warnings must be
  explained.
- **`verify_dcf.py`** recalculates the forecast and the DCF in plain Python, independently of Excel, and compares
  (they agree to 12 decimals). It then puts each market-implied value from the reverse DCF back in: the value must come out
  at the share price.
- **`stress_test.py`** flips switches and scenarios in Excel – bear and bull, segment build, mid-year off, terminal
  method, peer basis, WACC override, valuation date, buybacks off, capital-intensive growth – and reports the checks for
  each.
- **`whatif_runs.py`** changes one input at a time (price growth, cost inflation, openings, WACC, RONIC …) and records the
  value, target price and rating – the table to have open when a jury asks "what if …".
- **CI** (this repository's tests, on Linux): both workbooks build from code with the layout the decks expect, the
  committed workbooks pass their own checks, and every deck builds.

![Integrity checks](docs/img/xl_checks.png)

## What would make the case wrong

A red-team pass on our own BUY, with the model's answers (first edition, 8 Oct 2026; the third edition's flips are on the report's "What we do not know" page):

- **The BUY is a bet on prices outrunning costs.** Price growth 0.5pp lower and cost inflation 0.5pp higher every year
  give NOK 35 – a SELL. Price growth 1pp lower alone gives NOK 32. Price/mix below 1.5% is kill criterion #1.
- **Personnel costs have moved the wrong way** – from 35.4% of revenue in 2023 to 37.3% in 2025. We assume 36.9% in 2026
  falling to 35.5% by 2033; if the 2025 ratio persisted the DCF would be NOK 44 (−6), still a BUY. The assumptions slide
  shows this what-if next to the drivers.
- **The bear case is one story (NOK 28, −30%):** low-cost chains cap price increases at ~2% while wages grow ~4%, so the
  operating leverage runs in reverse and the EBIT margin falls to 9.5% by 2033. The bull case (NOK 74) is the company's
  own Capital Markets Day ambition delivered.
- **Near term we are at or below consensus** (2026E EPS 2.87 vs 2.90, 2027E 3.31 vs 3.51 – fewer openings and a more
  cautious Sweden than the street). The difference is the margin after 2027 – exactly what the reverse DCF isolates.
- **One warning is left on purpose**: the return on new capital in the forecast (75%) is far above the terminal 25%,
  because most growth comes from price and utilisation of existing clubs, which needs no capital, and members prepay.

## Quick start

```bash
pip install -r requirements.txt

# Decks (any OS) – no template needed: the layout is drawn without any logo
cd deck_builder
python build_deck.py --template none --out ../my_deck.pptx               # fictional Example Company ASA
EQR_CASE=sats_data python build_deck.py --template none \
    --model ../examples/SATS/SATS_ASA_DCF_Model.xlsx --map ../model_builder/model_map_sats.json \
    --out ../my_sats_deck.pptx                                           # --main-only: 4-slide version; --review: no team slide
EQR_TEMPLATE=none python build_chartlib.py ../my_chart_library.pptx      # 23-slide chart and framework library
```

Rebuilding the workbook needs Excel on Windows (for the data tables and the full recalculation):

```bash
cd model_builder
export EQR_CASE=sats_data EQR_MAP=model_map_sats.json EQR_MODEL=sats_final.xlsx
python build_model.py sats_raw.xlsx
python excel_finalize.py sats_raw.xlsx sats_final.xlsx
python verify_dcf.py
python stress_test.py
```

Without `EQR_CASE` the builders use the fictional Example Company ASA (`example_data.py`), which is what
`Equity_Research_DCF_Toolkit.xlsx` at the root contains. `pytest` runs the tests.

**A new company** starts with `python model_builder/new_case.py CODE --name "..." --sector industrials`: it reads the statements the
oslo-quant dashboard exported (`oq case export CODE`) and writes a data module with the history filled from them, a narrative skeleton and
the two markdown pages (`KILDER.md`, `FORSTAAELSE.md` with the sector checklist). The module is marked `SCAFFOLD` – the report gate refuses
it – until every TODO/PLUG/TEMPLATE line is replaced with a sourced figure. The result is a module like `model_builder/sats_data.py` with the same keys filled in – seven years of history,
market data, drivers, scenarios, consensus, the variant perception, kill criteria and peers. `simulate()` refuses to
build if a balance sheet does not balance or a cash flow does not tie. Company-specific slide text goes in
`deck_builder/<company>_deck.py`. Details in [`model_builder/README.md`](model_builder/README.md) and
[`deck_builder/README.md`](deck_builder/README.md).

**With the competition template:** save it as `Equity_Research_Pitch_Template.pptx` in the root (git-ignored) or pass
`--template path/to/template.pptx`; the decks then use its layouts and placeholders instead of the neutral layout.

## Repository layout

```
Equity_Research_DCF_Toolkit.xlsx   the workbook for the fictional Example Company ASA – the template
model_builder/                     builds the workbook: layout, formulas, checks; verify, stress test, what-ifs
  example_data.py, sats_data.py    case data (Example Company; SATS ASA from company reports)
  whatif_runs_sats.json            the SATS what-if results (read by the deck's assumptions slide)
deck_builder/                      builds the pitch deck and the chart library from a saved workbook
  sats_deck.py                     SATS-specific slide text, incl. the club-economics and competition slides
examples/SATS/                     SATS workbook, full deck and submission deck (pptx and pdf)
examples/example_company/          example deck and the chart library (pptx and pdf)
tests/                             runs anywhere, no Excel needed
```

## Data

SATS figures come from the company's published quarterly reports and presentations (Q4 2019 to Q2 2026) and its 2025
Capital Markets Day, each line sourced in `sats_data.py`; share prices, consensus estimates and peer data from Yahoo
Finance; macro from Norges Bank, the Riksbank and Konjunkturinstitutet; the size of the Nordic fitness market from
EuropeActive/Deloitte as quoted in the 2026 case workbook. No broker research, paid databases, the competition's branded
template or the case team's names and photos are included. Code under the MIT licence.
