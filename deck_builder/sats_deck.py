"""SATS ASA – narrative text for the pitch deck. Numbers on the slides come from the Excel model; the facts below are
from SATS ASA's interim reports and presentations (Q4 2019-Q2 2026), the 2025 Capital Markets Day, satsgroup.com
(management) and, for the size of the Nordic fitness market, EuropeActive/Deloitte as quoted in the 2026 Pareto case
workbook. Macro figures: Norges Bank, the Riksbank and Konjunkturinstitutet (September 2026). Keys are read with
deck_case.ct(key, default)."""

YF = "Yahoo Finance consensus (Oct 2026)"

CT = dict(
    # ---- cover
    cover_title="SATS – Healthy body, healthy margins",
    cover_dates="Share price of 30.10.26 (close); estimates after the Q3 2026 report (02.11.26)",
    # ---- company overview
    ov_chapter="#1 The equity story of the Nordic fitness market leader",
    ov_subtitle="SATS ASA – the leading fitness club operator in the Nordics, with pricing power and operating leverage",
    ov_key="{comp} is the **#1 fitness operator in the Nordics** with **{vol}k members** in {locs} clubs across Norway, Sweden, "
           "Finland and Denmark. **Membership subscriptions (83% of revenue)**, proven **pricing power** and a largely fixed "
           "club cost base lift the **EBIT adj. margin to ~{m:.0f}% by 2030E** – with **ROIC well above WACC**.",
    ov_sources="Sources: SATS ASA interim reports (Q4 2019–Q2 2026), satsgroup.com, case team estimates.  "
               "(1) EBIT adjusted: pre-IFRS 16 (after lease payments) and excl. special items.",
    vol_label="Members", vol_word="member",
    employees_row=("Employees", "~10,000"),
    ov_recurring="**Recurring revenue:** 83% of sales are monthly memberships; personal training and retail the rest",
    ov_pricing="**Pricing power:** revenue per member up ~6% a year in 2024-25 and +6% currency adjusted in Q2 2026",
    ov_leverage="**Operating leverage:** EBITDA before IFRS 16 up from NOK 0.61bn (2023) to NOK 0.87bn (2025) and NOK 0.99bn LTM Q3 2026",
    mgmt=[("SG", "CEO – Sondre Gravir", "Joined SATS in 2018"),
          ("CE", "CFO – Cecilie Elde", "Joined SATS in 2016"),
          ("GS", "CDO – Gaute Sandal", "Chief Digital Officer, joined SATS in 2017")],
    ov_hist_from=4,                      # charts from 2023A (2020-22 distorted by the pandemic)
    # ---- market overview (deck_slides5.market_overview_kpi)
    market=dict(
        chapter="#2 Leading positions in every Nordic market",
        subtitle="SATS is #1 in Norway, Sweden and Finland and #2 in Denmark – price, utilisation and new clubs drive growth",
        sources="Sources: SATS ASA interim reports and the Q2 2026 presentation (clubs, members, revenue per member, market positions, "
                "committed pipeline); Nordic fitness members (5.2m, 2025): EuropeActive/Deloitte European Health & Fitness Market Report "
                "2025, as quoted in the 2026 Pareto case workbook.",
        p1_title="More members per club",
        p2_title="Revenue per member (NOK/month)",
        arpm_years=["2023", "2024", "2025"],
        arpm=[("Norway", [551, 573, 608]), ("Sweden", [540, 573, 627]), ("Finland", [550, 588, 608]), ("Denmark", [517, 590, 628])],
        p3_title="~15% of all Nordic fitness members",
        share=[("SATS", 0.146), ("Other operators", 0.854)],
        share_centre=["2025", "Nordics"],
        positions=["**#1 in Norway:** 120 clubs (78 SATS, 42 Fresh Fitness)",
                   "**#1 in Sweden** by revenue: 93 clubs",
                   "**#1 in Finland** (ELIXIA): 32 clubs",
                   "**#2 in Denmark:** 28 clubs in Greater Copenhagen"],
        p4_title="Demand absorbs price increases",
        tailwinds=[("+3%", "member growth in 2025 on a flat club base – 755,000 members at year end"),
                   ("+7%", "currency-adjusted revenue growth in Q2 2026 with three fewer clubs than a year earlier"),
                   ("13", "club openings committed through 2028; a run-rate of 8-12 a year is targeted from 2027")],
        boxes=[("Opportunities", ["**Price increases above cost inflation** backed by product tiers and upgrades",
                                  "**Higher utilisation:** more members per club at near-zero marginal cost",
                                  "**Roll-out:** 8-12 new clubs a year at NOK 7-8m each with a ~3-year payback"]),
               ("Disruption", ["**Boutique studios and digital training** – met with premium concepts inside the clubs and the SATS app",
                               "**Low-cost segment** – addressed with Fresh Fitness (42 clubs in Norway)",
                               "**GLP-1 weight-loss drugs** – so far neutral to positive: users join to keep muscle mass"]),
               ("Threats", ["**Low-cost expansion** in the big cities could cap pricing power – Sweden is the contested market",
                            "**Regulation:** Denmark's VAT on group training and PT (2026) cut the Danish member base by 4%"])],
    ),
    # ---- valuation slide
    thesis_quality="**Little operating leverage priced in:** the share price implies a {m_imp:.1f}% EBIT margin in {yl} (11.7% today) – we model {m_our:.1f}%",
    thesis_growth="**Growth engine intact:** revenue per member, members per club and 7-8 net openings a year (13 committed through 2028, target 8-12)",
    thesis_catalysts="**Catalysts:** Q4 report 9 Feb 2027 (2026 EBITDA before IFRS 16 above NOK 1.0bn), the next buyback programme, the 2027 openings",
    # ---- risks: title, description, probability (1-3), impact (1-3)
    risks=[
        ("Low-cost competition", "Low-cost chains add capacity in the big cities and cap price increases; SATS answers with Fresh Fitness and product tiers.", 3, 3),
        ("Cost inflation", "Personnel and rent are ~70% of costs – Norwegian wage growth of ~4% above the growth in revenue per member reverses the operating leverage.", 2, 3),
        ("Denmark and Finland", "Denmark lost 4% of its members after VAT on group training and PT (2026); both countries earn thin margins.", 3, 1),
        ("Roll-out execution", "8-12 openings a year after years of a flat club count; only 13 clubs are committed through 2028.", 2, 2),
        ("Consumer slowdown", "Memberships are discretionary: the member base fell 9% in 2020 and took two years to recover.", 1, 3),
    ],
    beta_header="Peer betas (5y monthly, Blume-adjusted)",
    skip_guide=True,                     # the template guide slide is not part of a case deck
    # ---- assumptions slide: the personnel cost ratio is the key judgement in the forecast
    pers_note="Personnel costs rose from 35.4% of revenue (2023) to 37.3% (2025) as the group added group-training hours and staff.",
    # ---- club economics slide (deck_slides6.unit_economics_slide)
    unit=dict(
        sources="Sources: SATS ASA Q4 2023-Q4 2025 reports and the Q2 2026 presentation (country EBITDA before IFRS 16 and before group "
                "overhead; clubs, members, ARPM), SATS Capital Markets Day 2025 (openings, expansion capex, payback, maintenance capex, "
                "leverage and distribution policy), case team estimates (Excel model).",
        margin_years=["2023", "2024", "2025", "Q2 2026"],
        margins=[("Norway", [0.26, 0.29, 0.31, 0.37]), ("Sweden", [0.21, 0.18, 0.19, 0.25]),
                 ("Finland", [0.10, 0.10, 0.11, 0.15]), ("Denmark", [0.03, 0.09, 0.10, 0.11])],
        margin_note="Country EBITDA before IFRS 16 and before group overhead (~NOK 0.6bn a year); Q2 is seasonally the strongest quarter.",
        # country, clubs, members ('000), ARPM NOK/month, country EBITDA margin Q2 2026 – Q2 2026 presentation p2, p20-23
        snapshot=[("Norway", 118, 341, 652, 0.37), ("Sweden", 92, 254, 634, 0.25), ("Finland", 32, 70, 606, 0.15),
                  ("Denmark", 28, 79, 594, 0.11), ("Group", 270, 744, 635, 0.22)],
        # company guidance (CMD 2025 / Q2 2026) for the comparison table; the model column is computed
        guidance=dict(openings="8-12 a year from 2027; 13 clubs committed through 2028",
                      capex="NOK 7-8m per club",
                      payback="About three years",
                      maturity="220 mature clubs earn ~19% more club EBITDA than the average club",
                      mcapex="~5% of revenue (4.6% LTM Q2 2026)",
                      fcf="Free cash flow 64% of EBITDA LTM Q2 2026 (after tax and interest)",
                      leverage="1.5-2.0x NIBD/EBITDA, lower end (1.1x at 30 Jun 2026)",
                      payout=">50% of net profit via semi-annual dividends and buybacks (152% in H1 2026)"),
    ),
    # ---- cash slide (deck_slides6.cash_slide)
    cash_sources="Sources: Case team estimates (Excel model: Output and Model sheets). EBITDAaL = EBITDA after lease payments (pre-IFRS 16); "
                 "free cash flow to equity after tax, interest, working capital and all capex. Buybacks at the modelled share price.",
    # ---- competition and macro slide (deck_slides6.competition_macro_slide)
    comp=dict(
        subtitle="SATS is the premium price leader at roughly twice the low-cost chains; Norwegian wage growth of ~4% is the cost line to watch",
        # operator, segment, markets, clubs, indicative monthly price, note
        rows=[("SATS / ELIXIA", "Premium, group training", "NO SE FI DK", "228", "NOK 450-1,000 by tier and club", "ARPM NOK 635 (Q2 2026)"),
              ("Fresh Fitness (SATS)", "Low-cost", "NO", "42", "NOK 299-399", "SATS's low-cost flank"),
              ("Nordic Wellness", "Mid / low-cost", "SE", "450+", "SEK 299-699", "Largest by clubs; targets 600 by 2030"),
              ("Fitness24Seven", "Low-cost, 24/7", "SE NO FI", "280+", "SEK 199-399", "Five countries incl. CO, TH"),
              ("EVO Fitness", "Low-cost, 24/7", "NO (+DE, CH)", "~75 (EST)", "NOK 249-399", "Unstaffed clubs"),
              ("Actic", "Mid-market", "SE", "~100", "n.a.", "Shrinking; Norway sold 2025"),
              ("PureGym / Fitness World", "Low-cost", "DK", "n.a.", "n.a.", "#1 in Denmark")],
        takeaway="SATS's price premium rests on group training (1,800 classes a day), club clusters in the capitals and the Fresh "
                 "Fitness flank. Sweden is the contested market: Nordic Wellness adds ~30 clubs a year and SATS's Swedish margin "
                 "(25% in Q2 2026) is two thirds of Norway's.",
        sources="Sources: operators' websites and price comparisons (klikk.no; Börskollen, Aug 2025; subger.com, Mar-Jul 2026) – list prices "
                "are indicative and not like-for-like (tiers, binding periods, start fees differ); club counts from company websites and job "
                "postings (Nordic Wellness, Fitness24Seven), Affärsvärlden (Actic) and SATS Q2 2026 (270 clubs incl. 42 Fresh Fitness). "
                "Macro: Norges Bank MPR 3/26, Riksbank MPR Sep 2026, Konjunkturinstitutet Sep 2026, Oslo Børs (10-year government bond). "
                "EST = case team estimate.",
    ),
    macro=dict(
        # indicator, Norway, Sweden
        rows=[("Policy rate (Oct 2026)", "4.50%", "1.75%"),
              ("CPI 2026E / 2027E", "3.3% / 2.6%", "1.5% / 2.1% (KPIF)"),
              ("Wage growth 2026E / 2027E", "4.4% / 4.0%", "3.5% / 3.4%"),
              ("10-year government bond (7 Oct 2026)", "4.71%", "–"),
              ("SATS revenue per member, Q2 2026 (curr. adj.)", "+7%", "+5%"),
              ("SATS country EBITDA margin, Q2 2026", "37%", "25%")],
        bullets=["**Price runs ahead of cost today:** ARPM +6% vs. total costs +4% currency adjusted in Q2 2026. The base case lets "
                 "the spread close – price/mix 2.5% against 3.0% fixed-cost inflation from 2028.",
                 "**Wages are the cost line:** personnel is 37% of revenue and Norwegian wage growth is 4.4%/4.0% – hence 3.25% "
                 "fixed-cost inflation in 2027 (wages on ~60% of the fixed base, CPI-indexed rent on the rest).",
                 "**Sweden has less pricing room:** KPIF of 1.5-2% and low-cost capacity – we model 2-3% price growth there and "
                 "let utilisation do the work. Norwegian rates keep the discount rate high (risk-free 4.71%)."],
    ),
    # ---- footnotes: replace the template's 'illustrative' wording with the real sources
    footnote_subs=[
        (" Example values – update before use.", ""),
        ("Bloomberg consensus as provided in the case material (example data – replace)", YF),
        ("Bloomberg consensus as provided in the case material", YF),
        ("Bloomberg consensus (case material)", YF),
        ("Norges Bank (risk-free rate), NFF/PwC risk premium survey, Bloomberg (peer betas)",
         "Norwegian 10-year government bond 7 Oct 2026 (risk-free rate), NFF/PwC risk premium survey 2025, Yahoo Finance (peer betas)"),
        ("EV incl. lease liabilities (IFRS 16 basis).",
         "EV excl. lease liabilities (pre-IFRS 16 basis); peers: 2026E = last twelve months, 2027E = next twelve months consensus."),
        ("Example Company ASA and all market data are fictional.",
         "Data: SATS ASA interim reports and Yahoo Finance (see sats_data.py for sources)."),
        (" Figures are illustrative.", ""),
        ("Figures are illustrative.", ""),
    ],
)


