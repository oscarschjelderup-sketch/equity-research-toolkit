"""Europris ASA – narrative for the research report (first edition, 27 November 2026). Numbers on the pages come from the Excel model;
model-derived figures in the text below are read from model_builder/europris_data.py (the segment build the workbook is driven by), so the
text, the model and the quarter preview show the same numbers. Facts are from Europris' annual reports 2019-2025, the Q3 2026 report and
presentation, the company's quarterly spreadsheet, NewsWeb, and the open sources in examples/EPR/data/KILDER.md and FORSTAAELSE.md.
Only the `report` key is used by build_report.py; keys are read with deck_case.ct(key, default)."""
import europris_data as E

Q3 = "Europris ASA Q3 2026 report, 29 Oct 2026"
Q3D = "29 Oct 2026"
Q3P = "Europris Q3 2026 presentation, 29 Oct 2026"
AR25 = "Europris annual report 2025 (19 Mar 2026)"
XLS = "Europris quarterly spreadsheet (29 Oct 2026)"
D = "27 Nov 2026"

_b, _p, _q = E._B, E.PNL, E.Q4E
_s = {k: {n: (v, ps) for n, v, ps in E.SOTP_ALL[k]["parts"]} for k in E.SOTP_ALL}
_sv = {k: E.SOTP_ALL[k]["ps"] for k in E.SOTP_ALL}


def _f(x, n=0):
    return f"{x:,.{n}f}".replace(",", " ")


def _pc(x, n=1):
    return f"{x * 100:.{n}f} %"


# ---- derived history used in the text and exhibits (all from the reported figures in europris_data.HIST) ----
H = E.HIST
_Y = E.YEARS
_rev = [H["revA"][i] + H["revB"][i] + H["revC"][i] for i in range(7)]
_inv_days = [H["inv"][i] / -H["cogs"][i] * 365 for i in range(7)]
_pay_days = [H["pay"][i] / -H["cogs"][i] * 365 for i in range(7)]
_rec_days = [H["rec"][i] / _rev[i] * 365 for i in range(7)]
_ccc = [a + c - b for a, b, c in zip(_inv_days, _pay_days, _rec_days)]
_nwc = [H["inv"][i] + H["rec"][i] + H["oca"][i] - H["pay"][i] - H["ocl"][i] for i in range(7)]
_ic = [_nwc[i] + H["ppe"][i] + H["intang"][i] + H["gw"][i] for i in range(7)]
_ebitdaal = [_rev[i] + H["cogs"][i] + H["pers"][i] + H["oth"][i] + H["lease_pay"][i] for i in range(7)]
_ebit_adj = [_ebitdaal[i] + H["da"][i] for i in range(7)]
_ebit = [_rev[i] + H["cogs"][i] + H["pers"][i] + H["oth"][i] + H["da"][i] + H["rou_dep"][i] for i in range(7)]
_roic = [None] + [_ebit_adj[i] * 0.78 / ((_ic[i] + _ic[i - 1]) / 2) for i in range(1, 7)]
_roic_l = [None] + [_ebit[i] * 0.78 / ((_ic[i] + H["rou"][i] + _ic[i - 1] + H["rou"][i - 1]) / 2) for i in range(1, 7)]
_nopm = [_ebit_adj[i] * 0.78 / _rev[i] for i in range(7)]
_turn = [None] + [_rev[i] / ((_ic[i] + _ic[i - 1]) / 2) for i in range(1, 7)]
_W = E._wacc()[0]
_ep = [None] + [(_roic[i] - _W) * (_ic[i] + _ic[i - 1]) / 2 for i in range(1, 7)]
_payout = [H["dps"][i] / e for i, e in enumerate([2.32, 4.86, 6.72, 6.34, 5.64, 5.15, 4.93])]     # reported EPS (weighted shares)
_n_gm26 = _b["n"]["gp"][0] / _b["n"]["rev"][0]
_s_gm26 = _b["s"]["gp"][0] / _b["s"]["rev"][0]
_nm = [a / c for a, c in zip(_b["n_ebit"], _b["n"]["rev"])]
_sm = [a / c if c else 0 for a, c in zip(_b["s_ebit"], _b["s"]["rev"])]
_lev_cap = [(m, m * _p["ebitdaal"][0] - _p["nibd"][0]) for m in (1.0, 1.5, 3.5)]
_Q4FCFF = E.Q4_BRIDGE
try:                                                     # the what-if runs (model_builder/whatif_europris.py, Excel) – read when present
    import json as _json
    import os as _os
    import os
    _WI = _json.load(open(_os.path.join(_os.path.dirname(E.__file__), "whatif_runs_europris.json"), encoding="utf8"))
except (OSError, ValueError):
    _WI = {}


def _wi(tag, key="dcf"):
    base = (_WI.get("Base case") or {}).get(key)
    v = next((x for t, x in _WI.items() if t.startswith(tag)), None)
    if not v or base is None:
        return "n.a."
    return f"{v[key] - base:+.1f}"


def _wiv(tag, key="dcf"):
    v = next((x for t, x in _WI.items() if t.startswith(tag)), None)
    return v[key] if v else None

import statistics as _st
_pm_evebit = _st.median([pz[6][0] for pz in E.PEERS if pz[6][0] is not None])
_pm_pe = _st.median([pz[7][1] for pz in E.PEERS if pz[7][1] is not None])            # forward P/E, Nordic set
_bridge_peer = -((E.MARKET["debt_q"] - E.MARKET["cash_q"]) + E.MARKET["leases_q"]) - E.MARKET["minority_q"] + E.MARKET["other_adj"]
_pv_evebit = (_pm_evebit * _b["ebit"][0] + _bridge_peer) / E.MARKET["shares"]
_pv_pe = _pm_pe * _p["eps"][1]
_peer = (_pv_evebit + _pv_pe) / 2
# memo: all eight peers (Nordic + international) on the same method
_all_evebit = _st.median([pz[6][0] for pz in E.PEERS if pz[6][0] is not None] + [m[3] for m in E.PEERS_MEMO if m[3] is not None])
_all_pe = _st.median([pz[7][1] for pz in E.PEERS if pz[7][1] is not None] + [m[5] for m in E.PEERS_MEMO if m[5] is not None])
_peer_all = ((_all_evebit * _b["ebit"][0] + _bridge_peer) / E.MARKET["shares"] + _all_pe * _p["eps"][1]) / 2
_BASE = _WI.get("Base case") or {}
_TP, _RATING = _BASE.get("tp"), _BASE.get("rating", "")
_DCF = E.SOTP_ALL["base"]["ps"]
_WC = E.WACC_CASES
_HM = E.HIST_MULT
_wlo = min(c[3] for c in _WC[:4])                                       # defensible choices: home-index beta with spot or 3-month rf, size 0-0.75 %
_IMPW = None
try:
    import json as _j2
    _IMPW = _j2.load(open(os.path.join(os.path.dirname(E.__file__), "..", "examples", "EPR", "report", "gate.json"), encoding="utf8"))
except (OSError, ValueError, NameError):
    _IMPW = None

CT = dict(
    cover_title="Europris – Norway pays for the whole company",
    cover_dates="Share price of 26.11.26 (close); first edition after the Q3 2026 report (27.11.26)",
    mgmt=[("EE", "CEO – Espen Eldal", "CEO since April 2020, CFO 2014-2020; 629 098 shares (AR25 note 21)"),
          ("SB", "CFO – Stina C. Byre", "Since January 2021, ex CFO COWI, Orkla"),
          ("AL", "CEO ÖoB – Anders Lorentzson", "Since 1 Nov 2025, ex CEO Hemtex; ICA, Expert")],
    risks=[("Norway like-for-like", "Q2-Q3 2026 at -0.9 % / -0.1 % while Rusta, Normal and Jula grow 7-11 % in Norway.", 3, 3),
           ("ÖoB", "Loss-making since consolidation; the SEK 5bn / 5 % target needs ~11 % growth a year in 2027-28.", 3, 2),
           ("Gross margin and currency", "USD/EUR purchasing with six-month hedges; freight +59 % y/y.", 2, 2),
           ("Costs", "9M 2026 opex +6.2 % in constant currency vs sales +3.1 %.", 2, 3),
           ("Low-value parcels", "No Norwegian duty on Temu/Shein parcels; the EU duty hits the pure plays.", 2, 1)],
    skip_guide=True,
)

