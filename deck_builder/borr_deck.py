"""Borr Drilling Limited – narrative for the research report (first edition, 29 November 2026). Numbers on the pages come from the Excel model;
model-derived figures in the text below are read from model_builder/borr_data.py (the rig-by-rig build the workbook is driven by), so the text,
the model and the quarter preview show the same numbers. Facts are from Borr's 20-F reports 2019-2025, the 6-K interim reports, releases,
presentations and fleet status reports to 20 Nov 2026, SEC Schedules 13D/13G and Form 4, Oslo Børs NewsWeb, and the open sources in
examples/BORR/data/KILDER.md and FORSTAAELSE.md. The model is in USD; [[NOK]] marks a figure that really is in Norwegian kroner (the report's
last pass turns the template's NOK labels into USD). Only the `report` key is used by build_report.py."""
import json as _json
import os as _os
import statistics as _st

import borr_data as E

Q3 = "Borr Q3 2026 interim report (6-K, 18 Nov 2026)"
Q3R = "Borr Q3 2026 earnings release (6-K, 20 Nov 2026)"
FSR = "Borr Fleet Status Report, 18 Nov 2026"
F25 = "Borr 20-F 2025 (26 Mar 2026)"
CALL = "Borr Q3 2026 call, 19 Nov 2026 (Investing.com transcript)"
D = "29 Nov 2026"

_V, _VB, _VU = E._V, E._VB, E._VU
_b, _rows = _V["b"], _V["rows"]
_bb, _bu = _VB["b"], _VU["b"]
_be = E.breakeven("base", 2027)
_be28 = E.breakeven("base", 2028)
_beb = E.breakeven("bear", 2027)
_ret = E.returns("base")
_lev = E.leverage_arith()
_W = E._W
_KE = E._wacc()[1]
_peer_med = _st.median([pz[5][0] for pz in E.PEERS])
_sh_dil = E.MARKET["shares"] + E.MARKET["dilutive"]
_bridge = -(E.MARKET["debt_q"] - E.MARKET["cash_q"]) + E.MARKET["associates_q"] + E.MARKET["other_adj"]
_peer_val = (_peer_med * _b["ebitda"][0] + _bridge) / _sh_dil
_repl_tv, _d_repl = E._replacement(_b, _W)
_repl_ps = (_V["pv"] + _repl_tv / (1 + _W) ** (E.STUB + 6.5) + _bridge) / _sh_dil
_parity = E.newbuild_parity()
_nav = {x[0]: x[5] for x in E.NAV}


def _f(x, n=0):
    return f"{x:,.{n}f}".replace(",", " ")


def _pc(x, n=1):
    return f"{x * 100:.{n}f} %"


def _u(x, n=2):
    return f"USD {x:.{n}f}"


try:                                     # the what-if runs (model_builder/whatif_borr.py, Excel) – read when present
    _WI = _json.load(open(_os.path.join(_os.path.dirname(E.__file__), "whatif_runs_borr.json"), encoding="utf8"))
except (OSError, ValueError):
    _WI = {}


try:
    _ST = {x["tag"]: x for x in _json.load(open(_os.path.join(_os.path.dirname(E.__file__), "stress_borr.json"), encoding="utf8"))}
except (OSError, ValueError):
    _ST = {}
_st4 = next((x for t, x in _ST.items() if t.startswith("#4")), {}).get("dcf")


def _wiv(tag, key="dcf"):
    v = next((x for t, x in _WI.items() if t.startswith(tag)), None)
    return v[key] if v else None


def _wis(tag, key="dcf", n=2):
    v = _wiv(tag, key)
    return "n.a." if v is None else f"{v:.{n}f}"


_tp = _wiv("Base case", "tp") or 2.5
_firm_rate = sum(r[5] * (r[9] or 0) for r in E.FLEET if r[7] == "op") / sum(r[5] for r in E.FLEET if r[7] == "op" and r[9])
_cover_ours = E.FIRM27 / (E.N_RIGS * 365)
_cover_used = _b["op_days"][1] / (E.N_RIGS * 365)
_icr = {k: [r.get("icr") for r in v["rows"]] for k, v in (("base", _V), ("bear", _VB), ("bull", _VU))}
_eqr = {k: [r.get("equity_ratio") for r in v["rows"]] for k, v in (("base", _V), ("bear", _VB), ("bull", _VU))}
_liq = {k: [r.get("liquidity") for r in v["rows"]] for k, v in (("base", _V), ("bear", _VB), ("bull", _VU))}
_levr = {k: [r.get("lev") for r in v["rows"]] for k, v in (("base", _V), ("bear", _VB), ("bull", _VU))}
_new_sh = E.SCN["bear"]["equity_raise"]["usd"] / (E.PRICE_USD * 0.85)
_pw = 0.25 * _VB["ps"] + 0.50 * _V["ps"] + 0.25 * _VU["ps"]

CT = dict(
    cover_title="Borr Drilling – a levered claim on jack-up day rates",
    cover_dates="Share price of 27.11.26 (NYSE close); first edition after the Q3 2026 report (29.11.26)",
    mgmt=[("BM", "CEO – Bruno Morand", "CEO since 1 Sep 2025 (Chief Commercial Officer before)"),
          ("MV", "CFO – Magnus Vaaler", "CFO since Dec 2020, joined 2018"),
          ("PS", "Executive Chair – Patrick Schorn", "CEO Sep 2020-Aug 2025")],
    risks=[("Day rates on open days", "48 % of 2027 is not contracted; ±10 % on the open-day rate moves the DCF by ~USD 3 a share.", 3, 3),
           ("Debt service", "~USD 200m of cash interest and ~USD 102m a year of amortisation from July 2027 on ~USD 2.3bn of net debt.", 3, 3),
           ("Middle East", "Suspensions in 2024 and 2026; four rigs fewer active in the region; the Aramco tender is still open.", 2, 2),
           ("Mexico", "Pemex owes suppliers ~USD 23bn; Borr's receivables are USD 336m.", 2, 2),
           ("Prospector 5", "USD 200m hull claim not confirmed received; four people died; DNV investigation ongoing.", 2, 2)],
    skip_guide=True,
)