# ---- research report (deck_builder/build_report.py reads CT["report"]). Third edition, 3 Dec 2026. Numbers in the text are quoted from the
# sources named in each exhibit; the model numbers are those of the workbook built on 3 Dec 2026 (examples/SATS/SATS_ASA_DCF_Model.xlsx);
# the what-if values are read from model_builder/whatif_runs_sats.json and the DCF bridge from examples/SATS/data/bridge_2026-12-03.json.
import json as _json
import os as _os
import sys as _sys

_MB = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "model_builder")
if _MB not in _sys.path:
    _sys.path.insert(0, _MB)
import sats_data as _S  # noqa: E402

try:
    _WI = _json.load(open(_os.path.join(_MB, "whatif_runs_sats.json"), encoding="utf8"))
except OSError:
    _WI = {}
try:
    _BR = _json.load(open(_os.path.join(_MB, "..", "examples", "SATS", "data", "bridge_2026-12-03.json"), encoding="utf8"))
except OSError:
    _BR = {"steps": [], "alt": {}}


def _w(label):
    """'DCF 54.9 / TP 61 (BUY)' for a what-if run, read from the SATS what-if file (the gate's C3 check confirms each cited label exists)."""
    v = _WI.get(label)
    return f"DCF {v['dcf']:.1f} / TP {v['tp']:.0f} ({v['rating']})" if v else "not available"


Q3 = "SATS ASA Q3 2026 interim report, 27 Oct 2026"
Q3D = "27 Oct 2026"
D3 = "3 Dec 2026"
_Q4 = _S.Q4E
_c = _Q4["rev_country"]
_fmt = lambda x: f"{x:,.0f}".replace(",", " ")  # noqa: E731
_OWNB = "SATS's own beta (5y monthly vs OSEBX, unlevered 0.71)"
_VCS = "Variable cost shares at the second edition's from 2027 (personnel 11.2%, other 8.7%; no margin cap)"
_UNC = "Margin path uncapped (the drivers' 16.5% in 2033)"
_WAGE = "Fixed personnel costs at wage growth (+0.75pp a year from 2027)"
_WAGEU = "Uncapped margin path with fixed personnel costs at wage growth (+0.75pp a year from 2027)"
_MT = [_UNC, "Margin glides to 16.0% in 2033", "Base case", "Margin flat at the 2026E level (14.35%) from 2027", "Margin glides to 14.0% in 2033",
       "Margin flat at 13.0% from 2027", "Margin flat at 12.5% from 2027", _WAGEU, _WAGE]
_CITED = ["Size premium 1.0% (the first and second editions)", "Risk-free rate at the 3-month average (4.443%)",
          "Risk-free 3-month average and size premium 1.0%", _OWNB, "WACC +1pp", "WACC -1pp",
          "No Q4 2026E cash in the EV bridge (Oct-Nov buybacks only)", _VCS,
          "Price/mix -1pp a year from 2027", "Like-for-like volume -1pp a year from 2027", "Price/mix -0.5pp and cost inflation +0.5pp from 2027",
          "All costs variable (no operating leverage)", "Personnel ratio stays at the 2026E level (all personnel costs variable)",
          "RONIC = WACC (growth creates no value in the TV)", "No new clubs from 2027 (net openings = 0)", _UNC, "Margin glides to 16.0% in 2033",
          "Margin glides to 14.0% in 2033", "Margin flat at the 2026E level (14.35%) from 2027", "Margin flat at 13.0% from 2027",
          "Margin flat at 12.5% from 2027", _WAGE, _WAGEU, "WACC 10.0%", "WACC 10.5%"]