CT["report"] = dict(
    kind="Initiation after the Q3 2026 report",
    title="Below consensus on earnings, above the price on value – the upside is the discount rate",
    memo=[
        ("The house gate stops this report", f"After the committee review the DCF ({_DCF:.1f}) is only {_DCF / 84.60 - 1:+.0%} from the price and no driver differs "
         "from what the price implies by 1pp (final-year margin +0.4pp, growth +0.2pp). Under ANALYSE.md 1.3 – no gap, no case – this is not a publishable rated "
         "initiation: the target-based rule says a marginal BUY, the case gate says there is no variant view. This draft is built with the gate skipped and "
         "states the result; the decision (WACC, size premium, or no rating) is the author's."),
        ("What the thesis is", f"Our earnings are BELOW consensus – EPS 2026E {_p['eps'][0]:.2f} vs 5.25, 2027E {_p['eps'][1]:.2f} vs 6.56 (Yahoo, 5 analysts), "
         f"Q4 2026E {_q['eps']:.2f} vs 2.98 – and the whole gap between our value and the price is the cost of capital: we discount at {_pc(E._wacc()[0], 2)}, "
         f"the price implies ~{_pc(E.IMPLIED_WACC, 1)}. Over the defensible WACC choices ({_pc(_WC[0][1], 1)}-{_pc(_WC[3][1], 1)}) the DCF is NOK "
         f"{_wlo:.0f}-{_DCF:.0f}; the stock's own 2019-2025 trading multiples give NOK {min(_HM['v_pe'], _HM['v_ev']):.0f}-{max(_HM['v_pe'], _HM['v_ev']):.0f}."),
        ("Q3 2026 and the run-rate", f"Revenue NOK 3 473m (-1.6 %), EBIT NOK 244m (-4.6 %). Norway's gross margin rose 1.2pp to 45.8 % on private label, but "
         f"chain like-for-like was -0.1 % after -0.9 % in Q2, and Norway's opex grew 6.4 % in nine months against sales +4.0 %; ÖoB's gross margin is up 2.4pp, "
         f"its opex +5.6 % in SEK and its EBIT still -NOK 157m [Q3-26 p3-10]. We expect Q4 2026 revenue of NOK {_f(_q['rev'])}m (consensus 4 659)."),
        ("Against the company's own targets", "Like-for-like 'above the market' is not being delivered; net five openings a year has been one, six and two in "
         "2024-2026; ÖoB's SEK 5bn at 5 % EBIT by end-2028 needs ~11 % growth a year from a 2026 base of ~SEK 4.1bn. Our base case is none of these: Norway "
         f"grows with the market (2.5 %), three net openings a year, ÖoB reaches ~{_pc(_sm[3])} EBIT on the remodelling arithmetic."),
        ("Sum of the parts", f"Norway's existing estate is worth NOK {_s['base']['Norway – existing estate (EST: Norway less openings and pure play)'][1]:.0f} a "
         f"share on our base case, its openings NOK {_s['base']['Norway – net openings 2027E-2033E'][1]:.0f}, the pure plays NOK "
         f"{_s['base']['Norway – pure play: allocation at the 2023 Lekekassen price, 1.05x sales (EST)'][1]:.0f}; ÖoB NOK "
         f"{_s['base']['Sweden – ÖoB'][1]:.0f} (bear {_s['bear']['Sweden – ÖoB'][1]:.0f}, bull {_s['bull']['Sweden – ÖoB'][1]:.0f}); net debt and the Q4 cash flow "
         f"NOK {_s['base']['Net debt 30 Sep 2026, minorities and the Q4 2026E cash flow'][1]:.0f}. DCF NOK {_sv['base']:.0f} (bear {_sv['bear']:.0f}, bull {_sv['bull']:.0f})."),
        ("Valuation and rating", f"70 % DCF (NOK {_DCF:.1f}) and 30 % Nordic peers (NOK {_peer:.1f}: EV/EBIT and forward P/E), rolled forward twelve months: "
         f"target NOK {_TP or 0:.0f}, {_RATING} by the house rule – {'a marginal one' if (_wiv('Base case', 'tp') or 0) < 100 else 'by a margin'}. What flips it: "
         f"a 0.75 % size premium (target {(_wiv('Size premium 0.75', 'tp') or 0):.0f}, {(_wiv('Size premium 0.75', 'rating') or '')}), Norway like-for-like 1pp lower "
         f"({(_wiv('Norway like-for-like -1pp', 'tp') or 0):.0f}, {(_wiv('Norway like-for-like -1pp', 'rating') or '')}), the risk-free rate at its 3-month average "
         f"({(_wiv('Risk-free rate', 'tp') or 0):.0f}, {(_wiv('Risk-free rate', 'rating') or '')}), the bear story ({(_wiv('Bear story', 'tp') or 0):.0f}, "
         f"{(_wiv('Bear story', 'rating') or '')})."),
    ],
    case_lead="The thesis in one sentence: our earnings are below consensus and below the company's targets; the value above the price comes from discounting a "
              "stable Norwegian cash flow at ~8.4 % rather than the ~9 % the price implies – a cost-of-capital call, stated as such, with ÖoB worth about zero.",
    thesis=[f"**Norway is a 13-14 % EBIT-margin business priced like a no-growth one:** segment EBIT NOK {_f(_b['n_ebit'][0])}m in 2026E "
            f"({_pc(_nm[0])}), ROIC ~{_pc(_roic[-1], 0)} on invested capital excluding leases, and the market's EV of ~NOK 14.0bn (net of the Q4 cash) is "
            f"~{(E.MARKET['share_price'] * E.MARKET['shares'] + (E.MARKET['debt_q'] - E.MARKET['cash_q']) + 47.2 - E.MARKET['other_adj']) / _b['n_ebit_adj'][0]:.1f}x Norway's EBIT after rent (EV excl. leases, EBIT adj.). Our base case lets "
            f"the margin drift down to {_pc(_nm[-1])} by 2033; at our {_pc(E._wacc()[0], 1)} WACC the estate alone is worth about the price.",
            "**The base case is not the company's:** like-for-like at market growth (2.5 %) instead of 'above market', three net openings a year instead of "
            "five, opex growing with 4 % wages, and Norway's gross margin back at its 2020-2025 mean (45.1 %) after the FX tailwind of H1 2027.",
            f"**ÖoB is worth about zero in our base case and is priced at zero:** the pilot arithmetic (+12.5 % sales, +2.5pp gross margin per remodelled "
            f"store) takes ÖoB to ~{_pc(_sm[3])} EBIT in 2029, not 5 %, because ÖoB's opex rose 5.6 % in SEK in nine months (Q3 +9.7 %) even with the 2025 ERP costs out of the base, and rent and depreciation "
            f"rise with the remodelling. The bull case (target a year late) adds NOK {_s['bull']['Sweden – ÖoB'][1] - _s['base']['Sweden – ÖoB'][1]:.0f} a share; the bear case "
            f"(closure in 2029 with ~NOK {_f(max(E._build('bear')['exit_cost']))}m of exit costs) removes NOK {_s['base']['Sweden – ÖoB'][1] - _s['bear']['Sweden – ÖoB'][1]:.0f}.",
            "**The balance sheet has room it is not using:** NIBD excl. leases 0.64x EBITDA on the bank's definition at YE2025 (0.63x on ours) against a 3.5x covenant; no buyback since "
            f"2020; dividends of 68-76 % of profit against a 50-60 % policy. At 1.5x the capacity is ~NOK {_f(_lev_cap[1][1] / 1000, 1)}bn (NOK "
            f"{_lev_cap[1][1] / E.MARKET['shares']:.0f} a share) – shown as an exhibit, not in the forecast."],
    risks_down=["Norway's like-for-like stays near zero while competitors open: Rusta five Norwegian stores in autumn 2026, Clas Ohlson +9 % (2025-26); Normal and Jula grew ~11 % / ~7 % on unverified aggregator figures.",
                "ÖoB keeps losing money after the remodelling; the Swedish goodwill (NOK 302m) has 'limited headroom' and the NOK 113m tax asset depends on the turnaround (AR25 notes 11-12).",
                "Freight (Drewry WCI USD 3 485/FEU, +59 % y/y) and a weaker NOK reverse the 2027 currency tailwind; six-month hedges delay but do not remove it.",
                "Opex keeps outgrowing sales (group, 9M 2026: +6.2 % vs +3.1 % in constant currency, Q3-26 p5) – the same operating leverage, in reverse."],
    risks_up=["Christmas 2026: a Norway like-for-like above +3 % in Q4 (Q4 2025 +3.5 %) would show the Q2-Q3 stall was weather and calendar.",
              f"ÖoB's remodelled stores deliver the pilots' +10-15 % in full and national marketing from autumn 2027 adds traffic: the target a year late adds ~NOK {_s['bull']['Sweden – ÖoB'][1] - _s['base']['Sweden – ÖoB'][1]:.0f} a share.",
              "Capital returns: a buyback or an extra dividend from a balance sheet heading for net cash in 2028E."],
    description=["Europris ASA is Norway's largest discount variety retailer: 291 Europris stores (272 directly operated, 19 franchise) on 24 Nov 2026, the web shops "
                 "Lekekassen (100 %) and Strikkemekka (67 %), and since 2 May 2024 the Swedish chain ÖoB (92 stores, all directly operated) [NewsWeb 687263; Q3-26 p8-11].",
                 "Revenue NOK 15.1bn and EBIT NOK 1.39bn in the twelve months to Q3 2026; segment Norway 72 % of sales and more than all of the EBIT, Sweden 28 % "
                 "of sales at an EBIT loss [Q3-26 note 4; XLS].",
                 "The model runs stores × sales per store per segment; like-for-like (reported in value) is the price/mix driver, Norway's pure plays a separate line, "
                 "and the group drivers come from a segment build (Norway, ÖoB) that also values each part."],
    revenue_by_category=dict(year="2025A", rows=[("Retail sales, stores and web", 14096.9), ("Wholesale to franchisees", 643.0), ("Other income (franchise fees etc.)", 138.5)],
                             source=AR25 + " p9 and p135 (revenue 14 739.9 incl. wholesale 643; other income 138.5)", date="19 Mar 2026"),
    targets=[("Norway – like-for-like", "Europris chain LFL growth above the market over time (9M 2026 +3.7 %; Q2 -0.9 %, Q3 -0.1 %)", Q3P + ", p25"),
             ("Norway – stores", "Net average of five new Europris stores a year (net +1 / +6 / +2 in 2024-2026)", Q3P + ", p25"),
             ("Norway – margin", "Increase the EBIT margin over time (13.9 % in 2025)", Q3P + ", p25"),
             ("Sweden – ÖoB", "SEK 5bn sales at a 5 % EBIT margin by the end of 2028 (2025: SEK 4.0bn, -3.7 %)", Q3 + ", p11; 'from the existing stores': Q4 2025 report p12"),
             ("Sweden – 2026", "ÖoB EBIT in line with the 2025 loss (-NOK 157m); improvement from 2027", "Q4 2025 report p12; 'main uplift 2028': Q3 2025 report p11"),
             ("Dividend", "50-60 % of net profit to the parent (paid 68 % for 2024, 76 % for 2025)", AR25 + ", p14 and note 2.4")],
    management=[("EE", "CEO – Espen Eldal", "CEO since April 2020, CFO 2014-2020; 629 098 shares (31 Dec 2025)"),
                ("SB", "CFO – Stina C. Byre", "Since January 2021; ex CFO COWI and Orkla"),
                ("AL", "CEO ÖoB – Anders Lorentzson", "Since 1 Nov 2025; ex CEO Hemtex, background from ICA and Expert"),
                ("PS", "Chair – Per Arthur Sørlie", "Signs the Q3 2026 report as chair (Tom Vidar Rygh chaired at 31 Dec 2025)")],
    owners=dict(rows=[("Folketrygdfondet", 0.146), ("Fidelity (FMR)", 0.082), ("Alfred Berg Kapitalforvaltning", 0.074), ("DNB Asset Management", 0.062),
                      ("Storebrand Asset Management", 0.043), ("Vanguard", 0.041), ("SR-Forvaltning", 0.032), ("KLP Kapitalforvaltning", 0.031),
                      ("Holberg Fonder", 0.028), ("Europris ASA (treasury)", 0.020)],
                source=AR25 + ", note 21 p163 (top 20 at 31 Dec 2025; 166 968 888 shares). FMR notified 8.10 % on 13 Oct 2026 (NewsWeb 684099)", date="31 Dec 2025"),
    swot=dict(strengths=["Norway's #1 discount variety chain, 13.9 % segment EBIT margin in 2025 – above Clas Ohlson (12.7 % LTM, Q1 26/27 report) and Rusta (EBITA 7.8 % LTM, Q1 26/27 report)",
                         "Price leader against discount grocers on everyday goods (Nettavisen, Oct 2025, as cited in AR25 p12); ~4.8m loyalty-club members",
                         "Joint sourcing with Tokmanni (Shanghai) and one central warehouse (Moss)"],
              weaknesses=["ÖoB: flat sales and falling profitability since 2018 (company's words), EBIT -NOK 157m in 2025",
                          "Like-for-like below competitors' growth in Norway in Q2-Q3 2026", "Opex growth above sales growth in 2026"],
              opportunities=["ÖoB remodelling (pilots +5-15 % sales, +2-4pp gross margin); national marketing from autumn 2027",
                             "Stronger NOK vs USD/EUR in H1 2027 purchasing", "Unused balance-sheet capacity (0.64x vs a 3.5x covenant)"],
              threats=["Rusta, Normal, Jula and Clas Ohlson opening in Norway; Action's European roll-out (no Nordic plan found)",
                       "Temu/Shein: no Norwegian duty on low-value parcels (EU duty from 1 Jul 2026 hits the pure plays)",
                       "Freight and currency; wage inflation of ~4 % on a fixed store cost base"]),
    quarter_lead=(f"The Q4 2026 report is due on 27 January 2027. Q4 is half of the year's EBIT (51 % in 2025). Our Q4 is built line by line, not by seasonality: "
                  f"Norway chain like-for-like +1.0 % plus ~0.6pp from new stores, pure play -7 %, Norway gross margin 46.5 % (+0.8pp; Q2 +0.8pp, Q3 +1.2pp), Norway opex "
                  f"+5.0 %; ÖoB like-for-like +2 % in SEK less SEK 20m of lost sales in the ten stores closed for remodelling, ÖoB opex +7 % in SEK (9M +5.6 %, Q3 +9.7 %), SEK/NOK 0.957 (Q4 2025: 1.066). That is "
                  f"Norway EBIT NOK {_f(_q['n_ebit'])}m (647.8), ÖoB NOK {_f(_q['s_ebit'])}m (29.5) and group EBIT NOK {_f(_q['ebit'])}m (677.3) – and ÖoB's 2026 EBIT "
                  f"of NOK {_f(E.SM9['ebit'] + _q['s_ebit'])}m, 'in line with 2025' as guided. Q4 EPS {_q['eps']:.2f} (consensus 2.98). The model's 2026E is these nine months plus this quarter."),
    deep_dives=[
        dict(title="ÖoB: can it reach 3 % or 5 %, and what has been delivered by Q3 2026?",
             question="The market pays nothing for ÖoB. What is the remodelling worth on the company's own pilot figures, and what does the bear case cost?",
             text=["Europris owned 20 % of ÖoB from June 2018 (NOK 115.2m at 7.7x 2018 adjusted EBITDA, settled with 4 349 695 treasury shares on 13 December 2019) "
                   "and bought the remaining 80 % on 2 May 2024 for NOK 200.5m – NOK 251m for 100 % against an implied NOK 574m in 2018 [AR19 p15, note 15 p87; AR25 "
                   "note 15 p159]. The seller paid for part of the decline: ÖoB's revenue was SEK 3 974m in 2018 and SEK 4 051m in 2025, while its peers grew in double digits "
                   "(Q4 2025 report p5). Since consolidation it has lost NOK 102m (eight months of 2024), NOK 157m (2025) and NOK 157m in nine months of 2026 [Q3-26 note 4].",
                   "The plan has three levers – category harmonisation and joint sourcing, execution, and a full store remodelling – and the evidence is mixed. Gross margin "
                   "is up 2.4pp to 32.7 % in nine months and non-food is 28 % of sales (+2pp), but like-for-like is only +1.7 % in SEK with 38 of 92 stores remodelled "
                   "and opex grew 5.6 % in local currency (Q3 alone +9.7 %) with 34 remodellings in the period – even though the 2025 base held the ERP implementation "
                   "costs [Q3-26 p10]. Per store the company states a one-off cost of ~SEK 4.6m (closed 2-3 weeks: SEK 1m "
                   "of lost gross profit, SEK 1.1m extra opex, SEK 2.5m capex) and, after a 12-month ramp, +10-15 % sales and +2-3pp gross margin [Q4-25P p12-13]; "
                   "SEK 300m of capex is needed for the 2028 target [Q3-25 p11].",
                   f"Our base case takes those mid-points (+12.5 %, +2.5pp) on 85 of 92 stores, adds 0.9pp for harmonisation, lets the un-remodelled sales grow with "
                   f"Swedish inflation and keeps opex and rent rising with Swedish wages and CPI. That gives SEK {_f(_b['s']['rev_sek'][3])}m of sales and an EBIT "
                   f"margin of {_pc(_sm[3])} in 2029 – positive, but a long way from 5 %, because the arithmetic that gives ~3 % assumes costs flat in real terms. "
                   f"The bull case is the target a year late (SEK 5.1bn, 5 % in 2029); the bear case is two more loss years and a closure in 2029 with exit costs "
                   f"of ~NOK {_f(max(E._build('bear')['exit_cost']))}m (half of Sweden's lease liability – allocated by its share of D&A, EST – bought out, inventory sold at 60 % of cost, six months of staff costs; goodwill "
                   f"and the tax asset written off without cash)."],
             exhibits=[dict(kind="table", title="ÖoB per year: delivered and modelled (segment Sweden; SEK sales, NOKm EBIT)",
                            headers=["", "2025", "9M 26", "2026E", "2027E", "2028E", "2029E"],
                            rows=[["Sales, SEKm", "4 051", "2 916"] + [_f(_b["s"]["rev_sek"][i]) for i in range(4)],
                                  ["Gross margin", "31.4 %", "32.7 %"] + [_pc(_b["s"]["gp"][i] / _b["s"]["rev"][i]) for i in range(4)],
                                  ["EBIT, NOKm", "-157", "-157"] + [_f(_b["s_ebit"][i]) for i in range(4)],
                                  ["EBIT margin", "-3.7 %", "-5.3 %"] + [_pc(_sm[i]) for i in range(4)],
                                  ["Bull: EBIT margin", "", "", _pc(_sm[0]), "-1.2 %", "3.0 %", "5.0 %"],
                                  ["Bear: EBIT margin", "", "", _pc(_sm[0]), "-5.6 %", "-5.0 %", "closed"]],
                            note="2024 (May-Dec, eight months): SEK 2 804m chain sales, gross margin 31.4 %, EBIT -NOK 102m.",
                            source=Q3 + ", note 4; " + XLS + " ('Segment Sweden'); case model (2026E-2030E, EST)", date=D, left=(0,)),
                       dict(kind="table", title="A remodelled ÖoB store against the cost of capital (EST, SEK m per store, the company's pilot figures)",
                            headers=["Item", "Value", "Source / calculation"],
                            rows=[["Sales per store (2025)", "43.6", "SEK 4 013m chain sales / 92 stores (XLS)"],
                                  ["One-off cost of a remodelling", "4.6", "lost gross profit 1.0 + extra opex 1.1 + capex 2.5 (Q4-25P p12)"],
                                  ["Gross profit from +12.5 % sales at 34 %", "1.9", "mid-point of +10-15 % (Q4-25P p13)"],
                                  ["Gross profit from +2.5pp margin", "1.2", "on 112.5 % of today's sales"],
                                  ["Less variable opex on the extra sales", "-0.2", "15 % of ÖoB's 27 % opex ratio (EST)"],
                                  ["Annual gain before tax (no tax while losses last)", "2.9", "= 63 % a year on 4.6; payback ~1.6 years"],
                                  ["Return needed", f"{_pc(_W)}", "group WACC; the company tests Sweden at 14.6 % before tax (AR25 note 12)"]],
                            source="Q4 2025 presentation p12-13; " + XLS + "; case calculation", date=D, left=(0, 2)),
                       dict(kind="table", title="The price evidence for ÖoB (equity value for 100 %, NOKm)",
                            headers=["Date", "Transaction", "Implied value of 100 %", "Basis", "Source"],
                            rows=[["Jun 2018 / 13 Dec 2019", "20 % for NOK 115.2m, paid in 4 349 695 treasury shares", "574", "7.7x 2018 adjusted EBITDA, adjusted for net debt and NWC", "AR19 p15, note 15 p87"],
                                  ["2 May 2024", "80 % for NOK 200.5m (187.5 in shares + 13 cash)", "251", "option on 2019-2020 EBITDA after arbitration", "AR25 note 15 p159"],
                                  ["2 May 2024", "Purchase price allocation, 100 %", "399", "incl. option fair value 134 and the 20 % at fair value 80; goodwill 291", "AR25 note 15 p159"],
                                  ["27 Nov 2026", "Our base case (DCF, FCFF after rent)", _f(E.OOB_VALUE_BASE), "EBIT margin ~1 % from 2029", "case model (EST)"],
                                  ["27 Nov 2026", "Our bull / bear", f"{_f(_s['bull']['Sweden – ÖoB'][0])} / {_f(_s['bear']['Sweden – ÖoB'][0])}", "target a year late / closure 2029", "case model (EST)"]],
                            source=AR25 + "; Europris annual report 2019; case model", date=D, left=(0, 1, 3, 4), wrap=True),
                       dict(kind="table", title="Bear case: what closing ÖoB in 2029 would cost (EST, NOKm, inputs from the 30 Sep 2026 balance sheet)",
                            headers=["Item", "NOKm", "Input"],
                            rows=[["Leases bought out or sublet at a loss", _f(E.CLOSURE["lease_liab"] * E.CLOSURE["lease_share"]), "50 % of Sweden's ~1/3 of lease liabilities 3 352 (allocation by D&A share, EST)"],
                                  ["Inventory loss", _f(E.CLOSURE["inventory"] * (1 - E.CLOSURE["inv_recovery"])), "977 sold at 60 % of cost (Q3-26 note 4)"],
                                  ["Staff (six months)", _f(max(E._build('bear')['exit_cost']) - E.CLOSURE["lease_liab"] * E.CLOSURE["lease_share"] - E.CLOSURE["inventory"] * (1 - E.CLOSURE["inv_recovery"]) - E.CLOSURE["other"]), "55 % of segment opex, half a year"],
                                  ["Other closure costs", _f(E.CLOSURE["other"]), "EST"],
                                  ["Total exit costs (no tax deduction in Norway)", _f(max(E._build('bear')['exit_cost'])), "booked in 2029E"],
                                  ["Non-cash: goodwill and deferred tax asset written off", "302 + 113", "AR25 notes 11-12; no value effect, ~NOK 2.5 off reported EPS"]],
                            source="Case model (europris_data.CLOSURE), " + Q3 + " p14 and note 4", date=D, left=(0, 2))],
             into_model=[("ÖoB sales in SEK, 2027E-2029E", f"+{_pc(_b['s']['rev_sek'][1] / _b['s']['rev_sek'][0] - 1)} / +{_pc(_b['s']['rev_sek'][2] / _b['s']['rev_sek'][1] - 1)} / +{_pc(_b['s']['rev_sek'][3] / _b['s']['rev_sek'][2] - 1)}", "Drivers | px_b (via the segment build)"),
                         ("ÖoB gross margin 2029E", _pc(_b["s"]["gp"][3] / _b["s"]["rev"][3]), "Drivers | cogs (mix)"),
                         ("ÖoB EBIT margin 2029E (base / bull)", f"{_pc(_sm[3])} / 5.0 %", "segment build; what-if 'ÖoB at the target'"),
                         ("Tax on ÖoB", "none on losses (no tax income recognised in 2026) and none on profits while ~NOK 0.9bn of losses remain", "Drivers | tax")]),
        dict(title="Norway: a cyclical pause or a structural stall?",
             question="Like-for-like was -0.9 % and -0.1 % in Q2 and Q3 2026 while the low-price competitors grew 7-11 % in Norway. Which is it, and what does the model assume?",
             text=["The quarterly series shows a company that has stopped growing faster than its market: +11.8 % and +10.7 % in Q2-Q3 2025, +14.7 % in Q1 2026 helped by Easter "
                   "(~6pp of group sales growth and ~7pp of segment Norway's; no chain figure is given), then -0.9 % and -0.1 % [XLS; Q1-26 p5-6]. The company points to an early summer and a campaign programme that disappointed in Q3, "
                   "and has acted on it [Q3-26 p3]. In nine months footfall and the basket were both up (the basket on volume); in Q3 footfall was slightly down and "
                   "the basket up [Q3-26 p8]. In 2025 the chain grew 7.6 % against 6.7 % for Statistics Norway's variety-retail index [AR25 p12] – the 'above market' target was met in 2025 and missed in 2026.",
                   "The competitors are opening stores in Norway: Rusta had 54 Norwegian stores in April 2026 and opened five more in the autumn, calling Norway its "
                   "fastest-growing market; Clas Ohlson grew 9 % in SEK (FY to April 2026, own report); Jula Norge ~7 % and Normal ~11 % in 2025 on company accounts quoted by an "
                   "aggregator (21st.ai, undated – weak, unverified). Europris opened three stores in 2026 "
                   "and closed one. 'Value stores' (Dollarstore, Europris, Gigaboks, Normal, Rusta) hold 6.4 % of the grocery market on NIQ's definition and grew ~11 % a "
                   "year in 2023-2025 – the channel is growing, Europris' share of it is the question [Dagligvarefasiten 2026, as quoted in FORSTAAELSE.md].",
                   "Temu and Shein: Norway has not followed the EU's EUR 3 duty on low-value parcels (in force 1 Jul 2026; a further EUR 2 fee from 1 Nov 2026 was "
                   "'expected', Q3-26 p8); the Storting asked for a study in June 2026 and the 2027 budget has no parcel fee [Tolletaten, 3 Nov 2026; regjeringen.no, 7 Oct 2026]. The asymmetry cuts both ways: Temu competes "
                   "harder in Norway than in Sweden, where the share of consumers buying from Temu/Shein fell from 18 % to 8 % (Svensk Handel, Oct 2026), and Europris' own "
                   f"web shops are hit in the EU (pure play -6.9 % in Q3). Our base case reads it as a cyclical pause on a structurally contested market: like-for-like "
                   f"2.5 % a year (about market growth, ~0.5 % real), three net openings, and a Norway EBIT margin that drifts from {_pc(_nm[0])} to {_pc(_nm[-1])}. "
                   f"The price implies ~{_pc(E.IMPLIED['lfl'])} like-for-like."],
             exhibits=[dict(kind="bar", title="Europris chain like-for-like by quarter (value, incl. franchise)", x=["Q4 24", "Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26"],
                            series=[("Like-for-like", [0.0484, -0.009, 0.1183, 0.107, 0.0345, 0.1474, -0.0086, -0.0013])], unit="%", legend=False,
                            source=XLS + " ('Segment Norway')", date=Q3D, note="Easter fell in Q2 2025 and in Q1 2026 (Easter added ~6pp to group and ~7pp to segment Norway sales growth in Q1 2026, Q1-26 p5-6)."),
                       dict(kind="bar", title="Like-for-like and sales growth, Europris vs competitors in Norway (latest year)",
                            x=["EPR 25", "EPR 9M26", "Rusta", "Jula", "Normal", "Clas O.", "Nille"],
                            series=[("Growth", [0.076, 0.043, 0.097, 0.070, 0.108, 0.090, 0.062])], unit="%", legend=False,
                            source="Europris XLS (chain sales); Rusta Q4 25/26 report (9 Jun 2026); Clas Ohlson Q1 26/27 (3 Sep 2026); Jula, Normal, Nille: company accounts via 21st.ai (WEAK, unverified)",
                            date=D, note="Jula, Normal and Nille are aggregator figures (undated, accounting year not checked). Periods differ: Rusta May 2025-Apr 2026 in local currency, Clas Ohlson FY to Apr 2026 in SEK, Jula/Normal/Nille calendar 2025. Europris = chain sales incl. new stores."),
                       dict(kind="table", title="What the model assumes for Norway against the company's targets and the price",
                            headers=["Driver", "Company target", "Our base case", "Bull / bear", "What the price implies"],
                            rows=[["Like-for-like", "above the market", "2.5 % a year (market)", "3.5 % / 1.0 %", f"~{_pc(E.IMPLIED['lfl'])} (ÖoB at base)"],
                                  ["Net openings", "5 a year", "3 a year (delivered 2024-26)", "5 / 1", "–"],
                                  ["Gross margin", "–", "45.6 % 2027, 45.1 % long run", "+0.3pp / -0.5pp", "–"],
                                  ["EBIT margin", "increase over time", f"{_pc(_nm[1])} → {_pc(_nm[-1])}", f"{_pc(E._build('bull')['n_ebit'][-1] / E._build('bull')['n']['rev'][-1])} / {_pc(E._build('bear')['n_ebit'][-1] / E._build('bear')['n']['rev'][-1])} (2033)", "–"]],
                            source=Q3P + " p25; case model", date=D, left=(0, 1, 2, 3, 4))],
             into_model=[("Europris chain like-for-like 2027E-2033E", "2.5 % a year", "Drivers | px_a"), ("Net new Europris stores", "+2 (2026E), +3 a year after", "Drivers | net_a"),
                         ("Norway opex", "75 % grows with cost inflation (3.6 % 2027, 3.0 % from 2029) and stores, 25 % with sales", "segment build → Drivers | pers_var, oth_var"),
                         ("Pure play", "-3.4 % 2026E, -2 % 2027E (EU duty), +2 % after", "Drivers | px_c")]),
        dict(title="Gross margin and currency: the lag that helps Norway in 2027 and hurts ÖoB",
             question="Purchases are in USD and EUR, hedged up to six months without hedge accounting. What does the 2026 currency move do to 2027, and what does the model keep for the long run?",
             text=["Europris buys most goods directly from manufacturers, about a quarter through the joint office with Tokmanni in Shanghai, mainly in USD and EUR, and "
                   "hedges purchase orders with forwards for up to six months; realised and unrealised effects run through COGS [AR25 p6, p11, notes 2 and 19]. The "
                   "company's sensitivity is a balance-sheet one (±10 % USD/NOK = ∓NOK 49m after tax on forwards and payables); the economic exposure is larger and "
                   "arrives two to three quarters late. The share of COGS bought in foreign currency is not disclosed.",
                   "Norway's gross margin moved within 43.4-46.9 % in 2020-2025 (mean 45.1 %); 2024's pressure came from purchasing currencies and Red Sea freight "
                   "surcharges [AR24]. In November 2026 the NOK is 5-10 % stronger against USD and EUR than a year earlier (USD/NOK 9.77, EUR/NOK 10.72) while the SEK is 7 % "
                   "weaker against USD and 14 % weaker against CNY; container freight Shanghai-Rotterdam is +59 % y/y (Drewry WCI USD 3 485/FEU) [Norges Bank; Riksbank; Drewry].",
                   f"The model takes Norway's gross margin to 45.6 % in 2027 (the H1 tailwind net of freight) and back to the 2020-2025 mean of 45.1 % from 2029 – no "
                   f"currency gain in the terminal year. ÖoB gets -0.5pp in 2027 for the weak SEK. With half of COGS in USD/EUR and half of a move passed on (both EST), "
                   f"a 5 % stronger NOK is worth ~NOK {_f(E.FX_SHARE * 0.05 * (1 - E.FX_PASS) * (_b['n']['rev'][1] - _b['n']['gp'][1]))}m of gross profit for a year – the "
                   f"what-if runs show it is worth {_wi('NOK 5 % stronger')} NOK a share, because it does not last."],
             exhibits=[dict(kind="line", title="Gross margin: group 2019-2025 (Norway only to 2023) and the segments 2024-2026E",
                            x=["2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026E", "2027E", "2028E", "2029E"],
                            series=[("Group / Norway to 2023", [0.432, 0.434, 0.469, 0.464, 0.443, 0.417, 0.409] + [_b["gp"][i] / _b["rev"][i] for i in range(4)]),
                                    ("Norway segment", [None, None, None, None, 0.443, 0.447, 0.447] + [_b["n"]["gp"][i] / _b["n"]["rev"][i] for i in range(4)]),
                                    ("Sweden (ÖoB)", [None] * 5 + [0.314, 0.314] + [_b["s"]["gp"][i] / _b["s"]["rev"][i] for i in range(4)])],
                            unit="%", source="Europris annual reports 2019-2025; " + XLS + "; case model (2026E-2029E, EST)", date=D),
                       dict(kind="bar", title="Unrealised currency effects inside COGS (NOKm; positive = gain)", x=["2019", "2020", "2021", "2022", "2023", "2024", "2025", "9M 26"],
                            series=[("Unrealised FX in COGS", [-20.3, -30.0, 49.0, -14.0, -14.0, 18.0, -8.0, 11.0])], legend=False,
                            source="Europris annual reports 2019-2024 (directors' reports); Q4 2025 report p7; Q3 2026 report p5", date=Q3D),
                       dict(kind="table", title="Currency on purchasing – what the what-if runs show (NOK per share)",
                            headers=["Change (2027E only, half passed on to prices)", "DCF effect"],
                            rows=[["NOK 5 % stronger vs USD/EUR (Norway)", _wi("NOK 5 % stronger")], ["NOK 5 % weaker (Norway)", _wi("NOK 5 % weaker")],
                                  ["SEK 5 % weaker vs USD/EUR (ÖoB)", _wi("SEK 5 % weaker")], ["SEK 5 % stronger (ÖoB)", _wi("SEK 5 % stronger")],
                                  ["Gross margin -0.5pp in every year from 2027E", _wi("Gross margin -0.5pp")], ["Gross margin +0.5pp in every year from 2027E", _wi("Gross margin +0.5pp")]],
                            source="Case model, whatif_europris.py", date=D, left=(0,))],
             into_model=[("Norway gross margin", "45.3 % 2026E, 45.6 % 2027E, 45.3 % 2028E, 45.1 % from 2029E", "Drivers | cogs (mix)"),
                         ("ÖoB gross margin, currency", "-0.5pp in 2027E (weak SEK vs USD/CNY)", "segment build"),
                         ("Currency share of COGS / pass-through", f"{_pc(E.FX_SHARE, 0)} / {_pc(E.FX_PASS, 0)} (EST – not disclosed)", "what-if runs")]),
        dict(title="Returns and cash: ROIC, economic profit, working capital and the leverage the company does not use",
             question="What does Europris earn on its capital, where does the cash go between EBITDA and the dividend, and what does a new store earn against the WACC?",
             text=[f"ROIC = NOPAT margin × invested-capital turnover. Excluding leases (FCFF after rent, our basis) Europris earned {_pc(_roic[-1])} in 2025: a NOPAT margin "
                   f"of {_pc(_nopm[-1])} on {_turn[-1]:.2f}x turnover of NOK ~5.1bn of invested capital (working capital, fixed assets, NOK 2.5bn of goodwill). Including the "
                   f"right-of-use assets and EBIT after IFRS 16 it is {_pc(_roic_l[-1])}. Against our WACC of {_pc(_W)} that is an economic profit of NOK "
                   f"~{_f(_ep[-1])}m in 2025 (NOK {_f(_ep[3])}m in 2022 at the post-pandemic peak). The INCREMENTAL return is the warning: from 2021 to 2025 NOPAT fell "
                   f"while invested capital rose ~NOK 1.9bn (pure plays, ÖoB, inventory) – which is why the terminal RONIC is 10 %, not today's ROIC. ÖoB dragged both down: segment EBIT on segment assets was 15.2 % in "
                   f"Norway and -6.2 % in Sweden in 2025 (AR25 note 4).",
                   f"Working capital is the cash lever. Inventory days rose from {_inv_days[4]:.0f} (2023) to {_inv_days[6]:.0f} (2025) of COGS and the cash conversion "
                   f"cycle from {_ccc[4]:.0f} to {_ccc[6]:.0f} days as ÖoB came in; at 30 September inventory is NOK 3 697m ahead of Christmas. Lease interest sits in "
                   f"operating cash flow (NOK 134m in 2025); principal (891) in financing. In 2025 EBITDA of 2 379 became CFO of 1 471 after net interest (265), tax (247) "
                   f"and a working-capital build (396); after lease principal and capex NOK 448m was left, against dividends of 573.",
                   f"A new Europris store costs NOK 2.4m of capex [Q3-26P p28] and ~NOK 3m of working capital (10 % of sales, EST). At 80 % of the chain's average sales "
                   f"(NOK 34.7m in 2025) and Norway's 13 % EBIT margin after rent it earns ~NOK 3.6m a year before tax – far above the cost of capital; that is why the "
                   f"three openings a year add NOK {_s['base']['Norway – net openings 2027E-2033E'][1]:.0f} a share. The balance sheet: NIBD excl. leases 0.64x the bank's "
                   f"EBITDA at YE2025 (bank definition) against a 3.5x covenant, NOK 1 475m undrawn at 30 Sep 2026, no buyback since 2020. On our base case net debt turns to net cash in 2028E."],
             exhibits=[dict(kind="table", title="ROIC tree and economic profit, 2020-2025 (pre-IFRS 16, NOPAT at 22 %)",
                            headers=["", "2020", "2021", "2022", "2023", "2024", "2025"],
                            rows=[["NOPAT margin"] + [_pc(x) for x in _nopm[1:]], ["Invested-capital turnover (x)"] + [f"{x:.2f}" for x in _turn[1:]],
                                  ["ROIC excl. leases"] + [_pc(x) for x in _roic[1:]], ["ROIC incl. right-of-use assets (EBIT IFRS 16)"] + [_pc(x) for x in _roic_l[1:]],
                                  ["Economic profit at our WACC (NOKm)"] + [_f(x) for x in _ep[1:]],
                                  ["Incremental ROIC vs 2021 (ΔNOPAT / Δcapital)"] + ["–", "–"] + [_pc((_ebit_adj[i] - _ebit_adj[2]) * 0.78 / (_ic[i] - _ic[2])) for i in range(3, 7)]],
                            source="Europris annual reports 2019-2025 (case calculation); 2024-2025 include ÖoB (from 2 May 2024)", date=D, left=(0,)),
                       dict(kind="table", title="Working-capital days (year end)", headers=["", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
                            rows=[["Inventory days (on COGS)"] + [f"{x:.0f}" for x in _inv_days], ["Receivable days (on revenue)"] + [f"{x:.0f}" for x in _rec_days],
                                  ["Payable days (on COGS)"] + [f"{x:.0f}" for x in _pay_days], ["Cash conversion cycle"] + [f"{x:.0f}" for x in _ccc]],
                            source="Europris annual reports 2019-2025 (case calculation)", date=D, left=(0,), note="2024 COGS holds eight months of ÖoB against a full year-end inventory."),
                       dict(kind="waterfall", title="2025: from EBITDA to the dividend (NOKm)", labels=["EBITDA", "Interest", "Tax", "NWC", "Leases", "Capex", "FCF"],
                            values=[2379, -265, -247, -396, -891, -131, 448], totals=[0, 6], source=AR25 + " p139 (cash flow), note 14", date="19 Mar 2026",
                            note="Interest paid incl. lease interest 134 sits in operating cash flow; dividends paid 573."),
                       dict(kind="table", title="Leverage capacity – an exhibit, not a forecast (NIBD / EBITDA after leases; NOKm above the YE2026E NIBD)",
                            headers=["Leverage", "NIBD", "Capacity", "NOK/share"],
                            rows=[[f"{m:.1f}x" + (" (covenant)" if m == 3.5 else ""), _f(m * _p["ebitdaal"][0]), _f(c), f"{c / E.MARKET['shares']:.0f}"] for m, c in _lev_cap],
                            source=f"Case model (2026E EBITDA after leases {_f(_p['ebitdaal'][0])}, NIBD {_f(_p['nibd'][0])}); covenant AR25 note 22", date=D, left=(0,)),
                       dict(kind="table", title="Dividends: the policy and what was paid", headers=["", "2019", "2020", "2021", "2022", "2023", "2024", "2025"],
                            rows=[["DPS (NOK)"] + [f"{x:.2f}" for x in H["dps"]], ["Payout of reported EPS"] + [_pc(x, 0) for x in _payout]],
                            source="Europris annual reports 2019-2025; policy 50-60 % (Q3-26P p25)", date=D, left=(0,))],
             into_model=[("NWC", "10.0 % of revenue at year end (2025: 10.1 %)", "Drivers | nwc"), ("Capex", "2026E 263; 2027E 248; then ~1.1 % of revenue (≥ D&A)", "Drivers | mcapex, capex_loc"),
                         ("Payout / buybacks", "DPS held at NOK 3.75 in 2026E-2027E (74 % / 65 %), then 60 % (top of the policy) / none", "Drivers | payout; bb_on = 0"),
                         ("Q4 2026E cash flow after the balance sheet", f"NOK {_f(_Q4FCFF['fcff'])}m less the stub = {_f(E.MARKET['other_adj'])} in the EV bridge", "Inputs | other_adj")]),
        dict(title="Sum of the parts – and what the price implies",
             question="Norway estate, Norway openings, pure play, ÖoB and the balance sheet, per share, in each scenario; and the share price read backwards.",
             text=[f"Each part is valued on the workbook's own terms (FCFF after rent, WACC {_pc(_W)}, terminal growth 2 %, RONIC 10 %): Norway's FCFF taxed at 22 %, "
                   f"ÖoB's with no tax while its losses last, working capital split by sales; the openings are the difference between the model with and without them; the "
                   f"pure plays are an ALLOCATION carved out of Norway at the one price paid for them (NOK 212m for 33 % of Lekekassen in 2023, 1.05x sales) – a lower figure "
                   f"moves value into the estate, not out of the total. The parts add up to the DCF in every scenario.",
                   "Lease liabilities (NOK 3 352m) are not deducted: the cash flows are after lease payments (one lease basis, ANALYSE.md 1.2). Net debt is the 30 September "
                   f"balance sheet (NIBD 1 401) plus the Q4 2026E cash flow the stub does not capture (NOK {_f(E.MARKET['other_adj'])}m: Christmas releases the seasonal "
                   f"working capital) – equivalent to valuing on a year-end 2026E NIBD of ~NOK {_f(_Q4FCFF['nibd_ye'])}m.",
                   f"Read backwards, the share price of NOK 84.60 implies Norway like-for-like of ~{_pc(E.IMPLIED['lfl'])} a year with ÖoB on our base case, or – with "
                   f"Norway on ours – ÖoB at ~{_pc(E.IMPLIED['oob_m2030'])} EBIT for ever (ÖoB lost 3.7 % in 2025; closing it costs NOK {-_s['bear']['Sweden – ÖoB'][1]:.0f} a share in our bear). The workbook's own reverse DCF solves the group margin and the WACC "
                   f"(valuation section)."],
             exhibits=[dict(kind="table", title="Sum of the parts per scenario (NOK per share)", headers=["Part", "Bear", "Base", "Bull"],
                            rows=[[k.replace(" (EST: Norway less openings and pure play)", ""), f"{_s['bear'][k][1]:.1f}", f"{_s['base'][k][1]:.1f}", f"{_s['bull'][k][1]:.1f}"] for k, _v, _ps in E.SOTP_ALL["base"]["parts"]]
                                 + [["DCF value per share", f"{_sv['bear']:.1f}", f"{_sv['base']:.1f}", f"{_sv['bull']:.1f}"],
                                    ["Memo: lease liabilities (not deducted – FCFF after rent)", "3 352", "3 352", "3 352"]],
                            source="Case model (europris_data.sotp on the workbook's formulas)", date=D, left=(0,)),
                       dict(kind="table", title="The fourth quarter after the balance sheet: 30 Sep 2026 → year-end 2026E (NOKm, EST)",
                            headers=["Item", "NOKm", "Note"],
                            rows=[["NIBD excl. leases, 30 Sep 2026", "1 401", "Q3-26 p4 (company APM)"],
                                  ["Q4E EBIT adj. after tax", _f(_Q4FCFF["nopat"]), f"EBIT {_f(_q['ebit'])} less lease interest, at the 2026E tax rate"],
                                  ["+ D&A of owned assets − capex", _f(_Q4FCFF["da_own"] + _Q4FCFF["capex"]), "41 − 60"],
                                  ["+ release of working capital", _f(_Q4FCFF["d_nwc"]), "NWC 1 765 at 30 Sep (incl. the interim tax accrual) → 10 % of 2026E sales"],
                                  ["− net interest after tax", _f(-_Q4FCFF["netfin_x"] * (1 - E.BASE["tax"][0])), ""],
                                  ["NIBD year-end 2026E from 30 Sep", _f(_Q4FCFF["nibd_ye"]), "the workbook's annual roll from YE2025: " + _f(_p["nibd"][0]) + " (difference: lease depreciation vs principal, FX)"],
                                  ["In the EV bridge: Q4E FCFF less the stub", _f(E.MARKET["other_adj"]), f"{_f(_Q4FCFF['fcff'])} − 9.6 % × {_f(E.FCFF_2026_MODEL)}"],
                                  ["Alternative reading of 'Provisions' (deferred tax, non-cash)", f"+{_f(E.TAX_ACCRUAL_Q3)}", f"release 432 instead of 268: +NOK {E.PROV_ALT_PS:.1f} a share – unconfirmed, ask IR"]],
                            source=Q3 + " p14; case model", date=D, left=(0, 2)),
                       dict(kind="table", title="Kill criteria with dates – exported with the estimates (kill list); none breached on 27 Nov 2026",
                            headers=["#", "We are wrong if …", "Latest", "Measured"],
                            rows=[["1", "Europris chain like-for-like below -2.0 % in Q4 2026", "Q3 2026: -0.1 %", "Q4 report, 27 Jan 2027"],
                                  ["2a", "ÖoB EBIT for 2026 below -NOK 180m", f"9M 2026: -157; our 2026E {_f(_b['s_ebit'][0])}", "Q4 report, 27 Jan 2027"],
                                  ["2b", "ÖoB EBIT in H1 2027 worse than H1 2026 (-NOK 107m)", "H1 2026: -107", "H1 report, 9 Jul 2027"],
                                  ["3", "Norway gross margin, last twelve months, below 44.0 %", "LTM Q3 2026: 45.0 %", "every quarter from 27 Jan 2027"],
                                  ["4", "Inventory days above 165 at year-end 2026", "YE2025: 149", "Q4 report, 27 Jan 2027"],
                                  ["5", "NIBD / EBITDA excl. IFRS 16 above 1.5x at year-end 2026", "YE2025: 0.64x (covenant 3.5x)", "Q4 report, 27 Jan 2027"],
                                  ["6", "Swedish goodwill (NOK 302m) impaired (non-cash; ~NOK 1.8 off reported EPS)", "headroom 'limited' (AR25)", "annual report, 17 Mar 2027"],
                                  ["7", "Workbook rows: gross margin < 39.5 %, EBIT adj. margin < 6.5 %, cash conversion < 30 %, NIBD/EBITDAaL > 1.5x", "2025A: 40.9 % / 8.1 % / 44 % / 0.63x", "each annual report"]],
                            source="europris_data.KILL / KILL_TEXT; company reports", date=D, left=(1, 2, 3))],
             into_model=[("EV bridge", f"NIBD 30 Sep 2026 1 401, minorities 47, Q4E cash {_f(E.MARKET['other_adj'])}", "Inputs | debt, cash, minority, other_adj"),
                         ("Pure play", "carved out of Norway at 1.05x 2026E sales (EST)", "SOTP only")]),
        dict(title="The cost of capital – where the upside comes from",
             question="Our earnings are below consensus, so the value above the price is the discount rate. Which beta, which risk-free rate, which size premium – and what does each choice do?",
             text=[f"Beta: the four Nordic peers regressed on their home indices (Yahoo adjusted closes to 26 Nov 2026), Blume-adjusted (0.67 × raw + 0.33) and unlevered "
                   f"with financial debt excluding leases (the WACC excludes leases because the cash flows are after rent). Median unlevered beta {E._wacc()[2]:.3f}, "
                   f"relevered at D/V 10 % to {E._wacc()[3]:.2f}; Ke {_pc(E._wacc()[1], 2)}, WACC {_pc(E._wacc()[0], 2)}. Europris's own beta is LOWER – 0.62 on five years "
                   f"of monthly returns, 0.42 on two years of weekly – but with R² below 0.1 and a 95 % interval of 0.1-1.1 it cannot carry a WACC on its own. The "
                   f"international discounters (B&M, Dollarama, Dollar General, Five Below) are shown as a memo: their Yahoo betas (0.19-1.10) measure other markets.",
                   "Risk-free rate: house practice is the 10-year Norwegian government yield on the valuation date (4.165 % on 26 Nov 2026, the latest Norges Bank fix); "
                   "the 3-month average (4.46 %) is shown as a sensitivity. Size premium: ANALYSE.md 1.2 sets 0 % above a NOK 5bn market cap (Europris NOK 13.8bn); the SATS "
                   "(1.0 %) and Elkem (0.75 %) cases applied one anyway – the inconsistency is flagged for the author, and the what-if runs show that a 0.75 % premium turns "
                   f"the rating to HOLD. The price itself implies a WACC of ~{_pc(E.IMPLIED_WACC, 1)}.",
                   f"A cross-check without any WACC: at its own median 2019-2025 year-end multiples (P/E {_HM['pe_med']:.1f}x on reported EPS, EV/EBIT adj. "
                   f"{_HM['ev_med']:.1f}x) Europris is worth NOK {_HM['v_pe']:.0f}-{_HM['v_ev']:.0f} on 2027E – close to the price, below our DCF."],
             exhibits=[dict(kind="table", title="Nordic peer betas on their home indices (OLS to 26 Nov 2026)",
                            headers=["Peer", "Index, window", "Raw β (SE)", "n", "D/E", "βu Blume"],
                            rows=[[n, {"OMX Helsinki 25": "OMXH25", "OMXSPI": "OMXSPI", "OSEBX": "OSEBX"}[E.HOME_BETAS[n][0]] + (" 5y m" if "5y" in E.HOME_BETAS[n][1] else " 3y w"),
                                   f"{E.HOME_BETAS[n][2]:.2f} ({E.HOME_BETAS[n][3]:.2f})", str(E.HOME_BETAS[n][4]), _pc(pz[11], 0),
                                   f"{(0.67 * pz[10] + 0.33) / (1 + (1 - pz[12]) * pz[11]):.3f}"]
                                  for pz in E.PEERS for n in [pz[0]]]
                                 + [["Median → WACC", "", "", "", "", f"{E._wacc()[2]:.3f}"],
                                    ["Europris (memo)", "OSEBX 5y m / 2y w", "0.62 (0.26) / 0.42 (0.17)", "61 / 106", "–", "R² 0.09 / 0.06"]],
                            source="Yahoo Finance adjusted closes; own OLS (europris_data.HOME_BETAS, OWN_BETA); Blume = 0.67 × raw + 0.33; D/E ex leases (Yahoo balance sheets)", date=D, left=(0, 1)),
                       dict(kind="table", title="International discounters – memo only (not in the median or the peer value)",
                            headers=["Peer", "Ctry", "Yahoo raw β", "EV/EBIT LTM", "P/E LTM", "P/E fwd"],
                            rows=[[m[0], m[1], f"{m[6]:.2f}", (f"{m[3]:.1f}x" if m[3] else "n.m."), f"{m[4]:.1f}x", f"{m[5]:.1f}x"] for m in E.PEERS_MEMO],
                            source="Yahoo Finance, 27 Nov 2026 (Dollar General, Five Below: US GAAP – EV multiples not comparable)", date=D, left=(0, 1)),
                       dict(kind="table", title="The DCF over the WACC choices (base-case forecast; NOK per share)",
                            headers=["Choice", "WACC", "Ke", "DCF"],
                            rows=[[c[0], _pc(c[1], 2), _pc(c[2], 2), f"{c[3]:.1f}"] for c in _WC]
                                 + [["Implied by the share price of NOK 84.60", _pc(E.IMPLIED_WACC, 2), "–", "84.6"]],
                            source="Case model (europris_data.WACC_CASES on the workbook's formulas); Norges Bank; ANALYSE.md 1.2", date=D, left=(0,)),
                       dict(kind="table", title="Europris's own year-end multiples, 2019-2025 (reported EPS; EV excl. leases)",
                            headers=["Year", "Price", "EPS", "P/E", "EV (NOKm)", "EBIT adj.", "EV/EBIT adj."],
                            rows=[[str(y), f"{pr:.2f}", f"{ep:.2f}", f"{pe:.1f}x", _f(ev), _f(ea), f"{x:.1f}x"] for y, pr, ep, pe, ev, ea, x in _HM["rows"]]
                                 + [["Median", "", "", f"{_HM['pe_med']:.1f}x", "", "", f"{_HM['ev_med']:.1f}x"],
                                    ["On 2027E", "", "", f"NOK {_HM['v_pe']:.0f}", "", "", f"NOK {_HM['v_ev']:.0f}"]],
                            source="Europris annual reports 2019-2025 (prices, EPS, balance sheets); 2019-2023 are Norway-only years; case model (2027E)", date=D, left=(0,))],
             into_model=[("Unlevered beta", f"{E._wacc()[2]:.3f} (Nordic home-index median)", "WACC | peer table (PEERS raw beta)"),
                         ("Risk-free rate / size premium", "4.165 % spot / 0 % (ANALYSE.md 1.2)", "WACC | rf, size"),
                         ("Terminal RONIC", "10 % (~1.2x WACC)", "Drivers | ronic")]),
    ],
    competition={
        "Norway": dict(intro="Europris: 291 stores, NOK 10 590m segment sales in 2025, chain like-for-like -0.1 % in Q3 2026 and +3.7 % in nine months. Competitors' Norwegian figures "
                             "come from their reports or company accounts; store counts dated as found.",
                       headers=["Operator", "Format", "Stores in Norway (date)", "Sales in Norway (period)", "Growth (latest)", "Source", "Observed"],
                       rows=[("Europris", "Discount variety", "291 (24 Nov 2026)", "NOK 10 590m (2025, segment)", "LFL Q3 26 -0.1 %; 9M +3.7 %", "NewsWeb 687263; Q3-26", D),
                             ("Rusta", "Discount variety (home, garden, season)", "54 (30 Apr 2026) + 5 in autumn 2026", "SEK 2 675m (May 25-Apr 26)", "+9.7 % local currency", "Rusta Q4 25/26 report; release 26 Aug 2026", D),
                             ("Jula", "DIY, home, garden, leisure", "44 (30 Jun 2026)", "NOK 3 364m (2025, Jula Norge AS)", "+7.0 % (weak, unverified)", "Jula release 30 Jun 2026; 21st.ai (aggregator)", D),
                             ("Biltema", "Car, boat, DIY, home", "66 (2025)", "NOK 5 644m (2025)", "+5.8 % (weak, unverified)", "Biltema Norge; 21st.ai (aggregator)", D),
                             ("Clas Ohlson", "Hardware, home, electronics", "103 (4 Jun 2026)", "SEK 5 116m (May 25-Apr 26)", "+9 % (SEK)", "Clas Ohlson Q1 26/27; release 6 Nov 2026", D),
                             ("Normal", "Discount drugstore, brands", "~198 (Apr 2026, job ad – weak)", "NOK 5 313m (2025?)", "+10.8 % (weak, unverified)", "21st.ai (aggregator); FINN", D),
                             ("Nille", "Discount variety (home, season, party)", "~290 (2026, job ads – weak)", "NOK 1 772m (2025)", "+6.2 % (weak, unverified)", "21st.ai (aggregator)", D),
                             ("Temu / Shein", "Cross-border marketplace", "–", "not available", "41 % of Norwegian online shoppers bought on Temu (2025)", "PostNord, spring 2026", D)],
                       takeaway="The competitors that report (Rusta, Clas Ohlson) grew faster than Europris' like-for-like in 2026 and are adding stores; the unlisted ones point the same way on weaker sources. The base case gives "
                                "Norway market growth (2.5 %) and a slowly falling margin; the bear case 1 % like-for-like with promotions."),
        "Sweden": dict(intro="ÖoB: 92 stores, SEK 4 013m chain sales in 2025, like-for-like +2.1 % in Q3 2026 – number three by sales behind Rusta (SEK 7.5bn, FY 25/26) and Dollarstore (SEK 5.0bn, 2024).",
                       headers=["Operator", "Format", "Stores in Sweden (date)", "Sales in Sweden (period)", "Growth (latest)", "Source", "Observed"],
                       rows=[("ÖoB (Europris)", "Discount variety", "92 (30 Sep 2026)", "SEK 4 013m (2025, chain)", "LFL Q3 26 +2.1 %; 9M +1.7 %", "Q3-26 p9", D),
                             ("Rusta", "Discount variety", "125 (30 Apr 2026)", "SEK 7 466m (FY 25/26)", "+8.8 %", "Rusta Q4 25/26 report", D),
                             ("Dollarstore (Tokmanni)", "Discount variety", "143 (30 Sep 2026)", "SEK 4 977m (2024, Dollarstore AB)", "Q3 26 +10.2 %, LFL +3.0 %", "Tokmanni Q3 2026 review (6 Nov 2026)", D),
                             ("Jula", "DIY, home, leisure", "75 (30 Jun 2026)", "SEK 7 932m (2025, Jula AB)", "+8 %", "Jula release; Allabolag", D),
                             ("Biltema", "Car, DIY, home", "64 (Nov 2025)", "SEK 7 665m (2025)", "not available", "Biltema Sweden; Allabolag", D),
                             ("Normal", "Discount drugstore", "133 (Oct 2024)", "SEK 3 229m (2025)", "+19.8 %", "Syna", D),
                             ("Lidl", "Discount grocery with weekly non-food", "210 (Jan 2026)", "not available", "not available", "Lidl Sverige press room", D)],
                       takeaway="Tokmanni wrote down Dollarstore (EUR 24.3m goodwill, EUR 12.0m inventory) in 2026: the segment is hard for everyone. The EU parcel duty eases Temu for ÖoB."),
    },
    macro=dict(columns=["Norway", "Sweden"],
               rows=[("Policy rate", "4.50 % (unchanged 5 Nov; +25bp 24 Sep)", "2.00 % (+25bp 4 Nov)", "Norges Bank; Riksbank", "Nov 2026"),
                     ("CPI / core, Oct 2026", "3.6 % / 2.7 %", "0.9 % / CPIF 1.1 %", "SSB; SCB", "Oct 2026"),
                     ("Food prices / furniture and household goods", "+1.4 % / -1.4 %", "-7.0 % (temporary VAT cut, reversed from 2027) / -1.6 %", "SSB; SCB", "Oct 2026"),
                     ("Retail volume", "-0.4 % y/y; department stores (47.1) 0.0 %", "+5.5 % y/y (Sep)", "SSB varehandelsindeksen; SCB", "Oct / Sep 2026"),
                     ("Consumer confidence", "Q4: -22.5, record saving intentions", "KI households 90.3 (Oct 94.2)", "Finans Norge; Konjunkturinstitutet", "Q4 / Nov 2026"),
                     ("Wages 2026E / 2027E", "4.4 % / 4.0 %", "~3.5 % / 3.4 %", "Norges Bank MPR 3/26; Konjunkturinstitutet", "Sep 2026"),
                     ("USD/NOK; EUR/NOK; SEK/NOK", "9.77 (-4.6 % y/y); 10.72 (-9.5 %); 0.957", "USD/SEK 10.21 (+7.1 %)", "Norges Bank; Riksbank", "26 Nov 2026"),
                     ("10-year government bond", "4.165 % (26 Nov 2026)", "–", "Norges Bank", "26 Nov 2026"),
                     ("Container freight Shanghai-Rotterdam", "USD 3 485/FEU (+59 % y/y)", "same", "Drewry WCI", "26 Nov 2026")],
               bullets=["**Wages → opex:** personnel is 60 % of group opex (2 238 of 3 700 in 2025, AR25; no segment split); 4.0 % wage growth in 2027 against 2.5 % like-for-like is the margin drift in the base case.",
                        "**CPI → rent:** most leases are CPI-indexed (Q3-26P p28); Norwegian CPI 2.6 % in 2027 is the rent line, Swedish CPIF ~1.5 % for ÖoB.",
                        "**Currency → gross margin with a lag:** NOK strength helps Norway's 2027 purchasing; the weak SEK hurts ÖoB's.",
                        f"**Rates → WACC:** risk-free 4.17 % (spot; 4.46 % on the 3-month average) and a 125bp spread give a WACC of {_pc(E._wacc()[0], 1)}; each 1pp on the WACC is ~NOK 12 a share."],
               exhibits=[dict(kind="bar", title="Policy rates and CPI, latest (%)", x=["Norway policy", "Norway CPI", "Sweden policy", "Sweden CPIF"],
                              series=[("Latest", [0.045, 0.036, 0.020, 0.011])], unit="%", legend=False, source="Norges Bank, SSB, Riksbank, SCB", date="Nov 2026")]),
    valuation_lead=(f"Peer value (30 %), reproducible from the peer table – Nordic peers, one lease basis: median EV/EBIT {_pm_evebit:.1f}x × 2026E EBIT (IFRS 16) "
                    f"NOK {_f(_b['ebit'][0])}m, less net debt incl. leases and minorities and plus the Q4 cash (bridge {_f(_bridge_peer)}), over {E.MARKET['shares']:.2f}m "
                    f"shares = NOK {_pv_evebit:.1f}; median forward P/E {_pm_pe:.1f}x × 2027E EPS NOK {_p['eps'][1]:.2f} = NOK {_pv_pe:.1f}; average NOK {_peer:.1f}. "
                    f"Memo, all eight peers incl. the international discounters: NOK {_peer_all:.1f}. The first build used trailing P/E on 2026E for all eight (106.5). "
                    "The valuation summary adds the stock's own 2019-2025 multiples and the DCF over the defensible WACC choices (deep dive 6)."),
    revision_notes=["The previous estimates are the first build of this edition (27 Nov 2026, before the committee review, not published).",
                    "Operating forecast: ÖoB's Q4 2026E opex +7 % in SEK (was 6 %, from ÖoB's own +5.6 % in 9M and +9.7 % in Q3); DPS held at 3.75 in 2026E-27E (payout 74 % / 65 %).",
                    "Valuation: WACC 8.35 % (7.81 %) on the Nordic peers' home-index betas; RONIC 10 % (12 %); peer value on EV/EBIT and forward P/E × 2027E, Nordic set; "
                    "scenario switch from 2027E; history EPS on weighted-average shares."],
    reverse_text=[f"Solved for the WACC, the price implies ~{_pc(E.IMPLIED_WACC, 1)} against our {_pc(E._wacc()[0], 1)}: that is the disagreement, and it is our thesis.",
                  "The implied final-year margin and growth are below ours by the amounts in the table: the price assumes some further erosion in Norway.",
                  f"On the segment build: Norway like-for-like ~{_pc(E.IMPLIED['lfl'])} a year with ÖoB at our base case (we have 2.5 %), or ÖoB at "
                  f"~{_pc(E.IMPLIED['oob_m2030'])} EBIT for ever with Norway at ours – the same build as the like-for-like what-if runs, so the two agree."],
    data_map=[("Consensus by line", "Partly", "Yahoo revenue and EPS (5 analysts); EBITDA, EBIT, DPS and segment consensus not available – Europris publishes none"),
              ("Category mix and private-label share after 2023", "Not available", "not published; private label ~44 % of chain sales in 2023 (read from an AR23 chart)"),
              ("Currency split of purchases", "Not available", "only balance-sheet sensitivities (AR25 note 2); 50 % assumed in the what-if runs (EST)"),
              ("ÖoB remodelled vs not remodelled stores", "Not available", "the company says remodelled stores 'outperform'; no figures by store group"),
              ("Lease interest by quarter, segment D&A, capex and leases", "Not available", "quarterly lease interest estimated as a quarter of the year; segment split by D&A share (EST)"),
              ("Competitors' Norwegian store counts", "Partly", "Rusta, Jula, Clas Ohlson from reports; Normal, Nille from job ads (weak); no market-share study"),
              ("Sales area per store", "Not available", "the location engine runs on stores, not square metres")],
    flips=[f"The rating is {_RATING} at a target of NOK {_TP or 0:.0f}: {'marginal – ' if (_TP or 0) < 100 else ''}the expected return is "
           f"{((_TP or 0) + _p['dps'][0]) / 84.60 - 1:.1%} against a hurdle of {E._wacc()[1] + 0.05:.1%} (Ke + 5pp).",
           f"A size premium of 0.75 % (the Elkem case's practice) gives a target of NOK {(_wiv('Size premium 0.75', 'tp') or 0):.0f} ({(_wiv('Size premium 0.75', 'rating') or '')}); 1.0 % (SATS) "
           f"{(_wiv('Size premium 1.0', 'tp') or 0):.0f} ({(_wiv('Size premium 1.0', 'rating') or '')}). ANALYSE.md says 0 % above NOK 5bn – the cases disagree, and that is Oscar's call.",
           f"The risk-free rate at its 3-month average (4.46 %): NOK {(_wiv('Risk-free rate', 'tp') or 0):.0f} ({(_wiv('Risk-free rate', 'rating') or '')}). WACC +1pp: DCF NOK "
           f"{(_wiv('WACC +1pp') or 0):.0f}, target {(_wiv('WACC +1pp', 'tp') or 0):.0f} ({(_wiv('WACC +1pp', 'rating') or '')}).",
           f"Norway like-for-like 1pp lower every year, on the segment build: DCF NOK {(_wiv('Norway like-for-like -1pp') or 0):.0f}, target {(_wiv('Norway like-for-like -1pp', 'tp') or 0):.0f} "
           f"({(_wiv('Norway like-for-like -1pp', 'rating') or '')}); gross margin 0.5pp lower: NOK {(_wiv('Gross margin -0.5pp') or 0):.0f}.",
           f"The bear story: DCF NOK {(_wiv('Bear story') or 0):.0f}, target {(_wiv('Bear story', 'tp') or 0):.0f} ({(_wiv('Bear story', 'rating') or '')}); the bull story "
           f"{(_wiv('Bull story') or 0):.0f} / {(_wiv('Bull story', 'tp') or 0):.0f}.",
           f"ÖoB alone: worth nothing {(_wiv('ÖoB worth nothing') or 0):.0f}, closed with exit costs {(_wiv('ÖoB fails') or 0):.0f}, at the target {(_wiv('ÖoB at the target') or 0):.0f}. "
           f"Without the Q4 cash in the bridge: {(_wiv('Without the Q4') or 0):.0f}."],
    unknowns=["What 'Provisions' of NOK 203.5m at 30 Sep 2026 (39.8 at YE2025, where AR25 labels the line 'Deferred tax liability') contain – the report does not say. The "
              "line was 207.7 at 30 Sep 2025 and the rise matches the nine-month tax expense (162.6) while tax payable fell to 25.3: our reading is the interim tax accrual "
              f"(a current liability in the Q4 bridge); read as deferred tax it adds ~NOK {E.PROV_ALT_PS:.0f} a share. Unconfirmed – a question for IR.",
              "The category mix, the private-label share and the currency split of purchases – the three drivers of the gross margin.",
              "How ÖoB's remodelled stores perform against the rest in numbers, and how many stores will not be remodelled.",
              "The pure plays' profitability (Lekekassen, Strikkemekka) – revenue only; valued at the 2023 transaction multiple.",
              "Whether Norway introduces a duty or fee on low-value parcels (the study has no deadline).",
              "The ramp-up of a new Europris store and the payback the company expects (not disclosed; the template's three-year ramp is used)."],
    sources=[("[Europris ASA Q3 2026 report](https://s21.q4cdn.com/815767348/files/content_files/Europris-ASA-Q3-2026-report.pdf) and "
              "[presentation](https://s21.q4cdn.com/815767348/files/content_files/Europris-ASA-Q3-2026-presentation-_1_.pdf); "
              "[quarterly spreadsheet](https://s21.q4cdn.com/815767348/files/content_files/Spreadsheet-quarterly-figures-Q3_2026-WEB.xlsx)",
              "Quarters, segments, balance sheet 30 Sep 2026, ÖoB status, targets, capex per store", "29 Oct 2026"),
             ("[Europris annual report 2025](https://s21.q4cdn.com/815767348/files/doc_financials/2025/ar/Europris-ASA-Annual-report-2025.pdf); annual reports 2019-2024 "
              "(investor.europris.no)", "Seven years of statements, notes (leases, tax, impairment, ÖoB transaction, shareholders, covenant)", "2020-2026"),
             ("Europris Q4 2025 report and presentation; Q3 2025, Q2 2026, Q1 2026 reports (investor.europris.no)", "ÖoB remodelling economics, 2026 guidance, SEK 300m capex need", "Oct 2025-Jul 2026"),
             ("NewsWeb: [Europris opens a new store in Rørvik](https://newsweb.oslobors.no/message/687263) (24 Nov 2026); "
              "[Financial calendar](https://newsweb.oslobors.no/message/676049) (12 Jun 2026); [Major shareholder disclosure – FMR](https://newsweb.oslobors.no/message/684099) "
              "(14 Oct 2026); [Share programme for primary insiders completed](https://newsweb.oslobors.no/message/681200) (28 Aug 2026); "
              "[Key information relating to the cash dividend](https://newsweb.oslobors.no/message/664391) (29 Jan 2026)", "Store count, calendar, flagging, share programme, dividend", "Jan-Nov 2026"),
             ("[Yahoo Finance EPR.OL](https://finance.yahoo.com/quote/EPR.OL) via yfinance; home-index betas: own OLS on Yahoo adjusted closes",
              "Closes, consensus (5 analysts), peer market data, betas, FX", "26-27 Nov 2026"),
             ("[Norges Bank 10-year government bond](https://data.norges-bank.no/api/data/GOVT_GENERIC_RATES/B.10Y.GBON) and exchange rates; SSB, Riksbank, SCB, "
              "Konjunkturinstitutet, Finans Norge", "Risk-free rate (spot and 3-month average), CPI, retail, confidence, FX", "Sep-Nov 2026"),
             ("Competitor reports (Rusta, Tokmanni, Clas Ohlson); company accounts via aggregators (21st.ai, Allabolag, Syna – weak, unverified)", "Competition tables", "2025-2026"),
             ("[Drewry World Container Index](https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry); "
              "[Tolletaten](https://www.toll.no/no/om-oss/aktuelt-fra-tolletaten/eu-innforer-kontrollgebyr-pa-fjernsalg) (3 Nov 2026); "
              "[Svensk Handel](https://via.tt.se/pressmeddelande/4609921/ny-tullavgift-dampar-lagprishandeln-fran-asien?publisherId=1718444) (22 Oct 2026); PostNord",
              "Freight, parcel duties, cross-border shopping", "2026"),
             ("Case model (Equity Research Toolkit workbook, model_builder/europris_data.py)", "Every estimate, scenario, sensitivity and valuation figure", D)],
    valuation_extra_rows=[("Own trading 2019-25 (P/E, EV/EBIT adj. medians) on 2027E", min(_HM["v_pe"], _HM["v_ev"]), (_HM["v_pe"] + _HM["v_ev"]) / 2, max(_HM["v_pe"], _HM["v_ev"])),
                          (f"DCF – WACC {_pc(_WC[0][1], 1)}-{_pc(_WC[3][1], 1)} (rf, size choices)", _wlo, _DCF, _DCF)],
)