CT["report"] = dict(
    kind="Initiation after the Q3 2026 report",
    title="The rigs earn their opex, not yet their debt: the share prices a recovery our base case does not reach",
    relabel=[("EBITDA after leases margin", "EBITDA margin"), ("EV / EBITDA after leases", "EV / EBITDA"), ("NIBD / EBITDA after leases", "NIBD / EBITDA"),
             ("EBITDA after leases", "EBITDA"), ("EBITDAaL", "EBITDA"), ("OSEBX (rebased)", "S&P 500 (rebased)"),
             ("(multiples at the current share price, pre-IFRS 16 basis)", "(multiples at the current share price; US GAAP, no material leases)"),
             ("free cash flow after lease payments (pre-IFRS 16)", "free cash flow to the firm (US GAAP; no material leases)"),
             ("– of which new locations", "– of which fleet additions"), ("of which new locations", "of which fleet additions"),
             ("– of which like-for-like volume", "– of which rig-days of the existing fleet"), ("of which like-for-like volume", "of which rig-days of the existing fleet"),
             ("Net new locations", "Fleet additions (not used)"), ("Capex per new location", "Capex per new rig (not used)"), ("Fixed-cost inflation", "G&A growth (fixed cost)"),
             ("Margins before IFRS 16", "Margins"), ("Margins by quarter (before IFRS 16)", "Margins by quarter"), ("EBITDA (reported, IFRS 16)", "EBITDA (reported)"),
             ("EBIT adj. (pre-IFRS 16)", "EBIT adj. (operating income before special items)"), (", pre-IFRS 16)", ")"), ("(pre-IFRS 16)", ""),
             ("Lease-adjusted view", "No lease adjustment (US GAAP, leases immaterial)"), ("Lease payments", "Lease payments (none)"), ("Cash flow from operations after leases", "Cash flow from operations"),
             ("EBITDA (EBITDA)", "EBITDA"), ("EBITDA less the lease payments of the period – the pre-IFRS 16 operating cash margin the valuation is built on.",
              "Adjusted EBITDA as Borr defines it (operating income + depreciation + impairment); no material leases under US GAAP."), ("equity NOK ", "equity [[NOK]] "), ("Raw beta (5y monthly)", "Raw beta (2y weekly, home index)")],
    abstract=(f"We initiate on Borr Drilling with a **SELL** and a 12-month target of {_u(_tp, 1)} (NYSE {_u(E.PRICE_USD)}, 27 Nov 2026; Oslo [[NOK]] {E.PRICE_OSLO:.2f} at "
              f"USD/[[NOK]] {E.USDNOK:.4f}). DCF {_u(_V['ps'])} (bear {_u(_VB['ps'], 0)}, bull {_u(_VU['ps'], 1)}), WACC {_pc(_W)}; NAV {_u(_nav[E.NAV_ANCHORS[2][0]]['ps'])} at book "
              f"value per rig and {_u(0, 0)} on the two 2026 fleet deals. The price implies ~USD {E.IMPLIED_PER_RIG:.0f}m per rig."),
    memo=[
        ("(a) What the fleet earns",
         f"Rig by rig from the fleet status report: 28 rigs, 44.8 % of 2027 firm (52 % with priced options) at ~USD 137k/day. At Borr's 2026 contracting pace the open days add ~USD "
         f"{E.GUIDE['ebitda_evidence']:.0f}m of 2027 EBITDA – above the guidance ('broadly in line with 2026' = USD {E.FY26['ebitda']:.0f}m), so we take the guidance: "
         f"~{E.GUIDE['u_base'] * 100:.0f} % of the open days worked at USD 128k. 2028E USD {_b['ebitda'][2]:.0f}m (80 % utilisation), USD ~{_b['ebitda'][3]:.0f}m from 2029 at USD 140k."),
        ("(b) Does it service the debt",
         f"Cash break-even 2027E: USD {_be['ops']:.0f}k/day covers opex, G&A, capex and tax, USD {_be['interest']:.0f}k adds interest, USD {_be['debt_service']:.0f}k adds the "
         f"amortisation – against ~USD {_be['avg_rate']:.0f}k earned. Cash after debt service is negative in 2027-28 (USD {_rows[1]['fcf_after_debt']:.0f}m / {_rows[2]['fcf_after_debt']:.0f}m) "
         f"and bridged by the Prospector 5 claim (EST USD {E.P5['expected']:.0f}m) and USD {E._ROWS[0]['liquidity']:.0f}m of liquidity."),
        ("(c) What the rigs are worth",
         f"NAV per share: USD 0 at the Fontis (USD 57m/rig) and Noble (72) deals of 2026, {_u(_nav[E.NAV_ANCHORS[2][0]]['ps'])} at book (104), {_u(_nav[E.NAV_ANCHORS[4][0]]['ps'])} at newbuild parity (160). "
         f"Broker fleet values are not available. Our DCF sits at {_u(_V['ps'])} – between the deals and book."),
        ("(d) What the price implies",
         f"USD {E.IMPLIED_PER_RIG:.0f}m per rig, or open-day rates ~USD {E.IMPLIED['rate_shift']:.0f}k above our deck from 2028 (USD {E.IMPLIED['deck_2029']:.0f}k in 2029). "
         f"Leverage: ±10 % on enterprise value is ±{_lev['up'] * 100:.0f} % on the equity. The probability-weighted DCF (25/50/25) is {_u(_pw)} – the price pays for the bull tail."),
        ("Where we differ",
         f"Revenue 2027E USD {_b['rev'][1]:,.0f}m vs consensus 1 002m; EPS -0.47 vs -0.38; consensus target {_u(4.36)} vs our {_u(_tp, 1)}. The downside comes from "
         f"earnings after 2027 (rates, not the guidance year) and from a finite-life fleet, not from the discount rate: at a WACC 1pp lower the DCF is {_u(_wiv('WACC -1pp') or 0)} – still a SELL."),
    ],
    case_lead=(f"The thesis in one sentence: Borr's modern fleet covers its operating costs at today's USD 125-150k day rates, but servicing USD 2.5bn of debt needs ~USD {_be['debt_service']:.0f}k "
               f"on 2027 utilisation – the share price assumes rates rise to ~USD {E.IMPLIED['deck_2029']:.0f}k by 2029 and stay; our base case gets to 140k and the bear case leaves the equity with nothing."),
    thesis=[f"**The fleet is full enough, the rates are not.** Modern jack-up utilisation is 93.2 % (Petrodata, cited by Borr) and only 11 newbuilds are under construction, but Borr's own "
            f"2027 coverage is priced at ~USD 137k – below 2025's USD 145-149k – and the 30 contracts added in 2026 averaged USD 128k [{Q3R}; Q3-26 presentation].",
            f"**The debt is the case.** Net debt USD 2.33bn (principal less cash, 30 Sep 2026) is 7.4x LTM EBITDA; cash interest ~USD 200m and amortisation at 102.5 % from Jul 2027. "
            f"Our base case is cash-negative after debt service until 2029 and needs the Prospector 5 claim to keep liquidity above USD 450m [{Q3} note 17].",
            f"**Asset values do not rescue the equity.** The two fleet deals of 2026 (USD 57m and 72m per rig) put the NAV at zero; book value (USD 104m) gives {_u(_nav[E.NAV_ANCHORS[2][0]]['ps'])}. "
            f"Newbuild parity (USD 160m) needs ~USD {_parity[0]:.0f}k a day at 85 % utilisation to earn the WACC – the market does not pay that today.",
            f"**Asymmetric, both ways.** Bear USD 0 (equity raise at -15 %, restructuring by 2031-32), bull {_u(_VU['ps'], 1)} (Aramco awards, USD 150-160k). The house rule gives a SELL: "
            f"expected return -40 % against a cost of equity of {_pc(_KE)}."],
    risks_down=["A second suspension wave in the Middle East or Mexico payments stopping again (Pemex supplier arrears ~USD 23bn, BNamericas Nov 2026).",
                "Covenant interest cover: 1.2x until 31 Mar 2028, then 1.5x – our bear case touches 1.2x in 2027 and misses 1.5x in 2028.",
                "Prospector 5: the USD 200m is 'recommended for payment' but not confirmed; liability beyond the P&I cover is unknown.",
                "An equity issue below the 2025 issue prices (USD 2.05 and 4.00)."],
    risks_up=["The Saudi Aramco tender (nine rigs, postponed in 2026) awards Borr two or more rigs from 2027 – our bull case.",
              "Leading-edge rates back to the 2023 level (~USD 160k): +10 % on the open-day rate adds ~USD 3 a share.",
              "Insider buying continues: Drew Holdings (Trøim) bought 22.85m shares for USD 91.5m Aug-Nov 2026 – a fact, not a valuation argument.",
              "Consolidation (Transocean-Valaris closing ~1 Dec 2026, ADES-Shelf) puts a bid under modern jack-ups."],
    description=["Borr Drilling Limited (Bermuda; NYSE since Jul 2019, Oslo Børs main list since 21 May 2026) is a pure shallow-water jack-up contractor: 28 wholly owned modern rigs "
                 "(built 2008-2024, average ~11 years) after the loss of Prospector 5 on 24 Oct 2026, plus five rigs owned 50/50 in BC Ventures in Mexico [" + Q3 + "; " + FSR + "].",
                 "It earns a day rate per rig on drilling contracts (USD 823m of USD 997m 2026E revenue), bareboat charter hire where the customer operates the rig (Pemex side, Petrobras) "
                 "and management fees. Costs are per rig-day: crews and maintenance when a rig works (~USD 75k/day on our reading of 2026, management guides 55-60k), "
                 "USD 25-35k when warm-stacked, ~USD 15k cold [" + CALL + "].",
                 "2026 changed the company: five Noble rigs bought for USD 360m (Jan), USD 2.0bn of notes refinanced to 2032/2034 with a USD 176m loss, a USD 300m 2033 convertible, "
                 "the Mexican JVs simplified, and the Prospector 5 accident offshore Gabon, in which four people died and one is missing."],
    revenue_by_category=dict(year="2025A", rows=[("Dayrate revenue", 906.7), ("Bareboat charter revenue", 78.2), ("Management contract revenue", 35.9)],
                             source=F25 + " p F-4", date="26 Mar 2026"),
    targets=[("Adjusted EBITDA Q4 2026", "'broadly in line with Q3' (USD 78.9m), 'despite the Prospector 5 impact'", Q3R + " p 1"),
             ("Adjusted EBITDA 2027", "'broadly in line with full-year 2026', Q1 2027 sequentially lower, 'strong ramp-up in Q4'", Q3R + " p 1"),
             ("Contract coverage", "79 % of 2026 at ~USD 133k/day; 52 % of 2027 (incl. priced options), ~USD 137k/day", Q3R + "; " + CALL),
             ("Capex", "~USD 50m in 2026, ~USD 90m in 2027 (more SPS), USD 60-70m in a normal year", CALL + "; " + F25),
             ("Opex per operating rig", "USD 55-60k/day 'going forward'", CALL),
             ("Distributions", "none since Mar 2025; the notes restrict restricted payments", F25 + " p 73-74")],
    management=[("BM", "CEO – Bruno Morand", "since 1 Sep 2025; 45 500 shares bought at USD 4.40 on 18 Sep 2026 (NewsWeb 682741)"),
                ("MV", "CFO – Magnus Vaaler", "since Dec 2020"),
                ("PS", "Executive Chair – Patrick Schorn", "CEO 2020-2025; exercised 1.2m options at USD 1.66 on 18 Jun 2026"),
                ("TOT", "Director – Tor Olav Trøim", "founder; Drew Holdings 50.1m shares (16.2 %), Form 4 25 Nov 2026")],
    owners=dict(rows=[("Drew Holdings (Tor Olav Trøim)", 0.162), ("Granular Capital (Thiago Mordehachvili)", 0.130), ("cobas asset management", 0.102),
                      ("Azvalor Asset Management", 0.093), ("Goldman Sachs (mostly instruments)", 0.068)],
                source="Form 4 25 Nov 2026; 13G/A 14 Aug 2026; 13G 17 Aug 2026; 20-F 2025 Item 7 (Azvalor, 13G 25 Nov 2025); NewsWeb 681810 (4 Sep 2026)", date="25 Nov 2026"),
    swot=dict(strengths=["Youngest fleet among the large jack-up owners; technical utilisation 98 %", "Debt termed out to 2032-34 at lower coupons; RCF undrawn",
                         "25 of 28 rigs contracted or committed"],
              weaknesses=["Net debt 7.4x LTM EBITDA; cash after debt service negative in 2027-28E", "Day rates per rig not disclosed; 2027 coverage priced below 2025",
                          "Counterparty concentration in Mexico (Pemex side) and West Africa (credit losses in 2026)"],
              opportunities=["Aramco tender; Nigeria (>5 incremental rigs), China, Vietnam", "Consolidation of the jack-up owners", "Prospector 5 claim above book (USD 105m gain if paid in full)"],
              threats=["Middle East disruption and suspensions", "Brent curve in backwardation to ~USD 70 by 2028-30", "Dilution: converts, equity raises below USD 4"]),
    quarter_lead=(f"The Q4 2026 report has no published date (EST mid-February 2027; Q4 2025 came on 18 Feb 2026). Our Q4 is the company's guidance, not a seasonality split: "
                  f"Adjusted EBITDA USD {E.Q4E['ebitda']:.1f}m ('broadly in line with Q3'), revenue USD {E.Q4E['rev']:.1f}m (dayrate {E.Q4E['dr']:.1f}, bareboat {E.Q4E['bb']:.1f}, "
                  f"management {E.Q4E['mg']:.1f}), and the Prospector 5 claim at its expected value less book (+USD {E.P5['gain_expected']:.1f}m, EST, not yet recognised). Net result "
                  f"USD {E.Q4E['net']:.1f}m; USD {E.Q4E['net_ex']:.1f}m without the claim. Consensus (Yahoo, 6 analysts): revenue USD 247.1m, EPS -0.075."),
    deep_dives=[
        dict(title="The 2027 contract book rig by rig – and the break-even day rate",
             question="Does the fleet earn enough in 2027-28 on what is contracted plus a defensible price for the open days to service the debt?",
             text=["Borr publishes no day rate per rig. The fleet status report gives each rig's customer, contract start and end and options; the company gives the average of "
                   "newly added backlog (USD 128k in 2026, 30 commitments, ~6 300 days) and the coverage rate (2027: 52 % incl. priced options at ~USD 137k). **Every rate in the "
                   "table is EST** with its evidence: West Africa 'typically 140-160' (call), North Sea benign fixtures 115-125 (Valaris fleet status, 2 Nov 2026), Southeast Asia "
                   "below the average ('competitive pricing pressure'), Arabia III priced in the 2023 market.",
                   f"Counting the fleet status report at month granularity, {E.FIRM27:,} of 10 220 rig-days in 2027 are firm ({_pc(_cover_ours)}; the company's 52 % includes priced "
                   f"options). The operated firm days carry an EST average of USD {_firm_rate:.0f}k; four rigs (Arabia I, Galar, Gersemi, Njord) are on bareboat at ~USD 65.9k/day "
                   f"(Q3 2026 bareboat revenue / six bareboat rigs, DERIVED). The 5 637 open days are the case: at {E.GUIDE['u_evidence'] * 100:.0f} % worked at USD 128k (the 2026 pace) "
                   f"2027 EBITDA is USD {E.GUIDE['ebitda_evidence']:.0f}m; the guidance says ~{E.FY26['ebitda']:.0f}m, so the base case works {E.GUIDE['u_base'] * 100:.0f} % of them – the "
                   "more conservative number (the contracts do not say otherwise). Groa is assumed to win one of the nine Aramco tender rigs from Q4 2027 at USD 145k (no Aramco "
                   f"award: DCF {_u(_wiv('No Aramco award') or 0)}).",
                   f"Break-even: on 2027 utilisation ({_pc(_be['util'], 0)} of fleet days, {_be['work']:,.0f} operated working days) the average rate must be USD {_be['ops']:.0f}k to cover "
                   f"opex ({_u(_be['opex_day'], 0)}k/day working, 30k idle, 3k bareboat), G&A (55), capex (100) and tax (4.2 % of revenue); USD {_be['interest']:.0f}k with cash interest "
                   f"({_u(_be['cash_int'], 0)}m) and fees; USD {_be['debt_service']:.0f}k with the amortisation (USD {_be['amort']:.0f}m incl. the 2.5 % premium). We model USD {_be['avg_rate']:.0f}k. "
                   f"In 2028 the higher utilisation lowers the operating break-even to USD {_be28['ops']:.0f}k but the full year of amortisation and the 2028 convert lift full debt service to "
                   f"USD {_be28['debt_service']:.0f}k against {_be28['avg_rate']:.0f}k earned."],
             exhibits=[dict(kind="table", title="Cash break-even day rate on the operated working days (USD k/day, before the insurance and any equity)",
                            headers=["", "2027E base", "2028E base", "2027E bear"],
                            rows=[["Opex, G&A, capex and tax", f"{_be['ops']:.0f}", f"{_be28['ops']:.0f}", f"{_beb['ops']:.0f}"],
                                  ["+ cash interest and fees", f"{_be['interest']:.0f}", f"{_be28['interest']:.0f}", f"{_beb['interest']:.0f}"],
                                  ["+ amortisation at 102.5 % and the 2028 convert", f"{_be['debt_service']:.0f}", f"{_be28['debt_service']:.0f}", f"{_beb['debt_service']:.0f}"],
                                  ["Average rate modelled", f"{_be['avg_rate']:.0f}", f"{_be28['avg_rate']:.0f}", f"{_beb['avg_rate']:.0f}"],
                                  ["Fleet utilisation", _pc(_be['util'], 0), _pc(_be28['util'], 0), _pc(_beb['util'], 0)]],
                            source="Case model (borr_data.breakeven): inputs from the build and the debt schedule", date=D),
                       dict(kind="table", title="2027 coverage: the fleet status report, the company and our base case", headers=["", "Rig-days", "Share of 10 220"],
                            rows=[["Firm days, FSR at month granularity (options excluded)", _f(E.FIRM27), _pc(E.FIRM27 / 10220)],
                                  ["Company: contracted incl. priced options (~USD 137k)", _f(0.52 * 10220), "52 %"],
                                  ["Base: firm + Aramco award + open days worked", _f(_b['op_days'][1]), _pc(_cover_used)],
                                  ["2028: firm days (FSR)", _f(E.FIRM28), _pc(E.FIRM28 / 10248)]],
                            wrap=True, left=(0,), source=FSR + "; " + Q3R + " p 1; case model", date=D),
                       dict(kind="table", title="The fleet in 2027 – firm days, EST rates and what we assume for the open days (base case)",
                            headers=["Rig", "Built", "Region", "Customer / status (FSR 18 Nov 2026)", "Firm days 27", "EST rate", "Open days worked", "Idle days", "Revenue 27E (USDm)"],
                            rows=[[x["rig"], str(r[2]), r[3], r[4], _f(x["firm"] + x["bb"]), ("bb 65.9" if r[7] == "bb" else (str(r[9]) if r[9] else "–")),
                                   _f(x["open_work"]), _f(x["idle"]), f"{x['rev_dr'] + x['rev_bb']:.1f}"] for x, r in zip(_b["rigs"][2027], E.FLEET)],
                            wrap=True, left=(0, 2, 3), note=f"Revenue excl. reimbursables ({_f(_b['reimb'][1])}) and management fees ({_f(_b['rev_mg'][1])}). Groa's firm days are the assumed Aramco award.",
                            source=FSR + "; " + CALL + "; case model (borr_data.FLEET, EST rates)", date=D)],
             into_model=[("Open-day utilisation 2027E", f"{E.GUIDE['u_base'] * 100:.0f} % (solved to the guidance; evidence 45 %)", "borr_data SCN['base']['u_open']"),
                         ("Deck rate on open days", "128 (2027) / 133 (2028) / 140 (2029), then +2 %", "borr_data SCN['base']['deck']"),
                         ("Opex per working rig-day", "USD 75k in 2027, +3 % in 2028, +2 % after", "borr_data SCN['base']['opex']")]),
        dict(title="The jack-up market – supply, utilisation, the order book, and what is public",
             question="Is the market tight enough for day rates to rise from USD 128-137k towards the 2023 level?",
             text=["Public, dated points: global marketed jack-up utilisation 89.4 % and modern (built after 2000) 92.5 % at 30 Sep 2026, 93.2 % at 18 Nov (Petrodata by S&P Global, "
                   "cited in Borr's release); ~20 modern rigs 'truly available' (call); 11 newbuilds under construction = 2.5 % of the marketed fleet, 'few' expected soon. "
                   "Valaris' 10-K counts 494 jack-ups at YE2025, 29 % older than 40 years. The absolute counts of marketed and contracted modern rigs and the leading-edge rate "
                   "by region are **not available** without Petrodata/RigLogix/Esgian (paid).",
                   "The demand side is national oil companies with long plans: Aramco suspended over 30 jack-ups from 2024, then recalled several; in 2026 the Gulf war "
                   "suspended rigs in Qatar and the UAE (Borr: four rigs fewer active in the region, two idle), and a Saudi tender for nine rigs is still open. Nigeria "
                   "('more than five incremental rigs'), China (up to six), Vietnam and Mexico grow. Supply is fixed: at USD 125-150k nobody orders a newbuild – our "
                   f"newbuild-parity rate is ~USD {_parity[0]:.0f}k at 85 % utilisation on the last price Borr paid (USD 159.9m, 2024).",
                   "Fixture evidence on rates is scattered and mostly secondary: Borr 2023 commitments ~USD 161.5k; Valaris jack-ups averaged USD 121k (2024) and 138k (2025); "
                   "ARO 113k (2025); Shelf (older fleet) 96.7k (Q2 2025); Borr's 2026 additions 128k. The base case lets rates rise to USD 140k by 2029 (still below the 2025 "
                   "coverage of 145-149k); the price needs ~145k."],
             exhibits=[dict(kind="line", title="Borr's average rate on added backlog and on coverage (USD k/day)", x=["2024 adds", "2025 cover", "2025 adds", "2026 cover", "2026 adds", "2027 cover"],
                            series=[("Borr (company statistics)", [177, 149, 130, 133, 128, 137])], source="Borr releases and presentations Q3 2024-Q3 2026; " + CALL, date="18 Nov 2026"),
                       dict(kind="table", title="Utilisation and supply – the public dated points",
                            headers=["Date", "Measure", "Value", "Source"],
                            rows=[["31 Dec 2025", "Global jack-up fleet / older than 40 years", "494 / 29 %", "Valaris 10-K 2025 p 55"],
                                  ["30 Sep 2026", "Marketed utilisation, global / modern", "89.4 % / 92.5 %", "Petrodata, cited in " + Q3R],
                                  ["18 Nov 2026", "Modern marketed utilisation", "93.2 %", "Petrodata, cited in " + Q3R],
                                  ["18 Nov 2026", "Newbuilds under construction", "11 (2.5 % of the marketed fleet)", Q3R],
                                  ["Q3 2026", "Modern rigs 'truly available' globally", "~20", CALL],
                                  ["2026", "Marketed / contracted fleet in absolute numbers; leading-edge rate by region", "not available (paid databases)", "–"]],
                            wrap=True, left=(0, 1, 2, 3), source="As listed", date=D)],
             into_model=[("Fleet utilisation 2028E / 2029E+", "80 % / 85 % (bear 75-80 %, bull 88-90 %)", "borr_data SCN u_open")]),
        dict(title="The balance sheet and the covenants as they really work",
             question="What does the debt cost, when does it amortise, and how much headroom is there in each scenario?",
             text=[f"Principal USD 2 534.4m at 30 Sep 2026 (carrying 2 492.9): 2032 notes 1 100 (8.75 %), 2034 notes 935 (9.00 %), both amortising 5 % of the original principal a year at "
                   "102.5 % semi-annually from Jul 2027 (~USD 102m a year); converts 2033 300 (3.50 %, ~USD 8.00, 37.5m shares) and 2028 44.2 (5.00 %, USD 6.94, 6.4m shares, Feb 2028); "
                   "the Noble seller's credit 155.2 (7.5 %, PIK to Jul 2027, steps to 15 % from Feb 2031 – the intermediate steps are not disclosed, we interpolate). RCF USD 250m undrawn; "
                   "liquidity USD 452.6m [" + Q3 + " note 17].",
                   "The covenants (amended RCF, 6-K 12 Aug 2026, clause 26): the leverage test (net debt / EBITDA max 7.0x to end-2027, 6.0x from 2028; temporarily 8.0x to 31 Mar 2028) is "
                   "**springing** – tested only if RCF loans net of cash exceed 40 % of the commitments; undrawn, it was not tested at 30 Sep. Always tested: interest cover (1.5x, "
                   "temporarily 1.2x to 31 Mar 2028, LTM cash interest), liquidity ≥ USD 30m, book equity ≥ 20 % of assets, collateral ≥ 500 % of the RCF. The covenant EBITDA "
                   "definition is not published; Adjusted EBITDA is our proxy.",
                   f"Headroom at 30 Sep 2026: book equity 25.0 % (925.7 / 3 707.8) vs 20 %; liquidity 452.6 vs 30; LTM EBITDA / run-rate cash interest ~1.5x vs 1.2x. In the base case "
                   f"interest cover is {_icr['base'][1]:.2f}x in 2027 and {_icr['base'][2]:.2f}x in 2028 (vs 1.2x / 1.5x); in the bear case {_icr['bear'][1]:.2f}x and {_icr['bear'][2]:.2f}x – "
                   f"the relaxed covenant is reached and the 2028 test failed, which is why the bear raises USD 200m at -15 % ({_new_sh:.1f}m shares) and still runs out of liquidity "
                   "by 2032-33: a restructuring, not a going concern with negative equity. Hence the bear value of zero.",
                   f"The Prospector 5 hull claim (insured USD 200m, book 94.8, due 24 Nov 2026, 'recommended for payment', receipt not confirmed by 29 Nov) is a non-operating receivable at "
                   f"an expected value of USD {E.P5['expected']:.1f}m (EST: 90 % x (200 - 5 deductible) - 10 uninsured costs; the deductible and wreck costs are not disclosed). At zero the "
                   f"DCF is {_u(_wiv('Prospector 5 claim at zero') or 0)}; paid in full {_u(_wiv('Prospector 5 claim paid in full') or 0)}. The proceeds must be applied under the debt "
                   "documents within 365 days (debt repayment incl. the July amortisation, capex, ~25 % general purposes)."],
             exhibits=[dict(kind="table", title="Dilution at the target price (m shares)", headers=["Instrument", "Terms", "Shares at the TP"],
                            rows=[["RSUs (2.66m + 0.27m PDMR grant 18 Nov)", "no strike", "2.93"], ["PSUs", "performance vesting – counted in full", "3.05"],
                                  ["Options (9.02m)", "avg strike ~USD 4.45 (YE2025) – treasury method", "0"], ["Convertible 2028 (44.2)", "USD 6.94, 6.4m shares – if-converted", "0"],
                                  ["Convertible 2033 (300)", "~USD 8.00, 37.5m shares – if-converted", "0"], ["Diluted shares used", "309.66 + 5.98", f"{_sh_dil:.2f}"]],
                            wrap=True, left=(0, 1), source=Q3 + " notes 10, 17, 21-22; " + F25 + " p F-36; NewsWeb 686881", date=D),
                       dict(kind="table", title="The covenants at 30 Sep 2026 – limits, how they are tested, headroom", headers=["Covenant", "Limit", "30 Sep 2026", "Tested"],
                            rows=[["Net debt / LTM EBITDA", "7.0x (6.0x from 2028); 8.0x to 31 Mar 2028", "7.37x (proxy)", "only if RCF loans net of cash > 40 % of commitments – springing"],
                                  ["LTM EBITDA / cash interest", "1.5x; 1.2x to 31 Mar 2028", "~1.5x (proxy)", "every quarter"],
                                  ["Liquidity (cash + undrawn RCF)", "USD 30m", "USD 452.6m", "at all times"],
                                  ["Book equity / total assets", "20 %", "25.0 %", "every quarter"],
                                  ["Collateral rigs' broker value / RCF", "500 %", "not published", "half-yearly"]],
                            wrap=True, left=(0, 1, 3), source="Amended RCF, Ex 4.2 to 6-K 12 Aug 2026, cl. 26; " + Q3R + " p 4; " + Q3 + " p F-5", date="18 Nov 2026"),
                       dict(kind="table", title="Debt schedule and covenant headroom by scenario (USD m, year end)",
                            headers=["", "2026E", "2027E", "2028E", "2029E", "2030E", "2031E"],
                            rows=[["Principal (base)"] + [_f(_rows[i]["principal"]) for i in range(6)],
                                  ["Cash (base)"] + [_f(_rows[i]["cash"]) for i in range(6)],
                                  ["Cash interest (base)", "–"] + [_f(_rows[i]["cash_int"]) for i in range(1, 6)],
                                  ["Amortisation and converts repaid (base)", "–"] + [_f(_rows[i]["amort"] + _rows[i]["repay"]) for i in range(1, 6)],
                                  ["Cash after debt service (base)", "–"] + [_f(_rows[i]["fcf_after_debt"]) for i in range(1, 6)],
                                  ["Interest cover: base / bear (min 1.2x to Q1 28, then 1.5x)", "–"] + [f"{_icr['base'][i]:.2f} / {_icr['bear'][i]:.2f}" for i in range(1, 6)],
                                  ["Net debt / EBITDA: base / bear (springing)"] + [f"{_levr['base'][i]:.1f} / {_levr['bear'][i]:.1f}" if _levr['bear'][i] else "–" for i in range(6)],
                                  ["Book equity ratio: base / bear (min 20 %)"] + [f"{_pc(_eqr['base'][i], 0)} / {_pc(_eqr['bear'][i], 0)}" for i in range(6)],
                                  ["Liquidity: base / bear (min 30)"] + [f"{_f(_liq['base'][i])} / {_f(_liq['bear'][i])}" for i in range(6)],
                                  ["Interest cover: bull"] + ["–"] + [f"{_icr['bull'][i]:.2f}" for i in range(1, 6)]],
                            wrap=True, left=(0,), note="Bear: USD 200m raised in mid-2027 at USD 3.54 (-15 %), 3 % fees; RCF drawn below a USD 100m cash floor. Insurance in 2027 at the expected value.",
                            source=Q3 + " note 17; amended RCF (6-K 12 Aug 2026) cl. 26; " + Q3R + " p 4; case model (borr_data._debt)", date=D)],
             into_model=[("Debt service", "instrument by instrument, semi-annual, refinancing in 2032-33 at 8.75 % (what-if +1pp)", "borr_data._debt"),
                         ("Prospector 5 claim", f"USD {E.P5['expected']:.1f}m in the EV bridge (EST)", "Inputs other_adj")]),
        dict(title="NAV and the transaction evidence",
             question="What are the rigs worth on public transactions, and how does that compare with the DCF and the price?",
             text=["Broker fleet values (Clarksons, VesselsValue, Fearnley) are **not available** – Borr's lenders see two brokers' values every half-year for the collateral test, the "
                   "market does not. The public anchors, with dates: Borr itself bought five Noble rigs for USD 360m (USD 72m each, Jan 2026) and its JV bought five older Fontis "
                   "rigs for USD 287m (USD 57m, Jul 2026); Valaris sold one harsh-environment rig for USD 103.9m net (Aug 2025); the last newbuild price Borr paid was USD 159.9m "
                   "per rig (Vali/Var, 2024, an old contract); Prospector 5's agreed insurance value was USD 200m.",
                   f"NAV = 28 rigs x value - net debt (principal less cash, 30 Sep 2026) + the JV loans and Perfomex receivable + the bridge items (Q4 cash, accrued interest, the claim): "
                   f"zero at both 2026 deals, {_u(_nav[E.NAV_ANCHORS[2][0]]['ps'])} at book, {_u(_nav[E.NAV_ANCHORS[4][0]]['ps'])} at newbuild parity. The share price implies USD "
                   f"{E.IMPLIED_PER_RIG:.0f}m per rig: above the deals and book, below replacement cost. Our DCF ({_u(_V['ps'])}) values the fleet at USD "
                   f"{(_V['ev'] - E.MARKET['associates_q'] - E.MARKET['other_adj']) / E.N_RIGS:.0f}m per rig – the cash flows support book value, not the price.",
                   "Why DCF, NAV and price differ: the DCF prices the next ~25 years of a fleet that retires (finite life, 35 years); the deals price rigs sold by owners that needed "
                   "cash or were exiting; replacement cost prices rigs that would earn the WACC only at ~USD 156k a day. The market sits between – it pays for a recovery."],
             exhibits=[dict(kind="hbar", title="USD m per rig: transactions, book, the price and the DCF", labels=["Fontis deal", "Noble deal", "Book value", "DCF base", "Price implies", "Newbuild parity"],
                            values=[57.4, 72.0, E.NAV_ANCHORS[2][1], round((_V['ev'] - E.MARKET['associates_q'] - E.MARKET['other_adj']) / E.N_RIGS, 1), round(E.IMPLIED_PER_RIG, 1), 159.9],
                            highlight="Price implies", source="Case model; company filings", date=D),
                       dict(kind="table", title="From the 30 Sep 2026 balance sheet to the equity (USD m) – every bridge item", headers=["Item", "USD m"],
                            rows=[["Debt principal 30 Sep 2026 (carrying 2 492.9)", "-2 534.4"], ["Cash incl. restricted 30 Sep 2026", "203.5"]]
                            + [[k, f"{v:,.1f}"] for k, v in E.Q4_BRIDGE]
                            + [["Loans to BC Ventures (36.2) and the Perfomex receivable (8.7)", f"{E.MARKET['associates_q']:.1f}"],
                               ["Total bridge from EV to equity", f"{_bridge:,.1f}"]],
                            wrap=True, left=(0,), source=Q3 + " p F-5, notes 6, 17, 19, 22; case model", date=D),
                       dict(kind="table", title="NAV per share by anchor (USD)", headers=["Anchor", "Date", "USD m per rig", "Fleet (28)", "Equity", "Per diluted share", "Source"],
                            rows=[[lab, dt, f"{v:.1f}", _f(n["fleet"]), _f(n["eq"]), f"{n['ps']:.2f}", src] for lab, v, dt, src, com, n in E.NAV]
                            + [["Implied by the share price (USD 4.17)", "27 Nov 2026", f"{E.IMPLIED_PER_RIG:.1f}", _f(E.IMPLIED_PER_RIG * 28), _f(E.MCAP), "4.17", "Case model"],
                               ["DCF (base case)", D, f"{(_V['ev'] - E.MARKET['associates_q'] - E.MARKET['other_adj']) / E.N_RIGS:.1f}", _f(_V['ev']), _f(_V['eq']), f"{_V['ps']:.2f}", "Case model"]],
                            wrap=True, left=(0, 1, 6), note="Equity below zero is shown as a share value of zero (limited liability). Bridge: net debt 2 330.9, JV/Perfomex +44.9, other +85.3.",
                            source="As listed; case model (borr_data.NAV)", date=D)],
             into_model=[("What-if: terminal value = fleet sold at each anchor at end-2033", "runs in the what-if table", "whatif_borr.py")]),
        dict(title="Returns and cash",
             question="Does the fleet earn its cost of capital, on book and on replacement cost, and how much of EBITDA reaches the equity?",
             text=[f"ROIC = NOPAT margin x capital turnover. On the book fleet (invested capital ~USD 3.0bn) the base case earns {_pc(_ret[1]['roic'])} in 2027 and {_pc(_ret[3]['roic'])} in "
                   f"2029 against a WACC of {_pc(_W)}: economic profit is negative every year to 2032 (USD {_ret[1]['ep']:.0f}m in 2027). On replacement cost (28 x USD 160m, inflated) the "
                   f"return is {_pc(_ret[3]['roic_repl'])} – the reason there is no newbuild cycle.",
                   f"From EBITDA to the equity, 2027E: EBITDA {_f(_b['ebitda'][1])} - tax {_f(-_b['tax'][1])} - working capital = cash from operations {_f(_ret[1]['cfo'])}; - capex "
                   f"{_f(-_b['capex'][1])} = free cash flow {_f(_ret[1]['fcf'])}; - interest {_f(_rows[1]['cash_int'])} and fees, + interest income, - amortisation {_f(_rows[1]['amort'] + _rows[1]['premium'])} "
                   f"= USD {_rows[1]['fcf_after_debt']:.0f}m. 2029E: {_f(_b['ebitda'][3])} of EBITDA leaves USD {_rows[3]['fcf_after_debt']:.0f}m for the equity."],
             exhibits=[dict(kind="table", title="Returns and cash, base case (USD m)", headers=["", "2026E", "2027E", "2028E", "2029E", "2030E", "2033E"],
                            rows=[["NOPAT margin"] + [_pc(_ret[i]["margin"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["Capital turnover (revenue / invested capital)"] + [f"{_ret[i]['turnover']:.2f}x" for i in (0, 1, 2, 3, 4, 7)],
                                  ["ROIC on book"] + [_pc(_ret[i]["roic"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["ROIC on replacement cost"] + [_pc(_ret[i]["roic_repl"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["Economic profit (NOPAT - WACC x capital)"] + [_f(_ret[i]["ep"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["EBITDA"] + [_f(_ret[i]["ebitda"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["Cash from operations (before interest)"] + [_f(_ret[i]["cfo"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["Free cash flow to the firm"] + [_f(_ret[i]["fcf"]) for i in (0, 1, 2, 3, 4, 7)],
                                  ["Cash after interest and amortisation", "–"] + [_f(_ret[i]["after_debt"]) for i in (1, 2, 3, 4, 7)]],
                            wrap=True, left=(0,), note="2026E free cash flow includes the Noble rigs (325 cash and seller's credit) less Prospector 5 at book. 2033E NOPAT is on the economic depreciation of the run-off.",
                            source="Case model (borr_data.returns)", date=D)]),
        dict(title="Mexico – a working-capital and counterparty driver",
             question="Is the cash from the Pemex side coming in, and what does the new structure change?",
             text=["Borr has moved from a 51 % JV owner with funding duties (Perfomex) to a lessor: Galar, Gersemi and Njord are on bareboat with Pemex as end customer (Galar and Gersemi "
                   "to May 2030, Njord to Apr 2028), the Perfomex stakes were sold to the partner for an USD 8.7m receivable payable from Mar 2028, and BC Ventures (50/50) owns five "
                   "ex-Fontis rigs on a USD 237m non-recourse seller's credit; Borr has lent it USD 40.9m [" + Q3 + " notes 6, 19].",
                   "Collections: amounts due from the Mexican JVs fell from USD 95.0m (YE2023) to 2.3m (YE2025) after a USD ~120m settlement in Q1 2025 (financing fee 4.4); Borr factored "
                   "USD 36.4m of receivables without recourse in nine months of 2026. Trade receivables plus accrued revenue are USD 336.0m (30 Sep 2026) against 324.7m at YE2025 – "
                   "Mexican third-party receivables inside them are **not disclosed**. Pemex owed suppliers ~USD 23bn at Sep 2026 (BNamericas headline).",
                   "In the model Mexico is working capital, not margin: NWC 25.4 % of revenue in the base; the bear case adds USD 60m of receivables in 2027-28 (collected in 2029) and cuts "
                   "the bareboat rate 5 %."],
             exhibits=[dict(kind="bar", title="Receivables (trade + related party + accrued revenue), USD m, and days of revenue", size=(4.6, 1.7), x=["2021", "2022", "2023", "2024", "2025", "30 Sep 26"],
                            series=[("Receivables", [97.3, 166.0, 224.9, 377.1, 327.0, 336.0])], source="Borr 20-F 2021-2025 balance sheets; " + Q3 + " p F-5", date="18 Nov 2026",
                            note="Days of revenue: 2025 117, LTM Q3 2026 122 (DERIVED).")]),
        dict(title="The cost of capital – the defensible range, and what the price implies",
             question="Is the DCF a discount-rate call? Which choices matter, and which end did we pick?",
             text=[f"USD cash flows, so the US 10-year Treasury on the valuation date: 4.94 % (3-month average 5.02 %, a what-if). ERP 5.0 %, the house default (ANALYSE.md 1.2). "
                   f"Beta: the median of eight drillers' Blume-adjusted betas, each from our regression of 105 weekly returns on its home index, unlevered at its own D/E: "
                   f"{E._wacc()[2]:.2f}; relevered at a target D/V of 40 %: {E._wacc()[3]:.2f}. Borr's own NYSE beta is 1.25 (SE 0.38, n = 105) – inside the range, too noisy alone. "
                   f"Cost of debt 8.87 % (the 2032/2034 coupons, weighted). Size premium 0 % (NOK 12.6bn of equity is above the NOK 5bn line of the house table); a specific premium of "
                   f"1.0 % for realised country and counterparty losses (Pemex, West Africa, the Gulf) – a judgement, the flip is a what-if. WACC {_pc(_W)}, cost of equity {_pc(_KE)}.",
                   f"The range over the defensible choices: no specific premium {_u(_wiv('No specific risk premium') or 0)}; rf at its 3-month average {_u(_wiv('Risk-free rate at its 3-month') or 0)}; "
                   f"ERP 4.5 % / 5.5 % {_u(_wiv('Equity risk premium 4.5') or 0)} / {_u(_wiv('Equity risk premium 5.5') or 0)}; target D/V 30 % / 55 % {_u(_wiv('Target D/V 30') or 0)} / "
                   f"{_u(_wiv('Target D/V 55') or 0)}; WACC ±1pp {_u(_wiv('WACC -1pp') or 0)} / {_u(_wiv('WACC +1pp') or 0)}. The price implies a WACC of ~9.6 %. Every one of these is a SELL "
                   "or a HOLD at best – the call is not a discount-rate call."],
             exhibits=[dict(kind="table", title="Betas: our regression of weekly log returns on the home index, 25 Nov 2024-23 Nov 2026",
                            headers=["Company", "Ticker", "Index", "n", "Raw beta", "SE", "Adjusted (0.67 raw + 0.33)"],
                            rows=[[n, t, ix, str(k), f"{bta:.3f}", f"{se:.3f}", f"{0.67 * bta + 0.33:.3f}"] for n, t, ix, k, bta, se in E.BETAS],
                            wrap=True, left=(0, 1, 2), note="Saudi peers on the iShares MSCI Saudi Arabia ETF (Yahoo carries no TASI history). ADNOC Drilling: no Yahoo history.",
                            source="Yahoo Finance weekly closes (29 Nov 2026); our regression", date=D)]),
        dict(title="Oil – context, not a driver: spot, the futures curve and a forecast",
             question="What does the oil price say about rig demand in 2027-28, and what link do the scenarios assume?",
             text=["Brent averaged USD 124 in October 2026 (EIA) during the Gulf crisis and was USD 91-95 in the week to 24 Nov (EIA spot). The futures curve is in steep backwardation: "
                   f"USD 90.8 for Feb-27, 77.0 for Dec-27 and ~69-72 for 2028-30 (Yahoo closes of the NYMEX Brent contracts, 27 Nov 2026 – exchange-derived, a short session); EIA's "
                   "STEO (10 Nov) forecasts USD 86 for 2027 and 77 in Q4 2027.",
                   "The link we assume: jack-up demand comes from national oil companies' multi-year programmes and responds to the 3-5 year oil outlook, not to spot. At a curve "
                   "of USD 70-80 the programmes in Nigeria, Vietnam, Mexico and the Middle East continue (the base case); a curve below ~60 for long would be a bear trigger we do not "
                   "model; spot above 100 is not a bull driver because the curve does not follow it. Oil is not an input to the model."],
             exhibits=[dict(kind="line", title="Brent: futures curve (27 Nov 2026) and EIA STEO (10 Nov 2026), USD/bbl", size=(4.6, 1.7),
                            x=["Q1 27", "Q2 27", "Q3 27", "Q4 27", "2028", "2029", "2030"],
                            series=[("Futures (contract closes)", [89.4, 83.0, 79.9, 77.0, 72.9, 70.2, 68.8]), ("EIA STEO", [95.0, 89.0, 83.0, 77.0, None, None, None])],
                            source=E.BRENT["futures_src"][:60] + "…; " + E.BRENT["steo_src"][:44], date="27 Nov 2026",
                            note="Spot (EIA RBRTE): 92.9 (16 Nov) - 91.8 (24 Nov); October average 123.9. Futures quarters interpolated from the Feb, Mar, Jun and Dec 2027 contracts; years = December contracts.")]),
        dict(title="The terminal value of a fleet that retires",
             question="Rigs do not last for ever – which terminal value, and what does the other one say?",
             text=[f"Choice: a finite-life run-off. Each rig works to 35 years (Borr's book life is 30, and 29 % of the world's jack-ups are older than 40) and is not replaced; new rigs "
                   f"would be bought only if they earned the WACC, so they add nothing (RONIC = WACC). The run-off's present value at 2033 is USD {_V['tv']:,.0f}m; in the workbook it enters "
                   "as the terminal NOPAT with g = 0, through an economic depreciation in 2033E (the 2033E cash flow is unchanged).",
                   f"Cross-check: a going concern that replaces the fleet at the last newbuild price (USD 159.9m inflated, over 35 years: USD {_d_repl:.0f}m a year) with g = 2 % and "
                   f"RONIC = WACC gives {_u(_repl_ps)} a share – replacing rigs at today's rates destroys value. Life 30 / 40 years: {_u(_wiv('Fleet life 30') or 0)} / {_u(_wiv('Fleet life 40') or 0)}."],
             exhibits=[dict(kind="bar", title="Run-off: rigs working and free cash flow after 2033 (base case, USD m)", size=(4.6, 1.7), x=[str(y) for y, a, c in E._runoff(_b, _W)[1][:22:3]],
                            series=[("Free cash flow", [round(c) for y, a, c in E._runoff(_b, _W)[1][:22:3]])], source="Case model (borr_data._runoff)", date=D,
                            note="Rigs retire at 35 years (Bestla and Joro, built 2008, in 2043); 2 % inflation on rates and costs; no salvage value.")]),
    ],
    competition={
        "Jack-up owners (latest public figures)": dict(
            intro="Dated operating figures from the companies' own filings where possible; figures quoted by trade press are marked secondary.",
            headers=["Company", "Jack-ups", "Utilisation / contracted", "Backlog", "Average rate", "Source", "Date"],
            rows=[("Borr Drilling", "28 + 5 in JV", "25 of 28 contracted; econ. 97.3 %", "USD 1.13bn (dayrate-equivalent)", "~137k (2027 cover)", Q3R, "18 Nov 2026"),
                  ("Valaris", "21 owned + 7 leased to ARO", "17 contracted, 4 stacked", "not collected", "138k (2025, all jack-ups)", "Valaris 10-K 2025; fleet status 2 Nov 2026", "Nov 2026"),
                  ("ARO Drilling (Valaris/Aramco JV)", "9 owned + 7 leased", "all with Aramco", "USD 2.2bn", "113k (2025)", "Valaris 10-K 2025", "Feb 2026"),
                  ("ADES Holding (incl. Shelf)", "81 offshore jack-ups", "97.6 % (H1 2026)", "SAR 34.7bn (Jun 2026)", "not disclosed", "ADES H1 2026 release", "Aug 2026"),
                  ("Arabian Drilling", "offshore fleet not collected", "8 active offshore (Q3 2026)", "~USD 4.8bn", "not disclosed", "Forbes Middle East (secondary)", "Nov 2026"),
                  ("Noble (CJ70 harsh)", "5 after the sale to Borr", "86 % (Q3 2026)", "USD 6.7bn (group)", "207.7k (Q3)", "Noble Q3 2026 call (Motley Fool transcript)", "27 Oct 2026"),
                  ("Shelf Drilling (to Dec 2025)", "33, older", "78 % effective (Q2 2025)", "not collected", "96.7k (Q2 2025)", "Shelf Q2 2025 release", "Aug 2025")],
            takeaway="Borr has the youngest fleet but the highest leverage; the Saudi-listed owners (ADES, Arabian) carry the Aramco book; consolidation removes sellers of rigs, not rigs."),
    },
    macro=dict(columns=["Value"],
               rows=[("Brent spot / Oct 2026 average", "USD 91.8 (24 Nov) / 123.9", "EIA RBRTE", "25 Nov 2026"),
                     ("Brent futures Feb-27 / Dec-27 / Dec-28", "90.8 / 77.0 / 72.1", "NYMEX contracts via Yahoo", "27 Nov 2026"),
                     ("EIA STEO Brent 2026 / 2027", "USD 97 / 86", "EIA", "10 Nov 2026"),
                     ("US 10-year Treasury / 3-month bill", "4.94 % / 4.35 %", "U.S. Treasury", "27 Nov 2026"),
                     ("Fed funds target", "3.75-4.00 % (held 28 Oct)", "Federal Reserve", "28 Oct 2026"),
                     ("USD/[[NOK]]", "9.7562", "Yahoo Finance", "27 Nov 2026"),
                     ("OPEC+ December quotas", "unchanged (1 Nov)", "OPEC press release", "1 Nov 2026")],
               bullets=["**Rates → WACC and refinancing:** the 10-year at 4.94 % is the risk-free rate; the 2032 refinancing at +1pp costs ~USD 9m a year of EPS, not DCF.",
                        "**Oil → rig demand with a lag:** the curve (USD 70-80 to 2028), not spot, sets NOC programmes; oil is not a model input.",
                        "**USD/[[NOK]] → nothing in the model:** costs and revenues are in USD; the Oslo line trades at the NYSE price times USD/[[NOK]]."],
               exhibits=[]),
    valuation_lead=(f"Peer value, reproducible from the peer table: median trailing EV/EBITDA of the eight drillers {_peer_med:.2f}x × 2026E EBITDA USD {_b['ebitda'][0]:.1f}m "
                    f"= EV USD {_peer_med * _b['ebitda'][0]:,.0f}m; less net debt 2 330.9, plus JV loans/Perfomex 44.9 and the bridge items 85.3 = USD {_peer_med * _b['ebitda'][0] + _bridge:,.0f}m, "
                    f"over {_sh_dil:.2f}m diluted shares = {_u(_peer_val)}. One basis for every peer (trailing EBITDA, EV computed in each company's reporting currency). "
                    "The DCF carries 70 % of the target, the peers 30 % (the house rule); NAV is the cross-check in deep dive 4. On peer multiples the levered equity is worth little."),
    revision_notes=["First edition – no previous estimates. The build stores its estimates so the next report shows old against new."],
    reverse_text=[f"The price needs open-day rates about USD {E.IMPLIED['rate_shift']:.0f}k above our deck from 2028 – USD {E.IMPLIED['deck_2029']:.0f}k in 2029 – i.e. back to the 2025 coverage level and held.",
                  "Solved for the WACC, the price implies ~9.6 % against our 10.6 % – but no defensible discount rate on our cash flows reaches the price.",
                  f"Per rig the price implies USD {E.IMPLIED_PER_RIG:.0f}m – above the two 2026 fleet deals (57, 72) and book (104)."],
    data_map=[("Day rate per rig", "Not available", "Borr discloses averages only; every rate in deep dive 1 is EST"),
              ("Broker fleet values", "Not available", "Clarksons/VesselsValue/Fearnley are paid; the collateral test values are not published"),
              ("Leading-edge rates and absolute fleet counts by region", "Not available", "Petrodata/RigLogix/Esgian (paid); Borr's citations used"),
              ("Consensus by line", "Partly", "Yahoo revenue and EPS (8 analysts); EBITDA, EBIT, DPS not available as forward estimates"),
              ("Covenant EBITDA definition and the relief amendment", "Not available", "only the limits in the Q3 release; Adjusted EBITDA used as proxy"),
              ("Prospector 5 deductibles, wreck-removal costs, receipt", "Not available", "EST in the expected value; receipt unconfirmed at 29 Nov 2026"),
              ("Mexican receivables by counterparty", "Not available", "inside trade receivables"),
              ("Seller's credit step-up schedule", "Partly", "start 7.5 % and 15 % from Feb 2031 disclosed; steps interpolated")],
    flips=[f"The open-day rate decides it: -10 % gives {_u(_wiv('Day rate on open days -10') or 0)}, +10 % {_u(_wiv('Day rate on open days +10') or 0)} (TP {_wis('Day rate on open days +10', 'tp', 1)}, {(_wiv('Day rate on open days +10', 'rating') or '')}).",
           f"Utilisation ±5pp on the open days: {_u(_wiv('Utilisation of open days -5pp') or 0)} / {_u(_wiv('Utilisation of open days +5pp') or 0)}; opex ±5 %: {_u(_wiv('Opex per rig-day -5') or 0)} / {_u(_wiv('Opex per rig-day +5') or 0)}.",
           f"The Prospector 5 claim at zero / in full: {_u(_wiv('Prospector 5 claim at zero') or 0)} / {_u(_wiv('Prospector 5 claim paid in full') or 0)}; a USD 200m raise at -15 % on the base case: {_u(_wiv('USD 200m equity raise') or 0)}.",
           f"WACC ±1pp: {_u(_wiv('WACC -1pp') or 0)} / {_u(_wiv('WACC +1pp') or 0)}; no specific premium {_u(_wiv('No specific risk premium') or 0)}; 100 % DCF: TP {_wis('100 % DCF', 'tp', 1)} – still a SELL.",
           f"The bull story (Aramco awards, USD 150-160k) turns the call: DCF {_u(_wiv('Bull story') or 0)}, TP {_wis('Bull story', 'tp', 1)}. The other side, evenly: with the "
           f"EBIT margin at its 2023-2025 average (stress test #4) the DCF is {_u(_st4 or 0)} – a HOLD; 2023-25 were good years for the modern fleet."],
    unknowns=["Day rates per rig and per contract – the largest unknown; the company's averages bound them.",
              "Whether and when the USD 200m Prospector 5 claim is paid, the deductible, wreck-removal and liability costs beyond the insurance, and the DNV finding.",
              "The covenant EBITDA definition (add-backs, JV treatment) and the text of the temporary relief agreed in Nov 2026.",
              "The Saudi Aramco tender outcome and timing; new suspensions if the Gulf ceasefire fails.",
              "Mexican receivables by counterparty and the payment terms of the new bareboat structure.",
              "The intermediate step-ups of the Noble seller's credit; the option strikes outstanding after the 2026 exercises."],
    sources=[("Borr Drilling Form 20-F 2019-2025 (SEC)", "Seven years of statements, fleet, debt, covenants, shareholders, depreciation policy", "2020-2026"),
             ("Borr Q3 2026 interim report, earnings release, presentation and fleet status report (6-K, 18-20 Nov 2026)", "Quarter, balance sheet 30 Sep 2026, debt, guidance, covenant relief, fleet", "18-20 Nov 2026"),
             ("Borr Q4 2024-Q2 2026 releases (6-K); amended RCF (6-K 12 Aug 2026, Ex 4.2)", "Quarters, contracting statistics, refinancing, covenants", "2025-2026"),
             ("Borr Q3 2026 earnings call, Investing.com transcript (secondary)", "Opex/day, stacking costs, capex, interest, rates by region, insurance use", "19 Nov 2026"),
             ("SEC Schedules 13D/13G, Form 4; Oslo Børs NewsWeb (BORR); Finanstilsynet short register", "Owners, insider trades, short interest", "Aug-Nov 2026"),
             ("Yahoo Finance via yfinance", "Prices, consensus, peers, weekly returns for the betas, Brent contract closes, FX", "27-29 Nov 2026"),
             ("U.S. Treasury; EIA (Brent spot, STEO 10 Nov 2026)", "Risk-free rate; oil", "Nov 2026"),
             ("Valaris 10-K 2025 and fleet status report; Noble, ADES, Shelf filings and releases", "Fleet age, competitors, transactions", "2025-2026"),
             ("Case model (Equity Research Toolkit workbook, model_builder/borr_data.py)", "Every estimate, scenario, sensitivity and valuation figure", D)],
)