try:
    _ST = {x["tag"]: x for x in _json.load(open(_os.path.join(_MB, "..", "examples", "SATS", "report", "stress_sats.json"), encoding="utf8"))}
except OSError:
    _ST = {}
_s4 = next((v for k, v in _ST.items() if k.startswith("#4")), None)
_S4 = f"DCF {_s4['dcf']:.1f} / TP {_s4['tp']:.0f} ({_s4['rating']})" if _s4 else "not available"
_steps = _BR.get("steps") or []
_s26 = (_steps[4][1] - _steps[2][1]) if len(_steps) > 4 else float("nan")
_brow = []
for _i, (_lab, _ps, _wacc, _ke) in enumerate(_steps):
    _brow.append([_lab, f"{_ps:.2f}", "" if _i == 0 else f"{_ps - _steps[_i - 1][1]:+.2f}", f"{_wacc:.2%}", f"{_ke:.2%}"])
_peer_rows = []
for _n, (_ix, _win, _b, _se, _nn, _r2) in _S.HOME_BETAS.items():
    _pz = next(p for p in _S.PEERS if p[0] == _n)
    _peer_rows.append([_n, _ix, f"{_b:.2f} ({_se:.2f})", str(_nn), f"{_r2:.0%}", f"{_pz[11]:.0%}",
                       f"{(0.67 * _b + 0.33) / (1 + (1 - _pz[12]) * _pz[11]):.2f}", f"{_S.HOME_BETAS_2Y[_n][0]:.2f} ({_S.HOME_BETAS_2Y[_n][1]:.2f})"])
_ob = _S.OWN_BETA
_peer_rows += [["Median (feeds the WACC)", "", "", "", "", "", "0.88", ""],
               ["SATS (shown, not used)", "OSEBX", f"{_ob['5y monthly'][0]:.2f} ({_ob['5y monthly'][1]:.2f})", "61", f"{_ob['5y monthly'][3]:.0%}", "15%", "0.71",
                f"{_ob['2y weekly'][0]:.2f} ({_ob['2y weekly'][1]:.2f})"]]
_wacc_rows = [["Base: rf 4.217% (2 Dec), size premium 0%, peer beta", f"{_WI['Base case']['dcf']:.1f}" if _WI else "–", f"{_WI['Base case']['tp']:.0f}" if _WI else "–",
               _WI["Base case"]["rating"] if _WI else "–"]]
_wacc_rows += [[lab, f"{_WI[lab]['dcf']:.1f}", f"{_WI[lab]['tp']:.0f}", _WI[lab]["rating"]] for lab in _CITED[:6] if lab in _WI]
_fy_rows = [["Dividends paid in 2026 (NOK 0.67 in March + 0.72 in August)", "271", "Q3 2026 cash flow p15"],
            ["Buybacks in 2026: 9M 372 + Oct-Nov + December (EST)", f"{_S.BB_FC1:.0f}", "Q3 2026 p15; NewsWeb 687923, 687949"],
            ["Equity movements outside profit: own shares sold 30, share-based 9, OCI 70", "109", "Q3 2026 changes in equity p14"],
            ["Net financial items booked in 9M beyond interest on opening net debt", f"{_S.NETFIN_FC1:.1f}", "derived: 2026E net profit = 9M + Q4E"]]
_fy_rows += [[k, f"{v:+.1f}", "derived" if "DERIVED" in k else "Q3 2026 p13, p15"] for k, v in _S.CF_NAMED.items()]
_MTXT = {_UNC: "16.5 % (the drivers, uncapped – the pre-review base)", "Margin glides to 16.0% in 2033": "16.0 %, glide from 2027E",
         "Base case": "15.0 %, glide from 2027E (base)", "Margin flat at the 2026E level (14.35%) from 2027": "14.35 %, flat at 2026E from 2027",
         "Margin glides to 14.0% in 2033": "14.0 %, glide from 2027E", "Margin flat at 13.0% from 2027": "13.0 %, flat from 2027",
         "Margin flat at 12.5% from 2027": "12.5 %, flat from 2027", _WAGEU: "15.3 %: uncapped, fixed personnel at wage growth (+0.75pp)",
         _WAGE: "13.8 %: base, fixed personnel at wage growth (+0.75pp)"}
_mrows = [[_MTXT[k], f"{_WI[k]['m33']:.1%}", f"{_WI[k]['dcf']:.1f}", f"{_WI[k]['tp']:.0f}", _WI[k]["rating"]] for k in _MT if k in _WI]
# the reviewed-before figures (3 Dec 2026, before the red-team review) to this build – each step measured (Excel what-if and the target formula)
_RB = [["Before the review (first build of 3 Dec)", "63.16", "66.60", "67", ""],
       ["Margin capped: 15.0 % in 2033 instead of the drivers' 16.5 %", "57.70", "62.42", "62", "−5.47 on the DCF; peer leg unchanged (2027E metrics)"],
       ["EPS on weighted-average shares (as reported): P/E leg and DPS", "57.70", "62.25", "62", "peer value 60.49 → 59.86; 2026E DPS 1.53 → 1.49"],
       ["Dividend in the roll-forward = the next 12 months (H2 2026 + half of 2027)", "57.70", "62.08", "62", "1.53 → 1.66"],
       ["Bear peer leg de-rated with the bear's exit multiple; kill lines; facts", "57.70", "62.08", "62", "no effect on the base"]]

CT["report"] = dict(
    kind="Third edition, after review",
    title="The price assumes the margin falls back below what SATS earns in 2026",
    abstract="BUY, target NOK 62 (2 Nov: 58) at NOK 46.45 (2 Dec 2026). Nine months of 2026 are booked, the balance sheet rolls from 30 September, "
             "the cost of capital follows the house rules and, after an independent review, the margin is capped at 15.0 % in 2033.",
    memo=[
        ("Where we differ from consensus", "Not near term: 2026-27E revenue, EBITDA and EPS are within ±1 % of the company-published consensus "
         "(net profit 2027E −4 %); our one near-term call is Q4 EBITDA before IFRS 16 of 265 against 246. The 20 % gap to the consensus target "
         "(51.9) is the margin after 2027: the model gives ~52 at a margin flat at ~12.7 % from 2027 or a WACC of ~10.3 %. The price implies "
         "12.4 % in 2033; we model 15.0 %; SATS earns 14.3 % in 2026E."),
        ("Earnings or discount rate", "The upside to the price is mostly earnings: at the second edition's 9.06 % WACC our cash flows give 53.2 "
         "(+15 %); the 8.55 % WACC adds 4.5. The change since 2 Nov (54.4 → 57.7) is the cost of capital (+4.5); the cash flows moved −1.2. "
         f"At the 3-month risk-free rate and the old 1 % size premium: {_w('Risk-free 3-month average and size premium 1.0%')}."),
        ("The bear and the deep bear", "Bear (25 %): DCF 36.7 (−21 %), 12-month value 43 with the peer leg de-rated, a total return of about "
         f"−4 % against Ke 9.2 % (SELL). The deep bear is stress #4, margins at the 2023-25 mean: {_S4} – a floor, not a forecast. Bull (25 %): 82."),
        ("What would make us wrong", f"Price/mix 1pp a year lower: {_w('Price/mix -1pp a year from 2027')}; fixed personnel costs at wage growth: "
         f"{_w(_WAGE)}. Kill lines for FY2027: EBIT adj. margin below 14.0 %, currency-adjusted ARPM growth below +2.5 %."),
    ],
    case_lead="The thesis is unchanged: a largely fixed club cost base turns price increases and fuller clubs into margin. Nine months of 2026 are "
              "reported and the margin is already 2.6 points above 2025's; we let it rise only 0.7 points more by 2033 (a peer ceiling), while the share "
              "price pays for a margin that falls back towards 2025's.",
    since_last=[("2026 earnings", "2026E EBITDA after leases 1 001, EBIT adj. margin 13.5% (driver-based full year)",
                 f"2026E = 9M reported + Q4E: EBITDA after leases 1 030, margin 14.3%; Q4E {_fmt(_Q4['ebitdaal'])} vs consensus 246 (EBITDA before IFRS 16)", "confirmed"),
                ("Long-run margin", "EBIT adj. margin 15.9 % in 2033 (second edition)", "Capped at 15.0 % in 2033 after the review: the drivers' 16.5 % is above every "
                 "listed company-operated fitness peer (Life Time 13.5 %, fitness median 9.4 %)", "weaker"),
                ("Pricing power", "Price/mix 7.5% in Norway in 2026; kill line: group price/mix below 1.5%",
                 "ARPM +6-7% currency adjusted in every country in Q3; 9M ARPM +2.8% in reported NOK after the krone (SEK and EUR about −7% y/y in Q3)", "confirmed"),
                ("Capital returns", "Buybacks to 1.25x leverage on top of a 50-60% payout",
                 "NOK 100m programme completed 1 Dec 2026 (2.24m shares at 44.74); new programme up to NOK 300m / 10m shares to the 2027 AGM [NewsWeb 687923, 687949]", "confirmed"),
                ("Roll-out", "7-8 net openings a year from 2027; 18 clubs committed through 2028",
                 "No opening or closure announced in Oct-Nov; ELIXIA Pirkkala (Finland) opens 9 Jan 2027 (company release, 24 Nov 2026)", "on track"),
                ("Cost of capital", "WACC 9.1%: rf 4.71% (Norges Bank prints 4.682% for 7 Oct), Yahoo betas of eight peers, size premium 1.0%",
                 "Rebuilt by the house rules: rf 4.22% (2 Dec), four fitness operators on home indices (relevered beta 1.00), size premium 0% above NOK 5bn: WACC 8.55%", "on track"),
                ("Insiders", "–", "The Chief People & Operation Officer sold 738 000 shares on 4-11 Nov 2026 at NOK 44.4-45.3, about two-thirds of the holding (holding after: 311 826 as printed, 331 826 by arithmetic) [NewsWeb 685734, 685830, 686231]", "watch")],
    since_last_source="Second edition of the case (2 Nov 2026); " + Q3 + "; Oslo Børs NewsWeb (28 Oct-3 Dec 2026, last message 1 Dec); company release 24 Nov 2026",
    thesis=["**Recurring revenue:** 85% of revenue is monthly membership fees (NOK 1 131m of 1 324m in Q3 2026).",
            "**Pricing power:** ARPM +6-7% currency adjusted in every country in Q3 2026; the krone, not the price list, cut reported growth to +2%.",
            "**Fixed cost base:** Q3 2026 opex excl. D&A +6% currency adjusted against revenue +7% (flat reported); rent −4% on six fewer clubs; EBITDA before IFRS 16 +22% to NOK 235m.",
            "**Capital returns:** NOK 643m returned in nine months against net profit of NOK 435m; a NOK 300m buyback runs to April 2027."],
    risks_down=["Low-cost chains (Nordic Wellness, Fitness24Seven, EVO) add capacity in the capitals and cap price increases – Sweden is the contested market.",
                "Norwegian wage growth of ~4% on a 37%-of-revenue personnel line reverses the operating leverage if ARPM growth falls below 2%.",
                "The krone: a stronger NOK cuts reported revenue and profit from Sweden, Finland and Denmark (~53% of revenue); SEK −11% y/y in Q4 to date.",
                "Roll-out execution: 8-12 openings a year from 2027 after years of a flat club count."],
    risks_up=["Members per club in Sweden back to the 2019 level earlier than modelled.",
              "Buybacks beyond the NOK 300m programme while leverage sits at the bottom of the 1.0-2.0x range.",
              "Group training and premium tiers lift the mix beyond the 2.5-3% price growth in the model."],
    description=["SATS ASA is the largest fitness club operator in the Nordics: 268 clubs and 752 000 members at 30 Sep 2026 under the SATS, ELIXIA and "
                 "Fresh Fitness brands, with online training in the SATS app.",
                 "Revenue is membership fees (85%) plus personal training and retail; Norway is 47% of revenue, Sweden 33%, Finland 9%, Denmark 10% (Q3 2026).",
                 "The model is a location engine: clubs × members per mature club × revenue per member, with a three-year ramp for new clubs."],
    revenue_by_category=dict(year="2025A", rows=[("Membership revenue", 4574), ("Other revenues (PT, retail)", 935)],
                             source="SATS ASA Q4 2025 report, key figures", date="10 Feb 2026"),
    targets=[("EBITDA before IFRS 16, mid-term", "NOK 1.1bn (LTM Q3 2026: NOK 988m)", "Q3-26 p10"),
             ("Club openings", "8-12 a year from 2027; 18 committed through 2028", "Q3-26 p3"),
             ("Leverage", "1.0-2.0x net debt / EBITDA before IFRS 16 (1.1x at 30 Sep 2026)", "Q3-26 p10"),
             ("Distribution", "≥ 50% of net profit via buybacks and semi-annual dividends", "Q3-26 p10")],
    management=[("SG", "CEO – Sondre Gravir", "Joined SATS in 2018"), ("CE", "CFO – Cecilie Elde", "Joined SATS in 2016"),
                ("GS", "CDO – Gaute Sandal", "Chief Digital Officer, joined SATS in 2017")],
    owners=None,   # the company's largest-shareholders page loads its table dynamically – not collected (data map)
    owners_note="Not collected for this edition: satsgroup.com builds its shareholder table in the browser and the 2025 annual report's top-20 list "
                "was not retrieved. The flagging of 23 Oct 2026 (NewsWeb 684684): DNB Asset Management below 5 % (4.95 %).",
    cap_rows=[("Shares outstanding / diluted (m)", "190.9 / 192.0"), ("Market capitalisation (NOKm)", "8 868"),
              ("Net debt ex leases, 30 Sep (NOKm)", "1 065"), ("In the EV: 1 065 − Q4E cash 236 + buybacks 53", "882"),
              ("Lease liabilities (NOKm)", "4 961"), ("EV excl. / incl. leases (NOKm)", "9 750 / 14 711"),
              ("NIBD / EBITDA after leases (2025A)", "1.13x"), ("52-week high / low (closes)", "46.95 / 38.60")],
    swot=dict(strengths=["#1 in Norway, Sweden and Finland, #2 in Denmark (company)", "Prepaid memberships: contract liabilities of NOK 632m fund working capital (30 Sep 2026)",
                         "Price increases above cost growth in every country in 2026 (currency adjusted)"],
              weaknesses=["Member base flat (752k vs 756k a year earlier) – growth is price, not volume", "Finland and Denmark earn country margins of 11-13% against 32% in Norway (9M 2026)"],
              opportunities=["Members per club in Sweden and Denmark below the Norwegian level", "18 committed clubs and 8-12 a year from 2027",
                             "Buybacks at a price below our value"],
              threats=["Low-cost capacity in the capitals", "Wage and rent inflation on a fixed base", "A stronger krone (reported NOK)"]),
    quarter_lead="The Q4 2026 report is due on 9 February 2027. Our quarter is the full year less the nine months reported – one number, built line by line in the "
                 "first deep dive (Q4 2025 moved by the Q3 2026 change in local currency and the further strengthening of the krone). Consensus for the quarter is "
                 "public on the company's website (Modular Finance, seven contributors).",
    deep_dives=[
        dict(title=f"2026 is nine months reported plus one quarter: Q4E revenue NOK {_fmt(_Q4['rev'])}m, EBITDA after leases NOK {_fmt(_Q4['ebitdaal'])}m",
             question="What does the fourth quarter have to show for our 2026E, and how much of it is the krone?",
             text=["The first forecast year is no longer a driver-based full year: it is the nine months SATS has reported (revenue NOK 4 249m, EBITDA 1 674m, "
                   "net profit 435m) plus an explicit Q4 2026E. Each country's Q4 2025 revenue is moved by its Q3 2026 growth in local currency and by the change "
                   "in the NOK translation rate from Q4 2025 to October-November 2026. The krone strengthened again: Sweden's revenue translates at 0.888 of last year's "
                   "rate against 0.929 in Q3, so Q4 reported growth is lower than Q3's although local growth is the same.",
                   f"Cost lines are Q4 2025 moved by their Q3 2026 change and the same extra translation effect. Q4E EBITDA after leases is NOK {_fmt(_Q4['ebitdaal'])}m "
                   f"(Q4 2025: 224) against a consensus EBITDA before IFRS 16 of 246; revenue {_fmt(_Q4['rev'])} against 1 419; net profit {_fmt(_Q4['np'])} against 141. "
                   "The 2026 drivers in the workbook (price/mix, members per club, cost inflation, cost shares) are solved so that the model's 2026E equals these "
                   "figures; the case audit checks it (C1)."],
             exhibits=[dict(kind="table", wide=True, title="Q4 2026E revenue by country – Q4 2025 × Q3 2026 local growth × the Q4 translation change (NOKm)",
                            headers=["Country", "Q4 2025", "Q3 2026 y/y reported", "Q3 FX ratio", "Local growth", "Q4 FX ratio", "Q4 2026E"],
                            rows=[[c, _fmt(_S._Q4_25["rev"][c]), f"{_S._Q3_GROWTH[c] - 1:+.1%}", f"{_S._FX_Q3[c]:.4f}", f"{_S._Q3_GROWTH[c] / _S._FX_Q3[c] - 1:+.1%}",
                                   f"{_S._FX_Q4[c]:.4f}", _fmt(_c[c])] for c in ("Norway", "Sweden", "Finland", "Denmark")]
                            + [["Group", "1 428", "+2.4%", "", "", "", _fmt(_Q4["rev"])]],
                            source="SATS ASA Q4 2025 report (Q4 2025) and Q3 2026 report (country pages); Yahoo Finance FX (SEK/NOK, EUR/NOK, DKK/NOK averages); case estimate (EST)",
                            date=D3, left=(0,), note="FX ratio = average NOK per unit in the 2026 period ÷ the same quarter of 2025; Q4 2026 = 1 Oct-2 Dec, held for December (EST)."),
                       dict(kind="table", wide=True, title="2026E = nine months reported + Q4E, against consensus (NOKm)",
                            headers=["Line", "9M 2026 reported", "Q4 2026E", "2026E", "Q4 2025", "Consensus Q4 2026E", "Consensus 2026E"],
                            rows=[["Revenue", "4 249", _fmt(_Q4["rev"]), _fmt(4249 + _Q4["rev"]), "1 428", "1 419", "5 668"],
                                  ["Personnel expenses", "(1 550)", f"({_fmt(_Q4['pers'])})", f"({_fmt(1550 + _Q4['pers'])})", "(565)", "not available", "not available"],
                                  ["Other operating expenses", "(916)", f"({_fmt(_Q4['oth'])})", f"({_fmt(916 + _Q4['oth'])})", "(291)", "not available", "not available"],
                                  ["EBITDA (IFRS 16)", "1 674", _fmt(_Q4["ebitda"]), _fmt(1674 + _Q4["ebitda"]), "534", "540", "2 214"],
                                  ["Lease cost (IFRS 16 impact; cash 913 in 9M)", "(909)", f"({_fmt(_Q4['lease'])})", f"({_fmt(909 + _Q4['lease'])})", "(310)", "–", "–"],
                                  ["EBITDA after leases (= before IFRS 16)", "765", _fmt(_Q4["ebitdaal"]), _fmt(765 + _Q4["ebitdaal"]), "224", "246", "1 010"],
                                  ["Net profit", "435", _fmt(_Q4["np"]), _fmt(435 + _Q4["np"]), "121", "141", "577"]],
                            source=Q3 + "; SATS ASA Q4 2025 report; consensus published by SATS (Modular Finance, 7 contributors, 19 Nov 2026); case estimate (EST)",
                            date=D3, left=(0,), note="9M lease cost = EBITDA less the EBITDA before IFRS 16 of the three reported quarters (217 + 313 + 235 = 765), so the model and the quarter "
                                 "preview carry the same Q4; the company prints 764 for 9M (rounding) and cash lease payments were 913.")],
             into_model=[("Price/mix and members per club 2026E", f"solved: Norway {_S.FIT26['priceA']:+.1%} / {_S.FIT26['lflA']:+.1%}, Sweden {_S.FIT26['priceB']:+.1%} / "
                                                                 f"{_S.FIT26['lflB']:+.1%}, Finland & Denmark {_S.FIT26['priceC']:+.1%} / {_S.FIT26['lflC']:+.1%}", "Drivers | b_px, b_lfl"),
                         ("Fixed-cost inflation 2026E", f"{_S.FIT26['cpi']:+.1%} in reported NOK (solved from the lease payments)", "Drivers | b_cpi"),
                         ("Variable cost shares (all years)", f"personnel {_S.FIT26['pers_var']:.1%} of revenue (11.2%), other {_S.FIT26['oth_var']:.1%} (8.7%)", "Drivers | b_pers_var, b_oth_var")]),
        dict(title="From 30 September to the year end: net debt and equity roll from the reported balance sheet",
             question="Does the forecast balance sheet start where SATS's own balance sheet ends?",
             text=[f"It does now. Net debt (borrowings incl. accrued interest less cash) was NOK 1 065m on 30 Sep 2026. Q4E free cash flow after leases, capex and "
                   f"interest is NOK {_fmt(_Q4['fcf'])}m (Q4 2025 operating cash flow of 656 moved by the change in EBITDA); buybacks after 30 September are NOK "
                   f"{_S.BB_OCT_NOV:.0f}m in October-November (the completed programme) and NOK {_S.BB_DEC:.0f}m in December (EST, the new programme pro rata). "
                   f"2026E net debt is therefore NOK {_fmt(_S.NIBD26_TARGET)}m and equity NOK {_fmt(1355 + _Q4['np'] - _S.BB_OCT_NOV - _S.BB_DEC)}m.",
                   "The workbook rolls 2026 from 31 Dec 2025 with full-year flows, so the items it cannot see are entered one by one (Inputs section 7): dividends and "
                   "buybacks paid in 2026, equity movements outside profit, and the cash outside the model's free cash flow – FX translation of the SEK/EUR borrowings, "
                   "own shares sold to employees and the gap between the driver-based free cash flow and the cash reported. In the valuation the Q4E cash that the "
                   f"stub does not value enters the EV bridge (NOK {_S.Q4_CASH_ADJ:.0f}m, EST); without it: {_w('No Q4 2026E cash in the EV bridge (Oct-Nov buybacks only)')}."],
             exhibits=[dict(kind="table", wide=True, title="Q4E cash is counted once: the stub values December, the EV bridge the rest (NOKm)",
                            headers=["Item", "NOKm", "How"],
                            rows=[["Q4 2026E free cash flow after leases, capex and interest (EST)", _fmt(_Q4["fcf"]), "Q4 2025 cash flow from operations 656 + ΔEBITDA − leases − capex − interest"],
                                  ["– valued by the DCF stub (29 of 365 days of FY2026E FCFF)", f"{_S.STUB * _S.FCFF_2026_MODEL:.1f}", f"{_S.STUB:.4f} × {_S.FCFF_2026_MODEL:.1f}"],
                                  ["– added in the EV bridge (Inputs other claims, before the buybacks)", f"{_S.Q4_CASH_ADJ:.1f}", "the rest of Q4E"],
                                  ["Q4E share of FY2026E FCFF", f"{_Q4['fcf'] / _S.FCFF_2026_MODEL:.0%}", "seasonal: NWC is lowest from November to May (Q3-26 p5)"]],
                            source=Q3 + "; SATS ASA Q4 2025 report; case model", date=D3, left=(0, 2)),
                       dict(kind="waterfall", title="Net debt excl. leases, 30 Sep 2026 → 31 Dec 2026E (NOKm)",
                            labels=["30 Sep 2026", "Q4E free cash flow", "Buybacks Oct-Nov", "Buybacks Dec (EST)", "31 Dec 2026E"],
                            values=[1065, -round(_Q4["fcf"]), round(_S.BB_OCT_NOV), round(_S.BB_DEC), round(_S.NIBD26_TARGET)], totals=[0, 4],
                            source=Q3 + " (balance sheet p13); NewsWeb 687923, 687949; case estimate (EST)", date=D3),
                       dict(kind="table", title="The first-year items that make the workbook's 2026E land on the reported balance sheet (NOKm)",
                            headers=["Item", "NOKm", "Source"], rows=_fy_rows,
                            source=Q3 + "; model_builder/sats_data.py (first-forecast-year bridge)", date=D3, left=(0, 2), wrap=True)],
             into_model=[("Inputs 7 – first forecast year", f"dividends 271, buybacks {_S.BB_FC1:.0f} (of which {_S.BB_DEC:.0f} after the share count), other equity 109, "
                                                            f"cash outside FCFF {_S.MARKET['other_cf_fc1']:.1f}, net financial {_S.NETFIN_FC1:.1f}", "Inputs | div_fc1, bb_fc1, other_cf_fc1"),
                         ("EV bridge – other claims", f"{_S.MARKET['other_adj']:+.1f} = Q4E cash not in the stub {_S.Q4_CASH_ADJ:.1f} − Oct-Nov buybacks {_S.BB_OCT_NOV:.0f}", "Inputs | other_adj"),
                         ("Leverage target", "1.1x NIBD / EBITDA after leases (the company's 1.1x for four quarters; range 1.0-2.0x)", "Drivers | lev_t")]),
        dict(title="The cost of capital, rebuilt by the house rules: WACC 8.55%",
             question="The review of the Europris case found a discount rate picked from the favourable end. Which end is SATS's?",
             text=["Three inputs changed, in opposite directions. The beta now comes from the four listed fitness-club operators, each regressed on its own home "
                   "index over five years of monthly returns (n = 61), Blume-adjusted and unlevered at its debt excluding leases: median 0.88, relevered 1.00 – "
                   "higher than the second edition's 0.81, which took Yahoo betas of four fitness operators and four Nordic retailers. SATS's own beta (0.69, "
                   "standard error 0.34, R² 6%) is shown and not used.",
                   "The risk-free rate is Norway's 10-year yield on the valuation date (Norges Bank, 4.217% on 2 Dec 2026) with the three-month average (4.443%) as "
                   "a sensitivity. The size premium follows ANALYSE.md's table: 0% for equity above NOK 5bn (SATS NOK 8.9bn). The first two editions used 1.0%; "
                   f"that is not the table (it is the survey's mean, PwC/FFN 2025 table 4.3.3; the median in fig. 4.3.2 is 0.0 %), so it moves to a what-if "
                   f"({_w('Size premium 1.0% (the first and second editions)')}) and the choice is left to the author.",
                   "Two checks. At beta 1 the house cost of equity is 4.217 % + 5.0 % = 9.2 %, above the 8.0-9.0 % PwC/FFN 2025 reports for a liquid beta-1 Oslo "
                   "share – the discount rate is not taken from the favourable end. The peer betas are unlevered on debt excluding leases and SATS is relevered at "
                   "15 % debt excluding leases (lease liabilities 4 961 against equity 8 868); the peers' lease intensities were not collected, so a lease-consistent "
                   "beta (the Norwegian method) is not applied – an open assumption."],
             exhibits=[dict(kind="table", wide=True, title="Peer betas – OLS on each home index, 5y monthly to 30 Nov 2026",
                            headers=["Peer", "Index", "Raw beta (s.e.)", "n", "R²", "D/E ex leases", "Unlevered, Blume", "2y weekly (s.e.)"],
                            rows=_peer_rows,
                            source="Yahoo Finance adjusted closes (examples/SATS/data/betas_monthly_2026-11-30.csv); case regressions; D/E: equity-research-engine comps (Yahoo balance sheets)",
                            date=D3, left=(0, 1), note="Blume = 0.67 × raw + 0.33; unlevered = Blume ÷ (1 + (1 − tax) × D/E). Relevered at the target D/V of 15%: 1.00."),
                       dict(kind="table", title="The DCF and the target over the cost-of-capital choices (what-if runs)",
                            headers=["Choice", "DCF per share", "12m target", "Rating"], rows=_wacc_rows,
                            source="model_builder/whatif_runs_sats.json (Excel, one input at a time)", date=D3, left=(0,))],
             into_model=[("Risk-free rate", "4.217% (2 Dec 2026); 3-month mean 4.443% as a what-if", "WACC | rf"),
                         ("Beta", "median unlevered 0.88 of four fitness operators, relevered 1.00", "WACC | bu_med"),
                         ("Size premium", "0% (ANALYSE.md 1.2); 1.0% as a what-if", "WACC | size")]),
        dict(title="Price against cost: every country lifted revenue per member faster than costs in Q3 2026",
             question="Operating leverage is the thesis. Did the quarter show price running ahead of cost in each country, or only in Norway?",
             text=["Revenue per member rose 6-7% currency adjusted in all four countries in Q3 2026 (Norway +7% reported; Sweden, Finland and Denmark −2% reported on the "
                   "stronger krone). Country EBITDA before IFRS 16 rose 9% in Norway, 17% in Sweden, 18% in Finland and 86% in Denmark; group EBITDA before IFRS 16 "
                   "rose from NOK 192m to 235m.",
                   "The bridge by country shows where the NOK 43m came from: Norway and Sweden NOK 16-17m each, Denmark NOK 8m after the VAT-driven price "
                   "increase, Finland NOK 3m. Sweden's margin reached 24% (20%), still below Norway's 30%."],
             exhibits=[dict(kind="waterfall", title="EBITDA before IFRS 16, Q3 2025 → Q3 2026 by segment (NOKm)", labels=["Q3 2025", "Norway", "Sweden", "Finland", "Denmark", "Group", "Q3 2026"],
                            values=[192, 16, 17, 3, 8, -1, 235], totals=[0, 6], source=Q3 + ", note 2 (segment EBITDA before IFRS 16)", date=Q3D),
                       dict(kind="bar", title="Country EBITDA margin before IFRS 16, Q3 2025 vs Q3 2026", x=["Norway", "Sweden", "Finland", "Denmark"],
                            series=[("Q3 2025", [0.296, 0.200, 0.100, 0.062]), ("Q3 2026", [0.299, 0.238, 0.125, 0.116])], unit="%", source=Q3 + ", country pages", date=Q3D),
                       dict(kind="bar", title="Country EBITDA before IFRS 16 by quarter (NOKm, before group overhead)", stacked=True,
                            x=["Q4 24", "Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26"],
                            series=[("Norway", [165, 180, 222, 172, 184, 198, 248, 187]), ("Sweden", [74, 74, 99, 89, 92, 82, 120, 105]),
                                    ("Finland", [17, 11, 19, 12, 16, 11, 19, 15]), ("Denmark", [12, 12, 14, 9, 26, 22, 16, 16])],
                            source="SATS ASA interim reports Q4 2025-Q3 2026, country pages", date=Q3D, note="Q2 is the seasonally strongest quarter."),
                       dict(kind="table", title="Group cost lines, Q3 2026 vs Q3 2025 and nine months (NOKm)", headers=["Line", "Q3 2026", "Q3 2025", "y/y", "9M 2026", "9M 2025", "y/y"],
                            rows=[["Revenue", "1 324", "1 293", "+2% (+7% cc)", "4 249", "4 081", "+4%"], ["Cost of goods sold", "(34)", "(35)", "−3%", "(109)", "(109)", "0%"],
                                  ["Personnel expenses", "(465)", "(461)", "+1%", "(1 550)", "(1 490)", "+4%"], ["Other operating expenses", "(293)", "(295)", "−1%", "(916)", "(908)", "+1%"],
                                  ["Lease payments (instalments + interest)", "(300)", "(311)", "−4%", "(913)", "(932)", "−2%"], ["EBITDA before IFRS 16", "235", "192", "+22%", "764", "647", "+18%"]],
                            source=Q3 + ", income statement and cash flow statement", date=Q3D, left=(0,))],
             into_model=[("Price/mix growth 2027E-2033E", "unchanged: Norway 3.5% falling to 2.5%, Sweden 3.0% falling to 2.5%, Finland & Denmark 2.5%", "Drivers | b_px"),
                         ("Fixed-cost inflation 2027E-2033E", "unchanged: 3.25% in 2027, 3.0% after", "Drivers | b_cpi")]),
        dict(title="Targets against delivery: 90% of the way to the NOK 1.1bn ambition",
             question="The CMD 2025 set an EBITDA-before-IFRS-16 ambition of NOK 1.1bn, 8-12 openings a year, leverage of 1.0-2.0x and a payout above 50%. Where is each one?",
             text=["EBITDA before IFRS 16 has gone from NOK 615m (2023) to 737m (2024), 871m (2025) and 988m in the twelve months to September 2026. Our 2026E is 1 030 "
                   "and 2027E 1 126 against consensus of 1 010 and 1 138: the ambition is reached in 2027 in both.",
                   "Openings are the one target behind plan: the club count fell from 273 to 268 in nine months of 2026 (net −5; the report does not split openings and closures) against 8-12 openings a year from 2027. Fewer "
                   "than five openings in 2027 is a kill criterion."],
             exhibits=[dict(kind="bar", title="EBITDA before IFRS 16: delivered against the mid-term ambition (NOKm)", x=["2023", "2024", "2025", "LTM Q3", "26E ours", "26E cons.", "27E cons.", "Target"],
                            series=[("EBITDA before IFRS 16", [615, 737, 871, 988, 1030, 1010, 1138, 1100])], legend=False,
                            source="SATS ASA annual and interim reports (2023-2025, LTM); case model (2026E, EST); consensus published by SATS (Modular Finance, 19 Nov 2026); CMD 2025", date=D3,
                            note="LTM = FY2025 871 + 9M 2026 764 − 9M 2025 647. Ours = EBITDA after lease payments (cash); the company's APM uses the IFRS 16 impact."),
                       dict(kind="table", title="Company targets against the latest actuals", headers=["Target (source)", "Level", "Latest actual", "Status"],
                            rows=[["EBITDA before IFRS 16 (CMD 2025, Q3 2026 report)", "NOK 1.1bn mid-term", "NOK 988m LTM Q3 2026 (90%)", "on track"],
                                  ["Club openings (CMD 2025)", "8-12 a year from 2027", "273 → 268 clubs in 9M 2026 (net −5); 18 committed through 2028", "behind, pipeline growing"],
                                  ["Leverage (Q3 2026 report)", "1.0-2.0x net debt / EBITDA before IFRS 16", "1.1x", "at the bottom of the range"],
                                  ["Distribution (Q3 2026 report)", "≥ 50% of net profit; DPS rising", "NOK 643m vs net profit 435m (148%) in 9M 2026", "above"]],
                            source="SATS CMD 2025; " + Q3, date=Q3D, left=(0, 1, 2, 3))],
             into_model=[("Openings 2027E-2028E", "+7 / +8 net – the lower end of 8-12 less closures", "Drivers | net")]),
    ],
    competition={
        "Norway": dict(intro="SATS is the premium price leader; Fresh Fitness is its own low-cost flank. EVO (unstaffed, 24/7) is the low-cost challenger in the cities.",
                       rows=[("SATS", "Premium, group training", "117 clubs (Q3 2026)", "NOK 450-1 000 by tier and club", "12 months or none", Q3 + "; sats.no", Q3D),
                             ("Fresh Fitness (SATS)", "Low-cost", "42 clubs (Q2 2026)", "NOK 299-399", "None", "SATS Q2 2026 presentation; freshfitness.no", "Aug 2026"),
                             ("EVO Fitness", "Low-cost, 24/7, unstaffed", "~75 (EST)", "NOK 249-399", "None", "evofitness.no; klikk.no price comparison", "Aug 2025"),
                             ("Actic", "Mid-market", "Norway sold 2025", "n.a.", "n.a.", "Affärsvärlden", "2025")],
                       prices=[("SATS regional", 749), ("SATS one club", 649), ("Fresh Fitness", 349), ("EVO", 349)],
                       price_source="klikk.no price comparison (Aug 2025) and the operators' websites; list prices for a comparable monthly membership",
                       price_note="List prices are indicative and not like-for-like: tiers, binding periods and start fees differ. Not re-collected for this edition.",
                       takeaway="The premium is about 2x the low-cost price; Norway's ARPM still rose 7% in Q3 2026, so the premium holds.",
                       date="Aug 2025-Oct 2026 (by row)"),
        "Sweden": dict(intro="The contested market: Nordic Wellness and Fitness24Seven add capacity every year and Sweden's country margin (24% in Q3) is below Norway's (30%).",
                       rows=[("SATS", "Premium, group training", "91 clubs", "SEK 499-799", "12 months or none", Q3 + "; sats.se", Q3D),
                             ("Nordic Wellness", "Mid / low-cost", "450+ clubs; targets 600 by 2030", "SEK 299-699", "12 months", "nordicwellness.se; Börskollen", "Aug 2025"),
                             ("Fitness24Seven", "Low-cost, 24/7", "280+ clubs (5 countries)", "SEK 199-399", "None", "fitness24seven.com; job postings", "Jul 2026"),
                             ("Actic", "Mid-market", "~100 clubs, shrinking", "n.a.", "n.a.", "Affärsvärlden", "2025")],
                       prices=[("SATS", 699), ("Nordic Wellness", 499), ("Fitness24Seven", 299)],
                       price_source="Börskollen (Aug 2025), subger.com (Mar-Jul 2026), operators' websites", price_note="Indicative list prices, SEK per month; not like-for-like.",
                       takeaway="We model 3% price growth in Sweden in 2027-28 and 2.5% after, and let utilisation (members per club +5% y/y in Q3 2026) do the work.",
                       date="Aug 2025-Oct 2026 (by row)"),
        "Finland and Denmark": dict(intro="Small segments (9% and 10% of revenue) with thin margins; Denmark's VAT change of 2026 is the regulatory precedent.",
                                    rows=[("ELIXIA (SATS)", "Premium", "32 clubs, Finland; Pirkkala opens 9 Jan 2027", "EUR 60-100", "12 months or none", Q3 + "; elixia.fi; ELIXIA release 24 Nov 2026", D3),
                                          ("SATS Denmark", "Premium", "28 clubs, Greater Copenhagen", "DKK 450-650", "12 months or none", Q3 + "; sats.dk", Q3D),
                                          ("PureGym / Fitness World", "Low-cost", "#1 in Denmark", "n.a.", "n.a.", "puregym.dk", "2025"),
                                          ("Fitness24Seven, Fressi", "Low-cost / mid", "largest chains in Finland", "n.a.", "n.a.", "operators' websites", "2025")],
                                    takeaway="Both countries earn 11-13% country margins (9M 2026); the model keeps price/mix at 2.5% a year from 2027.",
                                    date="2025-Dec 2026 (by row)"),
    },
    macro=dict(columns=["Norway", "Sweden"], date="Sep-Dec 2026 (by row)",
               rows=[("Policy rate", "4.50% (Oct 2026)", "1.75% (Sep 2026)", "Norges Bank; Riksbank (not re-read for this edition)", "Oct 2026"),
                     ("CPI 2026E / 2027E", "3.3% / 2.6%", "1.5% / 2.1% (KPIF)", "Norges Bank MPR 3/26; Riksbank MPR Sep 2026", "Sep 2026"),
                     ("Wage growth 2026E / 2027E", "4.4% / 4.0%", "3.5% / 3.4%", "Norges Bank MPR 3/26; Konjunkturinstitutet", "Sep 2026"),
                     ("10-year government bond", "4.217% (2 Dec 2026); 3m mean 4.443%", "–", "Norges Bank (GOVT_GENERIC_RATES)", "2 Dec 2026"),
                     ("NOK per SEK / EUR, Q4 to date vs Q4 2025", "SEK −11%, EUR −10%", "–", "Yahoo Finance FX", "2 Dec 2026"),
                     ("SATS ARPM growth, Q3 2026 (currency adjusted)", "+7%", "+6%", Q3, Q3D)],
               bullets=["**Wages → personnel costs (37% of revenue):** Norwegian wage growth of 4.4%/4.0% on ~60% of the fixed base is why fixed-cost inflation is 3.25% in 2027 and 3.0% after.",
                        "**The krone → reported NOK:** ~53% of revenue and costs are in SEK, EUR and DKK. The model is in reported NOK, so 2026E carries the stronger krone in revenue and cost alike (fixed-cost inflation −2.6% reported).",
                        "**Bond yield → discount rate:** the 10-year yield fell from 4.682% (7 Oct, Norges Bank; the second edition used 4.71%) to 4.217% (2 Dec); with the size premium at the house table's 0% the WACC is 8.55%.",
                        "**CPI → rent:** leases are CPI-indexed; nine-month lease payments fell 2% on the stronger krone and fewer clubs."]),
    sources=[("SATS ASA interim reports Q4 2019-Q3 2026 (satsgroup.com / MFN)", "History, 9M 2026, balance sheet 30 Sep 2026, shares, KPIs, targets, pipeline; Q4 2025 for the Q4E build", "27 Oct 2026 (Q3 2026)"),
             ("Oslo Børs NewsWeb (SATS announcements 28 Oct-3 Dec 2026)", "Buyback completed (687923), new NOK 300m programme (687949), status (687182), insider sales (685734, 685830, 686231)", "1 Dec 2026"),
             ("SATS ASA Capital Markets Day 2025", "Mid-term ambition, openings, capex per club, payback", "2025"),
             ("Consensus published by SATS (Modular Finance, 7 contributors)", "Revenue, EBITDA, EBITDA before IFRS 16, net profit, members for Q4 2026E-2027E; mean target price", "19 Nov 2026 (read 3 Dec)"),
             ("Yahoo Finance via yfinance", "SATS and index closes, peer closes for the betas, FX, EPS consensus (5 analysts), recommendation split", "3 Dec 2026"),
             ("equity-research-engine comps run (Yahoo Finance data)", "Peer market caps, EVs and lease-adjusted multiples, D/E ex leases", "3 Dec 2026"),
             ("Norges Bank", "10-year government bond yield 4.217% (2 Dec 2026) and the 3-month mean", "2 Dec 2026"),
             ("SATS financial calendar (satsgroup.com)", "Q4 2026 report 9 Feb 2027, annual report 18 Mar, AGM 13 Apr 2027", "3 Dec 2026"),
             ("ELIXIA press release (mynewsdesk)", "ELIXIA Pirkkala opens 9 Jan 2027; Linnainmaa expansion", "24 Nov 2026"),
             ("Norges Bank MPR 3/26, Riksbank MPR Sep 2026, Konjunkturinstitutet", "Policy rates, CPI and wage forecasts", "Sep-Oct 2026"),
             ("PwC/NFF Risikopremien 2025; ANALYSE.md 1.2", "Market risk premium, size premium table, long-term growth", "2025"),
             ("Operators' websites; klikk.no, Börskollen, subger.com price comparisons; Affärsvärlden", "Competitor clubs and indicative prices (first-edition observations)", "Aug 2025-Jul 2026"),
             ("Case model (examples/SATS/SATS_ASA_DCF_Model.xlsx, model_builder/sats_data.py)", "Every estimate, scenario, sensitivity and valuation figure", D3)],
    revision_notes=["2026E = nine months reported + Q4E (one Q4 number): revenue 5 683 (5 714), EBITDA after leases 1 030 (1 001), net profit 582 (564).",
                    "EPS now on the weighted-average share count, as SATS and consensus report it (history restated to the reported EPS): 2026E 2.98, 2027E 3.57.",
                    "Margin capped after the review: EBIT adj. margin 15.0 % in 2033 (the drivers give 16.5 %; second edition 15.9 %).",
                    "Variable personnel and other-opex shares re-based to 2026E (12.6% and 8.8% of revenue from 11.2% and 8.7%) for every year; fixed-cost inflation 2026E −2.6% in reported NOK (lease cost on the company's APM basis).",
                    "Year-end 2026 clubs 268 (270): no opening or closure announced for Q4; 2027-2033 openings unchanged.",
                    "Cost of capital: rf 4.217% (4.71% in the second edition), beta from four fitness operators on home indices (relevered 1.00 vs 0.81), size premium 0% (1.0%): WACC 8.55% (9.06%).",
                    "Market data: price NOK 46.45 (2 Dec 2026 close), 190.9m shares (192.1m), consensus of 19 Nov 2026, peers of 3 Dec 2026; leverage target 1.1x (1.25x); "
                    "the 12-month dividend in the target is the rest of FY2026 plus half of FY2027."],
    reverse_text=["The price implies a final-year EBIT margin before IFRS 16 of 12.4 % – below the 14.3 % of 2026E (nine months reported) and close to 2025's 11.7 %. "
                  "Our 15.0 % (capped; the drivers give 16.5 %) is the operating-leverage view; the gap is 2.6 points.",
                  "Solved on the discount rate instead, the price implies a WACC of 10.0 % against our 8.55 %.",
                  "The gate asks for a 1pp gap on at least one driver and 10 % between DCF and price; both are met (valuation page)."],
    data_map=[("Largest shareholders", "Not collected", "satsgroup.com loads the table dynamically; the 2025 annual report's top-20 list was not retrieved"),
              ("Quarterly history by segment, Q4 2024-Q3 2026", "Collected", "interim reports (key figures, note 2, country pages)"),
              ("Q4 2026E by country and cost line", "Built", "Q4 2025 × Q3 2026 local growth × FX (first deep dive), EST"),
              ("Consensus by line (revenue, EBITDA, EBITDA before IFRS 16, net profit, members; Q4 2026E, 2026E, 2027E)", "Have", "published by SATS (Modular Finance, 7 contributors, 19 Nov 2026)"),
              ("Peer betas on home indices with standard errors", "Collected", "own regressions on Yahoo adjusted closes (data/betas_monthly_2026-11-30.csv)"),
              ("Price study (list prices over time, competitor screen)", "Not re-collected", "the first-edition observations (Aug 2025-Jul 2026) are reused with their dates"),
              ("Forward P/E history on consensus", "Missing", "Bloomberg/FactSet; replaced by trailing multiples on year-end prices")],
    flips=[f"Size premium 1.0 % as in the first two editions: {_w('Size premium 1.0% (the first and second editions)')}; with the 3-month risk-free rate as well: "
           f"{_w('Risk-free 3-month average and size premium 1.0%')}. SATS's own beta instead of the peers': {_w(_OWNB)}. WACC 10.5 %: {_w('WACC 10.5%')}.",
           f"Price/mix 1pp a year lower from 2027: {_w('Price/mix -1pp a year from 2027')}; members per club 1pp a year lower: "
           f"{_w('Like-for-like volume -1pp a year from 2027')}; price/mix 0.5pp lower and cost inflation 0.5pp higher: {_w('Price/mix -0.5pp and cost inflation +0.5pp from 2027')}. "
           "A BUY needs a target of about 51.4 (total return ≥ Ke + 5pp).",
           f"Margin: flat at 12.5 % from 2027 {_w('Margin flat at 12.5% from 2027')}; flat at 2026E's 14.35 % {_w('Margin flat at the 2026E level (14.35%) from 2027')}; "
           f"fixed personnel costs at wage growth {_w(_WAGE)}; no operating leverage {_w('All costs variable (no operating leverage)')}.",
           f"Margins at the last three years' mean (stress #4, the deep bear): {_S4}. RONIC = WACC: {_w('RONIC = WACC (growth creates no value in the TV)')}; "
           f"no new clubs from 2027: {_w('No new clubs from 2027 (net openings = 0)')}.",
           "The stress test's segment build (revenue mode 1) gives a SELL; it is not calibrated to 2026E (rent 22.6 % of revenue against 21.1 %), so it is not a "
           "test of this case and is reported as it comes out (stress table)."],
    unknowns=["Churn by membership tier and the share of members with group training – the company gives growth rates, not levels.",
              "How the krone moves in December and Q1 2027: Q4E holds the 1 Oct-2 Dec average; each 1% on SEK/EUR/DKK is ~NOK 8m of quarterly revenue (Q4E foreign revenue NOK 757m).",
              "The size of December's buybacks under the new programme (EST NOK 65m) and whether the programme is used in full by April 2027.",
              "Why the Chief People & Operation Officer sold 738 000 shares in November, about two-thirds of the holding (the notices give no reason).",
              "Whether the 2027 buybacks the 1.1x leverage target implies (NOK 636m EST, about 12m shares) get an AGM mandate – the running programme is NOK 300m / 10m shares.",
              "Peers' lease intensities (for a lease-consistent beta) and their own reports' margins – the peer figures are the engine's Yahoo data.",
              "How much of the 6-7% currency-adjusted ARPM growth is list price and how much is mix (tiers, add-ons) – the price tracker was not updated.",
              "Peer unit economics on a consistent basis (members, revenue per member, cost per club) – available to the sell side through Visible Alpha."],
    whatif_cited=_CITED,
    peer_value_table=True,
    valuation_lead="Fair value is 70 % DCF and 30 % peer multiples, rolled forward twelve months. The peer value moves with the group: fitness only "
                   "66.9, Nordic retail only 56.2, all eight 59.9 (the leg used); with the Nordic set alone the target is 61.",
    valuation_exhibits=[
        dict(kind="table", wide=True, title="The terminal margin carries the case: DCF and target for each 2033 EBIT adj. margin path (what-if runs)",
             headers=["2033 EBIT adj. margin – path", "2033 margin", "DCF per share", "12m target", "Rating"], rows=_mrows,
             source="model_builder/whatif_runs_sats.json (Excel, one change at a time on the base)", date=D3, left=(0,),
             note="Glide = a straight line from 2027E's 14.85 % to the 2033 level; flat = held from 2027. The price implies 12.4 % (reverse DCF). Peers' lease-adjusted "
                  "LTM EBIT margins: Life Time 13.5 %, The Gym Group 5.2 %, Basic-Fit 4.8 % (Planet Fitness 29.8 %, a franchisor); fitness median 9.4 %."),
        dict(kind="table", wide=True, title="From the first build of 3 Dec to this edition (after the review): each change measured",
             headers=["Step", "DCF", "Target unrounded", "Target", "What moved"], rows=_RB,
             source="Case model (DCF sheet, Excel what-if 'Margin path uncapped'); the target formula (70/30, × (1 + Ke 9.24 %) − 12-month dividend)",
             date=D3, left=(0, 4)),
        dict(kind="table", title="DCF bridge, second edition (2 Nov) → third edition (3 Dec): each change measured, cumulative",
             headers=["Step", "DCF per share", "Change", "WACC", "Ke"], rows=_brow,
             source="Python replica of the workbook DCF (verify_dcf.py functions) run on the second- and third-edition data modules; examples/SATS/data/bridge_2026-12-03.json",
             date=D3, left=(0,), note=f"The 2026E step books 9M + Q4E with the 2027-33 cost shares of the second edition; the next step re-bases those shares, so read the two together "
                                      f"({_s26:+.2f}). The end point equals the Excel DCF (verify_dcf.py: Python = Excel)."),
    ],
)
