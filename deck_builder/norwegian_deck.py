"""Norwegian Air Shuttle ASA – case text for the research report (first edition, 29 November 2026).

Model-derived figures below are read from model_builder/norwegian_data.py (the unit build the workbook is driven by) and from the what-if file
(model_builder/whatif_runs_norwegian.json, written by whatif_norwegian.py in Excel), so the text, the model and the quarter preview show the same
numbers. Facts are from Norwegian's reports and NewsWeb messages, the NLTG acquisition presentation and EGM documents, and the open sources in
examples/NAS/data/KILDER.md and FORSTAAELSE.md. Only the `report` key is used by build_report.py; keys are read with deck_case.ct(key, default)."""
import json as _json
import os as _os
import statistics as _st

import norwegian_data as N

Q3 = "Norwegian Q3 2026 report, 28 Oct 2026"
Q3D = "28 Oct 2026"
Q3P = "Norwegian Q3 2026 presentation, 28 Oct 2026"
AR25 = "Norwegian annual report 2025 (10 Apr 2026)"
NLTGP = "NLTG acquisition investor presentation (NewsWeb 676265, 16 Jun 2026)"
D = "29 Nov 2026"

_b, _p, _q = N._B, N.PNL, N.Q4E
_sa = N._wb_forecast(N.STANDALONE, N._mk(False))
_V = N.VALUE
_W = N._W0[0]
_KE = N._W0[1]


def _f(x, n=0):
    if x is None:
        return "n.a."
    return f"{x:,.{n}f}".replace(",", " ")


def _pc(x, n=1):
    return "n.a." if x is None else f"{x * 100:.{n}f} %"


try:
    _WI = _json.load(open(_os.path.join(_os.path.dirname(N.__file__), "whatif_runs_norwegian.json"), encoding="utf8"))
except (OSError, ValueError):
    _WI = {}


def _wiv(tag, key="dcf"):
    v = next((x for t, x in _WI.items() if t.startswith(tag) and isinstance(x, dict) and key in x), None)
    return v[key] if v else None


def _wi(tag, key="dcf"):
    base = (_WI.get("Base case") or {}).get(key)
    v = _wiv(tag, key)
    if v is None or base is None:
        return "n.a."
    return f"{v - base:+.1f}"


def _wis(tag):
    v = _wiv(tag)
    return "n.a." if v is None else f"{v:.1f}"


_PRICE = N.MARKET["share_price"]
_SH_PF = N.SHARES + N.DEAL["shares"]
_MCAP = _PRICE * N.SHARES
_EVL = _MCAP + 6061.0                                     # EV incl. leases at 30 Sep 2026 (company NIBD incl. leases 6 061)
_LTM = dict(rev=8522 + 6904 + 10408 + 12739, ebit=21 - 220 - 603 + 2728, ebitdar=1230 + 904 + 553 + 4115, other=-92 + 284 - 817 + 336, gain=95.0)
_LTM["ebitda_ifrs"] = _LTM["ebitdar"]                     # the company's EBITDAR = EBITDA after IFRS 16 (lease costs are depreciation and interest)
_LTM["und"] = _LTM["ebit"] - _LTM["other"] - _LTM["gain"]
_EV_EBITDA = _EVL / _LTM["ebitda_ifrs"]
_PE27 = _PRICE / 1.425
_T = N.TERMINAL_EVIDENCE
_pm = N.PEER_MARGINS_IFRS16
_ev_ebit = [pz[6][0] for pz in N.PEERS if pz[6][0] is not None]
_pe0 = [pz[7][0] for pz in N.PEERS if pz[7][0] is not None]
_pe1 = [pz[7][1] for pz in N.PEERS if pz[7][1] is not None]
_m_ev_ebit, _m_pe0, _m_pe1 = _st.median(_ev_ebit), _st.median(_pe0), _st.median(_pe1)
_ebit26 = N.FY26["ebit"]
_pv_evebit = (_m_ev_ebit * _ebit26 - 6061.0 - N.MARKET["pension_q"] + N.MARKET["associates_q"]) / N.SHARES
_pv_pe = _m_pe0 * N.FY26["eps"]
_pv_pe1 = _m_pe1 * _sa["eps"][1]
_story = N.STORY_VALUE
_pw = sum(N.PROB[k] * _story[k] for k in ("bear", "base", "bull"))            # unfloored
_TL = N.TAXLOSS
_QB = N.Q4_BRIDGE
_fl = N.FLEET
_jet = N.JET_BASE
_one = {2024: dict(rep=1873.0, other=-291.0, gain=0.0, ets=0.0), 2025: dict(rep=3732.0, other=409.0, gain=858.0, ets=0.0),
        "LTM Q3 26": dict(rep=_LTM["ebit"], other=_LTM["other"] + 733.0, gain=95.0, ets=-733.0)}
_rev_ = {2024: 35317.0, 2025: 37646.0, "LTM Q3 26": float(_LTM["rev"])}
for _k, _v in _one.items():
    _v["und"] = _v["rep"] - _v["other"] - _v["gain"] - _v["ets"]
    _v["m"] = _v["und"] / _rev_[_k]
    _v["after_tax"] = (_v["other"] + _v["gain"] + _v["ets"]) * 0.78
_comp = N.COMP_UPPER
_nltg_ev_sek = N.DEAL["acq"] / N.SEKNOK
_nltg_val = _V["with_deal"] * _SH_PF - _V["standalone"] * N.SHARES + N.DEAL["nibd_add"]    # NOKm: value of NLTG in our base (EV, excl. leases)
_acc27 = _p["eps"][1] / _sa["eps"][1] - 1
_DT = N.DEAL_TABLE
_CAP = N.CAP
_LB = N.LEASE_BETA
_KE_ = N._W0[1]
_peer_ps = _m_pe1 * _p["eps"][1]                                 # the workbook's peer value (peer year 2027E: median forward P/E x 2027E EPS)
_dps1 = _p["dps"][0]
_tp_raw = (0.7 * _V["with_deal"] + 0.3 * _peer_ps) * (1 + _KE_) - _dps1      # the workbook's target before rounding
_sell_line = _PRICE * (1 + _KE_ - 0.05) - _dps1                  # TP at which the expected return is exactly Ke - 5pp
_hold_line = _PRICE * (1 + _KE_ + 0.05) - _dps1
_pw0 = sum(N.PROB[k] * max(0.0, N.STORY_VALUE[k]) for k in ("bear", "base", "bull"))   # bear floored at zero (limited liability)
_tp_pw = (0.7 * _pw0 + 0.3 * _peer_ps) * (1 + _KE_) - _dps1
_clean = N.TERMINAL_EVIDENCE["clean"]
_fuel_ask_25 = 8571.0 / 37640.0
_fa = _b["n"]["fuel_ask"]
_cask_ifrs = [(_b["n"]["na"][i] + 0.84 * _b["fleet_cost"][i]) / _b["n"]["ask"][i] for i in range(8)]

_H = N.HIST
_icv = {y: _H["inv"][i] + _H["rec"][i] + _H["oca"][i] - _H["pay"][i] - _H["ocl"][i] + _H["ppe"][i] + _H["intang"][i] + _H["rou"][i]
        for i, y in ((3, "2022"), (4, "2023"), (5, "2024"), (6, "2025"))}
_EBITR = {"2023": 2232.1, "2024": 1873.0, "2025": 3732.0}
_REVR = {"2023": 25539.3, "2024": 35317.0, "2025": 37646.0}
_prev = {"2023": "2022", "2024": "2023", "2025": "2024"}
_IC = {y: (_icv[y] + _icv[_prev[y]]) / 2 for y in _EBITR}
_NOP = {y: _EBITR[y] * 0.78 for y in _EBITR}
_NOPM = {y: _NOP[y] / _REVR[y] for y in _EBITR}
_TURN = {y: _REVR[y] / _IC[y] for y in _EBITR}
_ROIC = {y: _NOP[y] / _IC[y] for y in _EBITR}
_EP = {y: (_ROIC[y] - _W) * _IC[y] for y in _EBITR}
_ROIC_U = (3732.0 - 1267.0) * 0.78 / _IC["2025"]
_BMEAN = _st.mean([(0.67 * pz[10] + 0.33) / (1 + (1 - pz[12]) * pz[11]) for pz in N.PEERS])
_IDX = {"Ryanair": "ISEQ", "easyJet": "FTSE", "Wizz Air": "FTSE", "Jet2": "FTSE250", "IAG": "FTSE", "Lufthansa": "DAX", "Air France-KLM": "CAC",
        "Finnair": "OMXH25"}
_BSE = {"Ryanair": (0.068, 0.533), "easyJet": (0.179, 0.173), "Wizz Air": (0.268, 0.146), "Jet2": (0.121, 0.276), "IAG": (0.153, 0.265),
        "Lufthansa": (0.107, 0.348), "Air France-KLM": (0.162, 0.233), "Finnair": (0.174, 0.166)}   # standard error, R² of the regressions [YF]

CT = dict(
    cover_title="Norwegian – the price pays for a margin the airline has not earned",
    cover_dates="Share price of 27.11.26 (close); first edition after the Q3 2026 report (29.11.26)",
    mgmt=[("GK", "CEO – Geir Karlsen", "CEO since June 2021, CFO before; 651 478 shares"), ("GA", "Interim CFO – Gjermund Aasen", "From 1 Nov 2026 (Hans-Jørgen Wibstad resigned)"),
          ("TJ", "CEO Widerøe – Tore Jenssen", ""), ("DM", "Chair – Dag Mejdell", "Since the EGM of 20 Nov 2025")],
    risks=[("Fuel", "~21 % of 2027 hedged; +10 % jet = +NOK 677m of cost over 12 months (Q3-26 note 2).", 3, 3),
           ("Unit revenue", "RASK flat in Q3 2026, 'some fare pressure' in winter while capacity grows ~5 % in 2027.", 3, 3),
           ("NLTG", "EU clearance pending; 300m new shares; a tour operator is cyclical too.", 2, 3)],
    skip_guide=True,
)

CT["report"] = dict(
    kind="Initiation after the Q3 2026 report",
    title="The price needs a long-run airline margin of ~8 %; Norwegian earns ~5.5 % – and NLTG is worth about what is paid for it",
    memo=[
        ("What the group earns on a normal year", f"Strip the one-offs and the airline earned an underlying EBIT of NOK {_f(_one[2025]['und'])}m in 2025 "
         f"({_pc(_one[2025]['m'])}) and NOK {_f(_one['LTM Q3 26']['und'])}m in the twelve months to Q3 2026 ({_pc(_one['LTM Q3 26']['m'])}), not the 3.7bn "
         f"reported for 2025. Less our upper bound on the undisclosed Boeing/lessor compensation, 2024 and 2025 were {_pc(_clean[2024])} and {_pc(_clean[2025])}. "
         f"That is our long-run airline margin, 5.5 % – and the model has to earn it: fuel, unit costs and SAF after 2030 move it in every what-if."),
        ("The NLTG deal per share", f"Valued at its LTM margin (4.5 %, the company's +2pp is the bull case) NLTG is worth NOK {_f(_DT['ev_model'] / 1000, 1)}bn "
         f"({_DT['x_ltm_model']:.1f}x LTM EBITA) against NOK {_f(_DT['ev_paid'] / 1000, 1)}bn paid ({_DT['x_ltm_paid']:.1f}x); at the tour operators' forward "
         f"P/E ({_DT['pe_med']:.1f}x) it would be NOK {_f(_DT['peers_ev'] / 1000, 1)}bn. DCF with the deal NOK {_V['with_deal']:.1f}, stand-alone "
         f"{_V['standalone']:.1f}, deal-neutral {_DT['neutral_ps']:.1f}: the deal adds NOK {_V['deal_ps']:+.1f} a share, of which {_DT['transfer_ps']:+.1f} "
         f"because 300m shares are issued above our stand-alone value and {_DT['nltg_excess_ps']:+.1f} because our DCF puts NLTG above its price."),
        ("Fuel in 2027", f"~79 % of 2027 is unhedged. On the dated futures curve (27 Nov 2026) jet averages ~USD {_f(_jet[2027])}/t in 2027 against "
         f"USD 701/t in 2025: fuel per ASK +{_pc(_fa[1] / _fuel_ask_25 - 1, 0)} on 2025 and +{_pc(_fa[1] / _fa[0] - 1, 0)} on 2026. +10 % on jet: "
         f"{_wi('Jet +10 % in 2027E-2030E only')} NOK a share if fares follow as in our base (2027-30 only), {_wi('Jet +10 % in every year')} if it lasts, "
         f"{_wi('Jet fuel +10 % from 2027E')} if fares never respond. The bear story (jet held at today's USD 1 127/t, 80 % passed on in the end, fare "
         f"pressure) is NOK {_story['bear']:.1f} – below zero: the equity would need new capital."),
        ("What the price implies – and the rating", f"At NOK {_PRICE:.2f} the price implies a long-run airline EBIT margin of ~{_pc(N.IMPLIED['term_m'])} "
         f"(IFRS 16) – above Norwegian's clean record and the peers' IFRS 16 median ({_pc(_T['peer_median'])}). DCF NOK {_V['with_deal']:.1f} (WACC "
         f"{_pc(_W)}, with a beta for Norwegian's own lease load); target {_tp_raw:.1f} before rounding against a SELL line of {_sell_line:.1f}: SELL by the house "
         f"rule on the base case, and on the probability-weighted value ({_pw0:.1f}) too. Consensus: 2026E EPS {N.FY26['eps']:.2f} vs 0.73, 2027E "
         f"{_p['eps'][1]:.2f} vs 1.42 (whether Yahoo includes NLTG is not known). We differ on earnings (the margin), not on the discount rate."),
    ],
    case_lead=(f"The case in one sentence: at NOK {_PRICE:.2f} the market pays for an airline margin of ~{_pc(N.IMPLIED['term_m'], 0)} for ever; Norwegian's clean record "
               f"is ~5.5 %, its 2027 fuel bill is mostly open, and the NLTG deal – worth about what is paid for it – does not close the gap: DCF NOK "
               f"{_V['with_deal']:.1f} with the deal, {_V['standalone']:.1f} without."),
    thesis=[f"**Normal earnings are ~5.5 % EBIT, not 10 %:** underlying EBIT (IFRS 16) {_pc(_one[2024]['m'])} in 2024, {_pc(_one[2025]['m'])} in 2025 and "
            f"{_pc(_one['LTM Q3 26']['m'])} LTM; {_pc(_clean[2024])} / {_pc(_clean[2025])} without the compensation's upper bound. Peers on IFRS 16 years only: "
            f"median {_pc(_T['peer_median'])}. The model earns 5.5 % in 2033E – it is not forced there.",
            f"**NLTG at its own margin is worth about the price:** NOK {_f(_DT['ev_model'] / 1000, 1)}bn in our DCF vs {_f(_DT['ev_paid'] / 1000, 1)}bn paid and "
            f"{_f(_DT['peers_ev'] / 1000, 1)}bn at tour-operator multiples. Most of the deal's +{_V['deal_ps']:.1f} a share is a transfer: shares issued at ~13 when "
            f"we value the airline alone at {_V['standalone']:.1f}.",
            f"**Rent is debt-like:** Norwegian's lease liabilities are ~{_LB['le']:.2f}x its (pro forma) equity against ~0.3x for the peers; with a beta for that "
            f"lease load the WACC is {_pc(_W)} (8.65 % without). Capitalising the leases gives NOK {_CAP['base']['ps']:.1f} – the cross-check.",
            f"**The order book takes the cash flow to 2031:** NOK 43bn of commitments (8.3bn in 2027), 50 % owned / 50 % sale-and-leaseback assumed; on the "
            f"capitalised basis owning or leasing them is worth about the same ({_CAP['owned']['ps']:.1f} / {_CAP['slb']['ps']:.1f})."],
    risks_down=["Jet fuel stays near USD 1 100/t through 2027 with 79 % of the year unhedged; the company's own sensitivity is +NOK 677m per +10 % over 12 months.",
                "Unit revenue falls as capacity grows ~5 % in 2027: RASK flat in Q3 2026, 'some fare pressure' in winter, Ryanair's average fare -4 % in H1 FY27.",
                "SAS under Air France-KLM majority (targeted Q1 2027) competes for corporate contracts (DFØ rank 1 on big routes, Equinor from 1 Feb 2027).",
                "NLTG: EU remedies or a failed closing; 300m shares to sellers with a 180-day lock-up; a tour operator's earnings are cyclical and its customer prepayments are a liability."],
    risks_up=["The futures curve is in steep backwardation (Brent Dec-27 USD 77 vs Jan-27 95): a faster normalisation of the jet crack falls straight through an unhedged book.",
              "Winter bookings: ~290 000 more tickets sold for Nov 2026-Mar 2027 than a year earlier and booked load factor above last year (Q3-26P p8).",
              "NLTG delivers the company's +2pp margin (+1pp is worth NOK " + _wi("NLTG EBITA margin +1pp") + " a share).",
              "The tax losses (Norwegian tax value ~NOK 1.15bn after 2026) keep cash tax near zero into 2029E – in the bridge at NOK " + _f(_TL['pv']) + "m."],
    description=["Norwegian Air Shuttle ASA is the largest airline group in Norway by capacity: 98 Boeing 737s at Norwegian (39 MAX 8, 59 737-800) and 50 Dash 8 / "
                 "E190-E2 at Widerøe (owned since 12 Jan 2024) on 30 Sep 2026; 27.3m passengers in 2025 [Q3-26 p7-8; AR25 note 4].",
                 f"Revenue NOK {_f(_LTM['rev'] / 1000, 1)}bn and EBIT NOK {_f(_LTM['ebit'] / 1000, 1)}bn in the twelve months to Q3 2026; half of revenue "
                 "originates outside Norway (by departure country), a natural hedge against USD costs [AR25 note 6].",
                 "Since 2021 a short-haul airline after a reconstruction (debt cut by NOK ~63-65bn, fleet 156 -> 51, a 1:100 reverse split in Dec 2020); history in this "
                 "report starts in 2022. The Nordic Leisure Travel Group (Ving, Spies, Tjäreborg, Sunclass Airlines) is to be acquired by year-end 2026."],
    revenue_by_category=dict(year="2025A", rows=[("Passenger revenue (incl. Widerøe PSO NOK 2 250m)", 31742.0), ("Ancillary revenue", 4794.0),
                                                 ("Other revenue (freight, handling, loyalty, commissions)", 1110.0)],
                             source=AR25 + " p121, note 6", date="10 Apr 2026"),
    targets=[("Capacity 2027", "Norwegian ~+5 %, Widerøe ~-3 %; Q1 2027 cut by >5 % vs the original plan", Q3 + ", p11"),
             ("Unit cost 2026", "Underlying CASK ex fuel unchanged vs 2025 (NOK 0.52) at current FX", Q3 + ", p11"),
             ("Program X", ">NOK 1.25bn recurring improvement by YE2026 vs 2024 (c. 900 realised in 2026)", Q3P + ", p20"),
             ("NLTG", "Earnings accretive in 2027, NLTG margin +~2pp vs LTM Mar 2026; closing by end-2026", NLTGP + ", p17; " + Q3 + ", p2"),
             ("Dividend", "No formal policy; NOK 0.80 for 2025 (31 % payout)", "Q4 2025 report p11"),
             ("Margin / leverage", "No numeric EBIT, margin or leverage target published", AR25)],
    management=[("GK", "CEO – Geir Karlsen", "CEO since 21 Jun 2021 (CFO before); 651 478 shares, 4.9m options"),
                ("GA", "Interim CFO – Gjermund Aasen", "From 1 Nov 2026; SVP Corporate Finance & Fleet (CFO Hans-Jørgen Wibstad resigned)"),
                ("TJ", "CEO Widerøe – Tore Jenssen", "758 405 options"),
                ("DM", "Chair – Dag Mejdell", "Elected at the EGM of 20 Nov 2025")],
    owners=dict(rows=[("Geveran Trading", 0.133), ("Folketrygdfondet", 0.094), ("DNB Asset Management", 0.047), ("Goldman Sachs AM", 0.032),
                      ("Salt Capital", 0.022), ("Nordnet Bank", 0.021), ("KLP Kapitalforvaltning", 0.021), ("American Century", 0.019), ("Vanguard", 0.016),
                      ("BlackRock", 0.014)],
                source=Q3 + ", note 11 p27 (top 20 at 30 Sep 2026 = 51.4 %). After NLTG: Altor and Strawberry ~8.9 % each, TDR ~4.4 % (NLTG-P p8). "
                       "The state sold its 65.6m conversion shares on 4 Jun 2025 (NewsWeb 648311)", date="30 Sep 2026"),
    swot=dict(strengths=["Largest capacity in Norway; slot-constrained Oslo hub; duopoly plus Widerøe domestically",
                         "Net cash excl. leases NOK 6.6bn at 30 Sep 2026; all reconstruction bonds repaid",
                         "Younger, fuel-efficient fleet coming (MAX share ~40 % -> ~100 % by 2032)"],
              weaknesses=["The least fuel-hedged large European carrier into 2027 (~21 %)", "Seasonality: Q3 carries the year; Q1 and Q4 lose money",
                          "2025 margin flattered by aircraft-purchase gains and FX"],
              opportunities=["NLTG: packages, charter, an own airline for leisure, Spenn/Reward", "A fuel normalisation along the backwardated curve",
                             "Corporate travel (DFØ and Swedish state frame agreements)"],
              threats=["SAS backed by Air France-KLM", "EU ETS full auctioning, ReFuelEU from 2030, Avinor charges (2027 not yet published)",
                       "A fuel price that stays high and fares that do not follow"]),
    quarter_lead=(f"The Q4 2026 report is due on 11 February 2027. Q4 is close to break-even in a normal year (2025: EBIT NOK 21m). Our Q4 is built from the "
                  f"drivers: Norwegian ASK +2 % (guided), revenue per ASK +1 % (October RASK +2.7 %, 'some fare pressure'), fuel 55 % hedged at USD 759/t and the rest at "
                  f"~USD 1 300/t (October-December, EST), underlying CASK ex fuel +0.5 %; Widerøe ASK +3 %, unit revenue and cost +2 %. That is Norwegian EBIT NOK "
                  f"{_f(_q['n_ebit'])}m, Widerøe NOK {_f(_q['w_ebit'])}m and group EBIT NOK {_f(_q['ebit'])}m, no special items. The model's 2026E is these nine months plus "
                  "this quarter, in every scenario."),
    deep_lead="Five themes decide the case: how much of the 2025 margin repeats, fuel and what fares do with it, the NLTG deal per share, unit revenue against "
              "capacity, and returns and cash with a NOK 43bn order book. Each ends in the numbers that enter the model.",
    deep_dives=[
        dict(title="How much of the 2025 margin repeats? Reported → underlying",
             question="2025 EBIT was NOK 3.7bn (9.9 %). What is left once the gains, the FX and the ETS case are taken out – and what is a normal year?",
             text=[f"Four items move the reported numbers. (1) Gains on buying leased aircraft: NOK 858m in 2025 (13 737-800s at prices below their market value – "
                   f"the 2021 leases were cheap) and NOK 95m in 2026, booked as a reduction of the lease/depreciation line [AR25 note 15 p143; Q3-26 note 8]. "
                   f"(2) 'Other losses/(gains)', mainly FX on USD operating items: -291 (2024), +409 (2025), +490 in 9M 2026 [AR25 note 10; Q3-26 note 4]. (3) The EU "
                   f"ETS case for 2020: -NOK 733m in Q2 2026 after the Supreme Court ruling. (4) Compensation from Boeing and lessors for delayed deliveries, "
                   f"netted in the lease line and NOT disclosed; the residual of that line after its disclosed parts suggests up to ~NOK {_f(_comp[2024])}m (2024) and "
                   f"~NOK {_f(_comp[2025])}m (2025) – our DERIVED upper bound, not a company figure.",
                   f"Underlying EBIT (IFRS 16) is {_pc(_one[2024]['m'])} for 2024, {_pc(_one[2025]['m'])} for 2025 and {_pc(_one['LTM Q3 26']['m'])} for the twelve "
                   f"months to Q3 2026 – before any adjustment for the compensation, which would lower 2025 by up to ~1.3pp. After tax the one-offs were worth NOK "
                   f"{_f(_one[2025]['after_tax'])}m in 2025 (NOK {_one[2025]['after_tax'] / 1052.2:.2f} a share) and NOK {_f(_one['LTM Q3 26']['after_tax'])}m LTM.",
                   f"A normal year therefore earns ~5.5 % EBIT on IFRS 16 (2024 {_pc(_clean[2024])}, 2025 {_pc(_clean[2025])} without the compensation's upper bound, "
                   f"LTM {_pc(_one['LTM Q3 26']['m'])}): 2022 (Omicron, -3.2 %) is not normal, 2023 (8.9 %) held compensation and a trademark settlement of "
                   "undisclosed size. 5.5 % is the central long-run airline margin; 5.0-6.5 % are what-ifs (deep dive 6)."],
             exhibits=[dict(kind="table", title="Reported → underlying EBIT (IFRS 16), NOKm",
                            headers=["", "2024", "2025", "LTM Q3 26"],
                            rows=[["EBIT reported"] + [_f(_one[k]["rep"]) for k in _one],
                                  ["– other gains/(losses) excl. ETS (FX, asset sales)"] + [_f(-_one[k]["other"]) for k in _one],
                                  ["– gains on buying leased aircraft"] + [_f(-_one[k]["gain"] + 0.0) for k in _one],
                                  ["+ EU ETS 2020 case"] + [_f(-_one[k]["ets"] + 0.0) for k in _one],
                                  ["Underlying EBIT"] + [_f(_one[k]["und"]) for k in _one],
                                  ["Underlying EBIT margin"] + [_pc(_one[k]["m"]) for k in _one],
                                  ["Memo: delay compensation, upper bound (DERIVED)", _f(_comp[2024]), _f(_comp[2025]), "n.a."],
                                  ["One-offs after tax (22 %)"] + [_f(_one[k]["after_tax"]) for k in _one]],
                            source=AR25 + " notes 10, 15, 16; Q4-25 and Q3-26 reports (note 4, note 7); case calculation", date=D, left=(0,)),
                       dict(kind="hbar", title="Underlying EBIT margin (IFRS 16): Norwegian vs the peers' ten-year medians",
                            labels=["Norwegian 2022", "Norwegian 2023", "Norwegian 2024", "Norwegian 2025", "Norwegian LTM Q3 26", "Ryanair", "Wizz Air", "IAG",
                                    "easyJet", "Jet2", "Lufthansa", "Finnair", "Air France-KLM", "Our terminal margin"],
                            values=[_T["own"][2022], _T["own"][2023], _T["own"][2024], _T["own"][2025], _T["ltm"], _pm["Ryanair"][0], _pm["Wizz Air"][0], _pm["IAG"][0],
                                    _pm["easyJet"][0], _pm["Jet2"][0], _pm["Lufthansa"][0], _pm["Finnair"][0], _pm["Air France-KLM"][0], N.TERM_CENTRAL],
                            unit="%", highlight="Our terminal margin", size=(5.2, 3.2),
                            source="Norwegian reports (case calculation); peers' annual reports FY2015-FY2026, statutory EBIT / revenue, median of non-Covid years (KILDER.md)",
                            date=D, note="Peers on IFRS 16 years only (Dec year-ends FY2019, FY2022-25; March/Sept year-ends FY2023+); the 2015-18 years (rent in opex) are left out. Norwegian: underlying, IFRS 16.")],
             into_model=[("2026E special items", f"NOK {_f(N.SPECIAL_9M26)}m (9M other losses incl. ETS -733, + the 95 gain); none after", "Model | special (BASE['special'])"),
                         ("Long-run airline EBIT margin", f"5.5 % (IFRS 16) in 2033E – earned: one real unit-revenue drift ({N.DRIFT * 100:+.2f}% a year) set on the base and held fixed", "unit build → Drivers | px_a")]),
        dict(title="Fuel, hedging and pass-through: what fuel does to 2027",
             question="79 % of 2027 is unhedged. What does the dated futures curve say, what has unit revenue done when fuel moved, and what is it worth?",
             text=[f"The model's jet price is the Brent futures strip of 27 November 2026 (NYMEX, 2027 average USD {N.BRENT_Y[2027]:.1f}/bbl, 2028 {N.BRENT_Y[2028]:.1f}, "
                   f"2029 {N.BRENT_Y[2029]:.1f}; Dec-2029 held flat after) plus a jet crack that starts at today's USD {N.CRACK_SPOT:.1f}/bbl (EIA Gulf Coast, 24 Nov) and "
                   f"moves with the NY Harbor ULSD futures crack (USD {N._HO_FRONT:.1f}/bbl in Jan-27 falling to ~{N._HO_CRACK[2029]:.0f} in 2029), reaching the 2025 "
                   f"level of ~USD 20/bbl in 2031. That is USD {_f(_jet[2027])}/t in 2027, {_f(_jet[2028])} in 2028 and {_f(_jet[2030])} in 2030 – against spot USD "
                   f"{_f(N.JET_SPOT)}/t, EIA's STEO USD 1 145/t for 2027 and USD 701/t in 2025.",
                   f"Norwegian's cost per tonne is higher than the jet index: NOK ~4 100/t on top of the USD price (into-plane, the European premium over the US Gulf, "
                   f"EU ETS, SAF and fuel taxes) – a DERIVED residual that was 4 224 in 2025 and 3 982 in 9M 2026. With ~21 % of 2027 hedged at USD 660/t (TR Oct 2026), "
                   f"MAX burning ~0.25 % less per ASK per point of fleet share (EST from 2023-26) and USD/NOK at today's 9.75, fuel per ASK is "
                   f"+{_pc(_fa[1] / _fa[0] - 1)} in 2027E on 2026E and +{_pc(_fa[1] / _fuel_ask_25 - 1)} on 2025, then falls as the curve and the fleet do.",
                   f"Pass-through is the judgement. In 9M 2026 fuel per ASK rose NOK {N.PASS_EVIDENCE['d9m26']['fuel_ask']:.3f} and revenue per ASK NOK "
                   f"{N.PASS_EVIDENCE['d9m26']['rev_ask']:.3f}: about {_pc(N.PASS_EVIDENCE['share_9m26'], 0)} passed on (DERIVED). 2022 cannot be used (the Covid "
                   "recovery dominates). Our base passes half of the change in fuel per ASK on in the year and the other half the year after – in full, with a lag. "
                   f"In the same year: {_wis('Fuel pass-through 100 %')}; half never passed on: {_wis('Fuel pass-through 50 %')} (base {_V['with_deal']:.1f}). "
                   f"Two fuel sensitivities, and they are not the same thing: +10 % jet in 2027-30 only {_wi('Jet +10 % in 2027E-2030E only')}, +10 % for good "
                   f"{_wi('Jet +10 % in every year')} (fares follow as in the base); +10 % with fares that never respond {_wi('Jet fuel +10 % from 2027E')}. A European "
                   f"premium of USD 90/t on the Gulf Coast index in 2027: {_wi('Jet 2027E +USD 90/t')}."],
             exhibits=[dict(kind="line", title="Jet fuel, USD per tonne: spot, the futures curve, EIA and our paths",
                            x=["2025", "2026E", "2027E", "2028E", "2029E", "2030E", "2031E"],
                            series=[("Base (curve + crack normalising)", [701, 1175] + [_jet[y] for y in range(2027, 2032)]),
                                    ("Bear (spot held)", [701, 1175] + [N.JET_BEAR[y] for y in range(2027, 2032)]),
                                    ("Bull (crack normal by 2028)", [701, 1175] + [N.JET_BULL[y] for y in range(2027, 2032)]),
                                    ("Brent futures + today's crack", [701, 1175] + [(N.BRENT_Y[y] + N.CRACK_SPOT) * N.BBL_T for y in range(2027, 2032)]),
                                    ("EIA STEO (10 Nov 2026)", [701, 1194, 1145, None, None, None, None])],
                            unit="n", source="NYMEX BZ / HO settlements 27 Nov 2026 (Yahoo Finance); EIA spot (24 Nov 2026) and STEO (10 Nov 2026); case model", date=D,
                            note="2026E = EIA Gulf Coast average to 24 Nov (USD 1 175/t); EIA 2026 STEO 3.60 USD/gal = 1 194/t. 1 t = 7.88 bbl."),
                       dict(kind="table", title="Hedges and sensitivities", headers=["", "Value", "Source"],
                            rows=[["Norwegian Q4 2026 hedged", "55 % at USD 759/t", "TR Oct 2026 (NewsWeb 685697)"],
                                  ["Norwegian H1 / H2 2027 hedged", "25 % at 661 / 18 % at 660", "same"],
                                  ["Widerøe H1 / H2 2027 hedged (NOK)", "63 % at 7 991 / 38 % at 7 659", "same"],
                                  ["Policy", "up to ~80 % next 12 months, ~60 % months 13-24", "AR25 p19"],
                                  ["Company: +10 % jet, next 12 months", "+NOK 677m cost", "Q3-26 note 2 p18"],
                                  ["Company: +5 % USD/NOK, next 12 months", "+NOK 647m cost", "Q3-26 note 2 p18"],
                                  ["Model: jet +10 % 2027-30, fares follow", _wi("Jet +10 % in 2027E-2030E only") + " NOK/share", "whatif_norwegian.py"],
                                  ["Model: jet +10 % for good, fares follow", _wi("Jet +10 % in every year") + " NOK/share", "whatif_norwegian.py"],
                                  ["Model: jet +10 %, fares never respond", _wi("Jet fuel +10 % from 2027E") + " NOK/share", "whatif_norwegian.py"],
                                  ["Model: USD/NOK +5 % from 2027E", _wi("USD/NOK +5 %") + " NOK/share", "whatif_norwegian.py"]],
                            source=Q3 + "; traffic reports; case model", date=D, left=(0, 1, 2)),
                       dict(kind="table", title="Fuel in the base case (Norwegian segment)", headers=["", "2025A", "2026E", "2027E", "2028E", "2030E", "2033E"],
                            rows=[["Jet, USD/t (unhedged part)", "701", "~1 175", _f(_jet[2027]), _f(_jet[2028]), _f(_jet[2030]), _f(_jet[2033])],
                                  ["Fuel cost per tonne, NOK", "11 871"] + [_f(_b["n"]["fuel_t"][i]) for i in (0, 1, 2, 4, 7)],
                                  ["Burn, tonnes per m ASK", "19.2"] + [f"{_b['n']['burn'][i]:.1f}" for i in (0, 1, 2, 4, 7)],
                                  ["Fuel per ASK, NOK", f"{_fuel_ask_25:.3f}"] + [f"{_fa[i]:.3f}" for i in (0, 1, 2, 4, 7)],
                                  ["Revenue per ASK, NOK", "0.800"] + [f"{_b['n']['rask'][i]:.3f}" for i in (0, 1, 2, 4, 7)]],
                            source="Case model (norwegian_data._build); 2025A from AR25", date=D, left=(0,))],
             into_model=[("Jet price path", f"USD {_f(_jet[2027])} / {_f(_jet[2028])} / {_f(_jet[2030])}/t (2027/28/30E)", "unit build → Drivers | cogs"),
                         ("Non-price add-on", "NOK 4 100/t (2026), +2 % a year, + NOK 560/t SAF from 2030", "unit build"),
                         ("Pass-through", "base 50 % in the year + 50 % the year after; bear 30 % + 50 %; bull 25 % + 50 % of falls", "unit build → Drivers | px_a")]),
        dict(title="The NLTG deal: price paid, what it adds and what it does per share",
             question="Signed 16 Jun 2026, approved by the EGM on 8 Jul 2026, EU clearance pending. What does the deal add or take per share?",
             text=[f"Norwegian pays SEK 3.5bn in cash (plus 3.5 % a year from 1 Nov 2026 to closing) and 300m new shares (+28.4 %), plus up to 30m more if the 20-day "
                   f"VWAP from 16 Nov to 11 Dec 2026 exceeds NOK 17 (1m per NOK 0.10, capped at NOK 20) – out of the money at NOK {_PRICE:.2f}. At today's price the "
                   f"shares are worth NOK {_f(N.DEAL['share_value'])}m; less NLTG's net cash (SEK 1.2bn under Swedish GAAP at YE2025) the enterprise value paid excl. "
                   f"leases is NOK {_f(N.DEAL['acq'])}m ≈ {_nltg_ev_sek / 768:.1f}x adjusted EBITA and {_nltg_ev_sek / 1024:.1f}x adjusted EBITDA (LTM Mar 2026, SGAAP). "
                   "The cash leg is to be funded from cash and a planned ~SEK 2.5bn bond [NLTG-P p8; EGM notice p4; Q3-26P p11].",
                   "The company says NLTG lifts group revenue by close to 50 %, NLTG's margin by ~2pp in 2027 (network, fleet, packaging, Spenn) and EPS from 2027 "
                   "(excl. non-cash amortisation); no synergy amount is published. Under IFRS 16 NLTG brings ~SEK 5.3bn of lease liabilities (the company's estimate). "
                   "The listing prospectus (16 Oct 2026, supplement 26 Nov 2026) could not be read (norwegian.com refuses automated requests): no pro forma figures are used "
                   "and its contents are listed under 'What we do not know'.",
                   f"Our base consolidates NLTG from 2027E at its LTM margin held flat (4.5 % EBITA, Swedish GAAP ≈ pre-IFRS 16), revenue +2.5 % a year, capex = "
                   f"D&A, prepayments growing with revenue, tax 20.6 %; the company's +2pp is the bull case. Two things the LTM does not hold: the Middle East hit "
                   f"to summer 2026 and integration costs – the company gives neither number, so both are what-ifs (2027E margin 3.5 %: "
                   f"{_wi('NLTG 2027E margin 3.5 %')}; SEK 170m integration cost EST: {_wi('NLTG integration cost')}). In EPS the planned bond's carry (SEK 2.5bn at an EST "
                   f"6.5 % coupon) and NLTG's IFRS 16 front-loading (~SEK 200m a year, NLTG-P p29) are deducted: 2027E EPS NOK {_p['eps'][1]:.2f} with vs "
                   f"{_sa['eps'][1]:.2f} without ({_pc(_acc27, 0)}). The table on the right is the valuation: the deal adds NOK {_V['deal_ps']:+.1f} a share, of "
                   f"which {_DT['transfer_ps']:+.1f} is the transfer from paying in shares priced above our stand-alone value and {_DT['nltg_excess_ps']:+.1f} is NLTG "
                   f"valued above its price. At tour-operator multiples the deal would leave the value per share at {_DT['peers_ps']:.1f} – the transfer and a "
                   f"cheaper NLTG cancel. The prospectus (16 Oct, supplement 26 Nov 2026) is the one document that could settle NLTG's IFRS figures and the bond "
                   "terms; it is not read (the IR site refuses automated requests) and is on Oscar's list."],
             exhibits=[dict(kind="table", title="The deal in numbers", headers=["Item", "Value", "Source / calculation"],
                            rows=[["Cash leg", "SEK 3 500m + 3.5 % p.a. from 1 Nov 2026", "EGM notice (NewsWeb 676411) p4"],
                                  ["Consideration shares", "300m (+28.4 % on 1 055m issued)", "NewsWeb 676265; EGM 8 Jul 2026 authorised 330m"],
                                  ["Additional shares", "0-30m: 1m per NOK 0.10 VWAP above 17 (16 Nov-11 Dec)", "NLTG-P p8"],
                                  ["Announced value", "SEK 7.94bn (shares at the 5-day VWAP NOK 14.95)", "NewsWeb 676265"],
                                  ["Value at 27 Nov 2026 (EST)", f"NOK {_f(N.DEAL['cash_nok'] + N.DEAL['share_value'])}m", "cash at SEK/NOK 0.9533 + 300m x 13.235"],
                                  ["NLTG net cash (SGAAP, YE2025)", "SEK 1 225m", "NLTG-P p30"],
                                  ["EV paid excl. leases (EST)", f"NOK {_f(N.DEAL['acq'])}m", "= cash + shares - net cash"],
                                  ["EV / adj. EBITA, EBITDA (LTM Mar-26)", f"{_nltg_ev_sek / 768:.1f}x / {_nltg_ev_sek / 1024:.1f}x", "SEK 768m / 1 024m, SGAAP"],
                                  ["IFRS 16 lease liabilities (company est.)", "SEK 5 344m", "NLTG-P p30"],
                                  ["Sellers after closing", "Altor 8.9 %, Strawberry 8.9 %, TDR 4.4 %; 180-day lock-up", "NLTG-P p8"]],
                            source=NLTGP + "; EGM documents; case calculation", date=D, left=(0, 1, 2), wrap=True),
                       dict(kind="table", title="NLTG: what the model puts on it, what was paid, what tour operators trade at (EV excl. leases, NOKm)",
                            headers=["", "EV", "x LTM EBITA", "Per NAS share (with the deal)"],
                            rows=[["Our DCF (LTM margin 4.5 % held)", _f(_DT["ev_model"]), f"{_DT['x_ltm_model']:.1f}x", f"{_DT['with_ps']:.2f}"],
                                  ["Price paid (cash + 300m shares at 13.235 - net cash)", _f(_DT["ev_paid"]), f"{_DT['x_ltm_paid']:.1f}x", f"{_DT['neutral_ps']:.2f} (deal-neutral)"],
                                  [f"Tour operators' forward P/E {_DT['pe_med']:.1f}x (TUI 5.1x, Jet2 7.8x, On the Beach 9.0x)", _f(_DT["peers_ev"]), f"{_DT['x_ltm_peers']:.1f}x", f"{_DT['peers_ps']:.2f}"],
                                  ["Stand-alone (no deal), 1 053.7m shares", "–", "–", f"{_DT['sa_ps']:.2f}"],
                                  ["The deal adds (our DCF – stand-alone)", "", "", f"{_V['deal_ps']:+.2f}"],
                                  ["– of which shares issued above our stand-alone value", "", "", f"{_DT['transfer_ps']:+.2f}"],
                                  ["– of which NLTG valued above its price", "", "", f"{_DT['nltg_excess_ps']:+.2f}"]],
                            source=NLTGP + " p19, p29; Yahoo Finance 27 Nov 2026 (tour-operator P/E); case model (norwegian_data.DEAL_TABLE)", date=D, left=(0,), wrap=True,
                            note="Tour-operator route: P/E x NLTG's 2027E net profit at 4.5 % (NOK " + _f(_DT["np27"]) + "m) = equity, less NLTG's net cash = EV. TUI's EV/EBITDA (Yahoo, IFRS 16) 6.1x."),
                       dict(kind="table", title="With and without the deal (base case)", headers=["", "Stand-alone", "With NLTG", "Difference"],
                            rows=[["Shares (m)", _f(N.SHARES), _f(_SH_PF), "+300"],
                                  ["DCF value per share (NOK)", f"{_V['standalone']:.2f}", f"{_V['with_deal']:.2f}", f"{_V['deal_ps']:+.2f}"],
                                  ["Capitalised cross-check (NOK)", f"{_CAP['standalone']['ps']:.2f}", f"{_CAP['base']['ps']:.2f}", f"{_CAP['base']['ps'] - _CAP['standalone']['ps']:+.2f}"],
                                  ["2027E revenue (NOKm)", _f(_sa["rev"][1]), _f(_p["rev"][1]), _f(_p["rev"][1] - _sa["rev"][1])],
                                  ["2027E EPS (NOK, after bond carry and IFRS 16)", f"{_sa['eps'][1]:.2f}", f"{_p['eps'][1]:.2f}", _pc(_acc27, 0)],
                                  ["Net debt excl. leases YE2026E (NOKm)", _f(_sa["nibd"][0]), _f(_p["nibd"][0]), _f(_p["nibd"][0] - _sa["nibd"][0])]],
                            source="Case model (norwegian_data.VALUE, CAP; what-if 'No deal')", date=D, left=(0,))],
             into_model=[("NLTG revenue 2027E", f"NOK {_f(_b['c']['rev'][1])}m (SEK {_f(_b['c']['rev'][1] / N.SEKNOK)}m)", "Inputs | seg_entry_c"),
                         ("NLTG EBITA margin", "4.5 % flat = LTM (bear 3.5 %, bull 6.5 %)", "unit build → Drivers | oth_var"),
                         ("Bond carry and NLTG IFRS 16 charge (EPS only)", f"NOK {-N.SPECIAL_FC[1]:.0f}m a year (EST)", "Model | special (2027E+)"),
                         ("Deal accounting at 31 Dec 2026E", f"goodwill +{_f(N.DEAL['acq'])}, equity +{_f(N.DEAL['share_value'])}, NIBD +{_f(N.DEAL['nibd_add'])}",
                          "Inputs | acq_fc1, eq_issue; other_adj"),
                         ("Shares", "1 053.7m in 2026E EPS; 1 353.7m from 2027E and in the valuation", "Inputs | dilutive, shares_issue_ye1")]),
        dict(title="Unit revenue against capacity, and the competitive response",
             question="Capacity grows ~5 % in 2027 while RASK was flat in Q3. Who adds seats, and can unit revenue hold?",
             text=["The winter of 2025/26 was price over volume (ASK -5 to -7 %, load factor +3-7pp, unit revenue up); the summer of 2026 volume over price (ASK +5-8 %, "
                   "load factor -2 to -5pp in May-June), and Q3 RASK flat with yield -1 % [TR; Q3-26 p5]. October: ASK +5 %, load factor 89.2 % (+2.0pp), RASK 0.87 (+2.7 %, TR Oct 2026 p1). "
                   "The company stopped commenting on unit revenue in the monthly reports after March 2026.",
                   "Domestically the market is a duopoly plus Widerøe (Norwegian 37 %, SAS 42 %, Widerøe 21 % of domestic passengers in TØI's 2023 survey – newer shares are "
                   "not public; route-level shares need OAG/Cirium, not available). Low-cost entrants have left (Wizz domestic 2021, Flyr bankrupt 2023, Ryanair only at "
                   "Torp). The threat is SAS with Air France-KLM moving to 60.5 % (targeted Q1 2027): rank 1 in the DFØ state agreement on big routes, Equinor from 1 Feb "
                   "2027, more capacity on Stavanger-Trondheim and Oslo-Europe in summer 2027.",
                   f"Our base: Norwegian ASK +5 % (2027E), +4 %, +3.5 %, then ~3 % with the fleet; unit revenue flat in real terms plus half of the fuel change. The bear "
                   f"story adds 5 % capacity for three years and real fares -1 % in 2027-28 with fuel held at today's price: NOK {_story['bear']:.1f} a share. Unit revenue ±2 % is "
                   f"{_wi('Unit revenue +2 %')} / {_wi('Unit revenue -2 %')} NOK a share; capacity ±2pp a year 2027-29 is {_wi('Capacity growth +2pp')} / "
                   f"{_wi('Capacity growth -2pp')}."],
             exhibits=[dict(kind="bar", title="Norwegian: ASK growth and load-factor change by month (y/y)",
                            x=["Nov 25", "Dec 25", "Jan 26", "Feb 26", "Mar 26", "Apr 26", "May 26", "Jun 26", "Jul 26", "Aug 26", "Sep 26", "Oct 26"],
                            series=[("ASK y/y", [-0.06, -0.05, -0.07, -0.05, -0.06, 0.03, 0.05, 0.08, 0.06, 0.03, 0.06, 0.05]),
                                    ("Load factor change (pp/100)", [0.030, 0.027, 0.038, 0.050, 0.067, -0.009, -0.020, -0.048, 0.000, 0.004, 0.006, 0.020])],
                            unit="%", source="Norwegian monthly traffic reports for Nov 2025-Oct 2026 (NewsWeb; published 4 Dec 2025-5 Nov 2026)", date="5 Nov 2026"),
                       dict(kind="table", title="Competitors' moves", headers=["Operator", "Move", "Date", "Source"],
                            rows=[["SAS", "AF-KLM to 60.5 % (EU remedies offered; closing targeted Q1 2027, headline)", "2025-27", "SAS / MLex headline"],
                                  ["SAS", "Rank 1 on big domestic and European routes in the DFØ state agreement", "16 Jun 2026", "SAS release"],
                                  ["SAS", "Equinor three-year agreement from 1 Feb 2027, more Stavanger/Bergen capacity", "24 Aug 2026", "SAS release"],
                                  ["Ryanair", "Torp only (10 routes winter 2026); average fare -4 % in H1 FY27", "2 Nov 2026", "Ryanair H1 FY27"],
                                  ["Wizz Air", "New routes Bergen/Oslo to Eastern Europe; no domestic flying since 2021", "Apr 2026", "Avinor; Wizz"],
                                  ["Norwegian", "Q1 2027 capacity cut >5 % vs plan (fuel, Dubai cancelled)", "28 Oct 2026", "Q3-26 p11"]],
                            source="FORSTAAELSE.md section 2.4 (dated sources, headlines only from news)", date=D, left=(0, 1, 2, 3), wrap=True)],
             into_model=[("Norwegian ASK growth", "+5 / +4 / +3.5 / +3 / +3 / +2.5 / +2 % (2027-33E)", "Drivers | vol_a"),
                         ("Widerøe ASK", "-3 % 2027E (guided), +1 % after", "Drivers | vol_b"),
                         ("Unit revenue", f"+2 % inflation {N.DRIFT * 100:+.2f}% real drift + the fuel change (50 % in the year, 50 % the next)", "Drivers | px_a")]),
        dict(title="Returns and cash: ROIC with leases, economic profit, EBITDAR to cash, and the fleet",
             question="What does Norwegian earn on its capital including the aircraft it leases, where does EBITDAR go, and what does the order book do to free cash flow?",
             text=[f"ROIC = NOPAT margin × invested-capital turnover. Including leases (right-of-use assets in invested capital and EBIT after IFRS 16) the group earned "
                   f"~{_pc(_ROIC['2025'])} in 2025 on NOK ~{_f(_IC['2025'] / 1000, 1)}bn of capital – {(_ROIC['2025'] - _W) * 100:.1f}pp {'above' if _ROIC['2025'] > _W else 'below'} our WACC of {_pc(_W)} "
                   f"(economic profit NOK {_f(_EP['2025'])}m); underlying (without the 2025 gains and FX) {_pc(_ROIC_U)}. Without leases ROIC is not meaningful: the "
                   "invested capital excluding right-of-use assets is negative or small because customers prepay their tickets (air traffic settlement liabilities NOK "
                   "4.4bn at YE2025).",
                   "Cash: the company's cash flow from operations is BEFORE interest paid (it sits in financing) and lease payments are in financing too. In 2025 EBITDAR of "
                   "7 887 became CFO of 7 840 (working capital and prepayments offset tax and other items); after lease payments (2 624), capex net of sales (4 920, of "
                   "which the 13 aircraft bought out of leases), interest (157) and dividends (950) cash fell.",
                   f"The fleet: NOK 43.0bn of aircraft and engine commitments (Q4 2026 1.1bn, 2027 8.3bn, 2028 7.9bn, 2029 7.1bn, 2030 11.8bn, 2031+ 6.8bn) for the "
                   f"remaining 75 of 80 737 MAX 8s. We assume 50 % owned (capex, financed by aircraft loans inside net debt) and 50 % sale-and-leaseback (rent of ~NOK "
                   f"{N.LEASE_RATE_MAX:.0f}m a year per aircraft, EST at the 6.9 % IBR over 12 years with a 50 % residual), and leased 737-800s redelivered as the MAX arrive. "
                   f"Capex is {(_b['capex'][1] / _b['da'][1]):.1f}x D&A in 2027E; all owned: {_wis('Fleet: all remaining MAX deliveries owned')} a share, all SLB: "
                   f"{_wis('Fleet: all remaining MAX deliveries sale-and-leaseback')} on the operating basis – a spread that is an artefact of discounting debt-like rent at the WACC. "
                   f"Capitalised (rent as debt, cohort by cohort), the same choice gives {_CAP['owned']['ps']:.1f} / {_CAP['slb']['ps']:.1f}: what is left is the residual "
                   "the lessor keeps (a SLB liability of ~NOK 430m against a NOK 552m aircraft) and the lessor's lower cost of money. Owned aircraft now depreciate over "
                   "25 years to a 15 % residual – the same economic life the lease rate assumes."],
             exhibits=[dict(kind="table", title="ROIC including leases and economic profit (NOKm)", headers=["", "2023", "2024", "2025"],
                            rows=[["NOPAT (EBIT reported x 78 %)"] + [_f(_NOP[y]) for y in ("2023", "2024", "2025")],
                                  ["Invested capital incl. right-of-use (average)"] + [_f(_IC[y]) for y in ("2023", "2024", "2025")],
                                  ["NOPAT margin"] + [_pc(_NOPM[y]) for y in ("2023", "2024", "2025")],
                                  ["Capital turnover (x)"] + [f"{_TURN[y]:.2f}" for y in ("2023", "2024", "2025")],
                                  ["ROIC incl. leases"] + [_pc(_ROIC[y]) for y in ("2023", "2024", "2025")],
                                  ["Economic profit at our WACC"] + [_f(_EP[y]) for y in ("2023", "2024", "2025")]],
                            source="Norwegian annual reports 2023-2025 (case calculation: NWC + PP&E + PDPs + intangibles + right-of-use assets)", date=D, left=(0,)),
                       dict(kind="bar", title="Fleet capex (owned share) vs owned D&A and lease payments, airline (NOKm, EST)",
                            x=["2026E", "2027E", "2028E", "2029E", "2030E", "2031E", "2032E", "2033E"],
                            series=[("Capex", [round(x) for x in _fl["capex"]]), ("Owned D&A", [round(x) for x in _fl["da"]]), ("Lease payments", [round(x) for x in _fl["lease"]])],
                            unit="n", source="Q3-26 note 13 (commitments); case model (norwegian_data._fleet)", date=D,
                            note="MAX in the fleet: " + " / ".join(str(x) for x in _fl["max"]) + " (YE2026-33E)."),
                       dict(kind="waterfall", title="2025: from EBITDAR to the change in cash (NOKm)", labels=["EBITDAR", "Other op.", "Leases", "Capex", "Interest", "Dividend", "Other", "Δ cash"],
                            values=[7887, -47, -2624, -4920, -157, -950, -1623, -2434], totals=[0, 7],
                            source=AR25 + " p124 (cash flow), note 16", date="10 Apr 2026",
                            note="CFO 7 840 is before interest paid. 'Other' = debt (+3 402 / -2 413), perpetual buy-back (-900), RCB deposit (-1 532), other. Δ cash excl. financial investments."),
                       dict(kind="table", title="The fourth quarter after the balance sheet: 30 Sep 2026 → YE2026E net debt excl. leases (NOKm, EST)",
                            headers=["Item", "NOKm", "Note"],
                            rows=[["NIBD excl. leases, 30 Sep 2026", _f(_QB["nibd_q3"]), "net cash (Q3-26 note 9, p30)"],
                                  ["Q4E EBIT adj. (EBIT less lease interest)", _f(_QB["ebit_adj"]), f"EBIT {_f(_q['ebit'])}, no cash tax (losses)"],
                                  ["+ owned D&A − capex", _f(_QB["da"] + _QB["capex"]), "a quarter of the base + one owned MAX"],
                                  ["Seasonal working capital", _f(_QB["nwc"]), "CFO less EBITDAR in Q4 2024 / Q4 2025 (DERIVED average)"],
                                  ["Net interest excl. leases; buy-back", _f(_QB["netfin_x"] + _QB["buyback"]), "up to NOK 45m buy-back (NewsWeb 687354)"],
                                  ["NIBD YE2026E before the deal", _f(_QB["nibd_ye_pre"]), ""],
                                  ["NLTG cash leg less NLTG's net cash", _f(_QB["deal"]), "SEK 3 520m x 0.9533 - SEK 1 225m"],
                                  ["NIBD YE2026E with the deal", _f(_QB["nibd_ye"]), "= the workbook's year-end NIBD (2026E NWC solved to it)"],
                                  ["In the EV bridge: Q4E FCFF less the stub", _f(N.Q4_CASH_ADJ), f"{_f(_QB['fcff'])} − {N.STUB * 100:.1f} % × {_f(N.FCFF_2026_MODEL)}"]],
                            source=Q3 + " p14, p25, p30; case model", date=D, left=(0, 2))],
             into_model=[("Fleet financing", "50 % owned / 50 % SLB of the remaining 75 MAX", "unit build → Drivers | mcapex, lease"),
                         ("Owned D&A", "base +2 % a year; new owned MAX over 20 years", "Drivers | da"),
                         ("NWC", "2026E solved to the bridge; -15 % of the airline's revenue change after", "Drivers | nwc"),
                         ("Tax", "22 % in the P&L and NOPAT; the loss carry-forwards' cash value in the bridge", f"Inputs | other_adj (+{_f(_TL['pv'])})")]),
        dict(title="Valuation: the cost of capital as a range, the lease basis, the terminal margin and what the price implies",
             question="Which WACC is defensible, does the lease basis change the answer, why 5.5 % in perpetuity, and where is the rating line?",
             text=[f"Beta: the eight listed peers regressed weekly on their home indices over five years (n = 260 each) give raw betas 1.17-1.78. Norwegian's own "
                   f"beta is {N.NAS_BETA['beta']:.2f} (standard error {N.NAS_BETA['se']:.2f}, n = {N.NAS_BETA['n']}, R² {N.NAS_BETA['r2'] * 100:.0f} %) – not used. "
                   f"The first edition unlevered the peers with debt excluding leases (median asset beta {_LB['bu_template']:.2f}) and so gave Norwegian the lease load "
                   f"of an average peer (~0.3x equity). Norwegian's lease liabilities are {_LB['le']:.2f}x its pro forma equity. Unlevered including leases the peers' "
                   f"median asset beta is {_LB['bu_incl']:.2f}; relevered for Norwegian's lease load: {_LB['bu_incl']:.2f} x (1 + 0.78 x {_LB['le']:.2f}) = "
                   f"{_LB['bu_ex']:.2f} ex leases; at a 20 % financial D/V: equity beta {_LB['bl']:.2f}, Ke {_pc(_LB['ke'])} (rf {_pc(N.WACC_INPUTS['rf'], 3)}, "
                   f"ERP 5.0 %, size premium 0 % by the house table), WACC {_pc(_W)}. In the workbook the difference to the template's beta enters as 'specific' "
                   f"(+{N.WACC_INPUTS['specific'] * 100:.2f}pp of Ke) – a lease adjustment, not a risk premium.",
                   f"One lease basis, both shown. Base: leases as an operating cost (FCFF after rent, net cash excl. leases), WACC with the lease-intensity beta. Cross-check: "
                   f"leases capitalised (rent out of the cash flow, new liabilities rolled forward aircraft by aircraft, NLTG's book acquired once in the bridge, WACC "
                   f"{_pc(_CAP['base']['wacc'])} at a D/V incl. leases of {_pc(_CAP['base']['dv'], 0)}): NOK {_CAP['base']['ps']:.1f} with the deal, "
                   f"{_CAP['standalone']['ps']:.1f} stand-alone. The gap to the base ({_V['with_deal'] - _CAP['base']['ps']:.1f}) is the discount rate on rent: the "
                   "operating basis discounts it at the WACC, the capitalised basis at the 6.9 % IBR – the capitalised basis is the one that is neutral to owning vs leasing.",
                   f"Terminal: g 2 %, RONIC = WACC, and an airline margin that is earned: unit revenue grows with inflation, passes the fuel change on with a lag and has "
                   f"one long-run real drift ({N.DRIFT * 100:+.2f}% a year) set so the base reaches 5.5 % – then held fixed, so fuel, costs and SAF after 2030 move the "
                   f"terminal value. 6.5 % / 5.0 %: {_wis('Terminal airline EBIT margin 6.5')} / {_wis('Terminal airline EBIT margin 5.0')}; RONIC 1.5x WACC "
                   f"{_wi('RONIC 1.5')}.",
                   f"Target and rating: fair value 0.7 x DCF {_V['with_deal']:.2f} + 0.3 x peer value {_peer_ps:.2f} (forward P/E {_m_pe1:.1f}x x 2027E EPS "
                   f"{_p['eps'][1]:.2f}), rolled forward at Ke {_pc(_KE_)} less the dividend: {_tp_raw:.2f} before rounding. The SELL line (expected return = Ke − 5pp) "
                   f"is {_sell_line:.2f}, the BUY line {_hold_line:.2f}. The house rule (ANALYSE.md 1.3, rating definitions in META) uses the base-case target; binary "
                   f"events are to be probability-weighted (rule A15) – here the weights 30/50/20 give {_pw0:.2f} (bear floored at zero) and a target of {_tp_pw:.2f}. "
                   "Both are SELLs. What would change it: NLTG earning the company's +2pp and Norwegian ~7 %+ for good (the bull story), or a WACC near 8 %."],
             exhibits=[dict(kind="table", title="Peer betas: weekly regression on the home index, 5 years (n = 260)",
                            headers=["Peer", "Index", "Raw β", "SE", "R²", "D/E", "Asset β"],
                            rows=[[pz[0], _IDX[pz[0]], f"{pz[10]:.2f}", f"{_BSE[pz[0]][0]:.2f}", f"{_BSE[pz[0]][1]:.2f}", f"{pz[11]:.2f}",
                                   f"{(0.67 * pz[10] + 0.33) / (1 + (1 - pz[12]) * pz[11]):.2f}"] for pz in N.PEERS]
                                 + [["Median (used)", "", "", "", "", "", f"{N._W0[2]:.2f}"],
                                    ["Norwegian (not used)", "OSEBX", f"{N.NAS_BETA['beta']:.2f}", f"{N.NAS_BETA['se']:.2f}", f"{N.NAS_BETA['r2']:.2f}", "–", "–"]],
                            source="Yahoo Finance weekly prices 6 Dec 2021-23 Nov 2026; quarterly balance sheets (case calculation). D/E = debt excl. leases / market cap", date=D, left=(0, 1)),
                       dict(kind="table", title="DCF value per share over the defensible choices (NOK)", headers=["Choice", "WACC / input", "DCF"],
                            rows=[["Base (rf spot, median beta, D/V 20 %)", _pc(_W, 2), f"{_V['with_deal']:.1f}"],
                                  ["rf = 3-month average 4.46 %", "", _wis("WACC with rf")], ["Target D/V 10 %", "", _wis("WACC with target D/V 10")],
                                  ["Target D/V 30 %", "", _wis("WACC with target D/V 30")], ["Mean instead of median asset beta", "", _wis("WACC with the peers")],
                                  ["WACC +1pp / -1pp", "", f"{_wis('WACC +1pp')} / {_wis('WACC -1pp')}"],
                                  ["Leases capitalised (EST cross-check)", _pc(_CAP['base']['wacc'], 2), f"{_CAP['base']['ps']:.1f}"],
                                  ["WACC without the lease-intensity beta", "8.65 %", _wis("WACC without the lease-intensity")],
                                  ["Owned / SLB fleet, operating basis", "", f"{_wis('Fleet: all remaining MAX deliveries owned')} / {_wis('Fleet: all remaining MAX deliveries sale-and-leaseback')}"],
                                  ["Owned / SLB fleet, capitalised", "", f"{_CAP['owned']['ps']:.1f} / {_CAP['slb']['ps']:.1f}"],
                                  ["Terminal margin 6.5 % / 5.0 %", "", f"{_wis('Terminal airline EBIT margin 6.5')} / {_wis('Terminal airline EBIT margin 5.0')}"],
                                  ["Probability-weighted (bear floored at 0)", "", f"{_pw0:.1f}"],
                                  ["Stand-alone (no deal)", "", f"{_V['standalone']:.1f}"],
                                  ["Bear / bull story", "", f"{_story['bear']:.1f} / {_story['bull']:.1f}"]],
                            source="whatif_norwegian.py (Excel, same build as the base); norwegian_data", date=D, left=(0,)),
                       dict(kind="table", title="Norwegian's own trading multiples since the reconstruction (year-end price, reported EPS on weighted shares)",
                            headers=["", "2022", "2023", "2024", "2025", "Now"],
                            rows=[["Share price (NOK)", "7.34", "10.72", "11.00", "17.45", f"{_PRICE:.2f}"],
                                  ["EPS reported, basic (NOK)", "0.99", "1.70", "1.26", "2.60", f"LTM {(-0.02 - 0.34 - 0.53 + 1.75):.2f}"],
                                  ["P/E (x)", f"{7.344 / 0.99:.1f}", f"{10.72 / 1.70:.1f}", f"{11.00 / 1.26:.1f}", f"{17.45 / 2.60:.1f}", f"{_PRICE / 0.86:.1f}"],
                                  ["EV incl. leases / EBITDAR (x)", f"{(7.344 * 930.0 + 2326) / 2363.4:.1f}", f"{(10.72 * 961.8 + 4548) / 5754.1:.1f}",
                                   f"{(11.00 * 963.9 + 5197) / 6907:.1f}", f"{(17.45 * 1052.2 + 9491) / 7887:.1f}", f"{_EV_EBITDA:.1f}"]],
                            source="Norwegian annual reports (EPS, EBITDAR, NIBD incl. leases); Yahoo Finance year-end closes; case calculation. 2021 and earlier: reconstruction, not comparable",
                            date=D, left=(0,), note="EV = year-end market cap (year-end shares) + the company's NIBD incl. leases. LTM EPS = Q4 2025 + Q1-Q3 2026 (EST from net profit / shares).")],
             into_model=[("WACC", f"{_pc(_W, 2)} (Ke {_pc(_KE, 2)} incl. the lease-intensity beta, D/V 20 % excl. leases, spread 2.0pp)", "WACC sheet"),
                         ("Terminal", "g 2 %, RONIC = WACC, airline EBIT margin 5.5 % earned in 2033E", "Drivers D; unit build"),
                         ("Peer value", f"median forward P/E {_m_pe1:.1f}x × 2027E EPS {_p['eps'][1]:.2f} = NOK {_m_pe1 * _p['eps'][1]:.1f} (peer year 2027E)", "Comps sheet")]),
    ],
    competition={
        "Norway – domestic and Avinor airports": dict(
            intro="Avinor's airports handled 53.1m passengers in 2025 (+3.3 %, ~98 % of 2019); Jan-Oct 2026 +1.6 % (domestic +0.5 %, international +3.0 %). "
                  "Domestic flying is a mature, near-zero-growth market.",
            headers=["Operator", "Model", "Position", "Fleet / capacity", "Latest move", "Source", "Observed"],
            rows=[("Norwegian", "Low-cost short-haul", "#1 at Avinor (Mar 26); 37 % domestic (TØI 2023)", "98 737s", "Q1 27 capacity -5 % vs plan", "Avinor; TØI; Q3-26", D),
                  ("SAS", "Network (SkyTeam)", "42 % domestic (TØI 2023); AF-KLM to 60.5 %", "n.a. (unlisted)", "DFØ rank 1; Equinor Feb 27", "TØI; SAS", D),
                  ("Widerøe (Norwegian)", "Regional / PSO", "21 % domestic; PSO ~28 % of revenue", "50 Dash 8 / E2", "2 E195-E2 from Q1 28", "TØI; Q3-26; NewsWeb 686540", D),
                  ("Ryanair", "Low-cost", "Torp only; never domestic", "–", "Bari from summer 2027", "Ryanair", D),
                  ("Wizz Air", "Low-cost", "International only since 2021", "–", "New routes Apr 26", "Avinor", D),
                  ("Route-level market shares", "–", "not available (paid data)", "–", "–", "–", D)],
            takeaway="No new domestic jet competitor; the risk is SAS with a stronger owner competing for corporate contracts, not a low-cost price war."),
        "Sweden, Denmark and leisure Europe": dict(
            intro="Arlanda total flat in Oct 2026 (international +2 %, domestic -8 %); Copenhagen a record 32.4m in 2025. Leisure routes compete with Ryanair, Wizz and easyJet.",
            headers=["Market / operator", "Type", "Latest", "vs 2019", "Comment", "Source", "Observed"],
            rows=[("Arlanda", "Airport", "2.23m Oct 26 (0 %)", "-1 %", "Domestic -19 %", "Swedavia", D),
                  ("Copenhagen", "Airport", "3.2m Oct 26 (+4 %)", "~107 % (2025)", "Transfer +27 % (2025)", "CPH", D),
                  ("Ryanair Sweden", "Low-cost", "8 aircraft, 83 routes (S26)", "–", "Swedish air tax gone 1 Jul 25", "Ryanair", D),
                  ("NLTG (to be acquired)", "Tour operator + airline", "#1 SE/NO/DK, #2 FI", "–", "1.3m guests; 12 Airbus", "NLTG-P p6, p19", D)],
            takeaway="Outside Norway Norwegian meets the low-cost carriers on price; NLTG moves part of the leisure volume into packages with its own airline."),
    },
    macro=dict(columns=["Norway", "Sweden / Denmark / euro area"],
               rows=[("Policy rate", "4.50 % (unchanged 5 Nov; next 17 Dec)", "Riksbank 2.00 %; Nationalbanken 2.25 %; ECB deposit 2.50 %", "Norges Bank; Riksbank; ECB", "Nov 2026"),
                     ("CPI / core, Oct 2026", "3.6 % / 2.7 %", "–", "SSB", "Oct 2026"),
                     ("Household consumption", "Q3 +1.6 % q/q (volume); SSB 2027E +2.1 %", "–", "SSB; Norges Bank MPR 3/26", "Sep-Nov 2026"),
                     ("Consumer confidence", "Q4: -22.5 (Q4 2025: -3.7)", "Denmark -19.3 (Nov); KI households 94.3 (Oct)", "Finans Norge; DST; KI", "Q4 / Nov 2026"),
                     ("USD/NOK; EUR/NOK; SEK/NOK", "9.75 (-4.7 % y/y); 10.69 (-9.8 %); 0.953 (-11.2 %)", "", "Norges Bank", "27 Nov 2026"),
                     ("10-year government bond", "4.165 % (26 Nov); 3-month average 4.46 %", "", "Norges Bank", "26 Nov 2026"),
                     ("Jet fuel / Brent", "USD 1 127/t (24 Nov); Brent futures Jan-27 95.4, Dec-27 77.0", "", "EIA; NYMEX", "24-27 Nov 2026"),
                     ("Outbound / inbound travel", "H1 2026 ~3.2m trips abroad (+~10 %); foreign guest nights +4.2 % (Sep)", "", "SSB", "2026"),
                     ("EUA (EU ETS)", "~EUR 90/t (2-13 Nov 2026); full auctioning for aviation from 2026", "", "EEX via FORSTAAELSE R6", "Nov 2026")],
               bullets=["**The strong NOK cuts both ways:** USD costs (fuel, leases, maintenance) fall in NOK while half of revenue earned abroad falls too; the company's "
                        "sensitivity (+5 % USD/NOK = +NOK 647m of cost) says costs dominate.",
                        "**Households are squeezed but travel:** record-low confidence, yet outbound travel +~10 % in H1 2026; domestic business travel is still below 2019.",
                        "**Carbon is now a cost line:** free ETS allowances ended in 2026; SAF 2 % now, 6 % from 2030 (in our add-on from 2030).",
                        "**Rates → WACC:** rf 4.17 %, a 2.0pp spread and a beta for Norwegian's lease load give a WACC of " + _pc(_W) + "; −1pp is " + (_wi("WACC -1pp") if _WI else "n.a.") + " NOK a share."],
               exhibits=[dict(kind="bar", title="Policy rates and Norwegian CPI (%)", x=["Norges Bank", "CPI Norway", "Riksbank", "ECB deposit"],
                              series=[("Latest", [0.045, 0.036, 0.020, 0.025])], unit="%", legend=False, source="Norges Bank, SSB, Riksbank, ECB", date="Nov 2026")]),
    valuation_lead=(f"Peer value, reproducible from the peer table: the peers' median forward P/E {_m_pe1:.1f}x (seven peers inside 0-50x) × our 2027E EPS of NOK "
                    f"{_p['eps'][1]:.2f} – the first year on the post-deal perimeter, matching the 1 354m diluted shares – = NOK {_m_pe1 * _p['eps'][1]:.1f}. "
                    f"EV/EBIT is not used for 2027E (no forward EV multiples without a paid terminal). On 2026E – earnings without NLTG on the post-deal share count, "
                    f"inconsistent – the trailing multiples would give a target of NOK {_wiv('Peer value on 2026E', 'tp')} and a {_wiv('Peer value on 2026E', 'rating')} (median EV/EBIT {_m_ev_ebit:.1f}x incl. "
                    f"leases, P/E {_m_pe0:.1f}x). The DCF carries 70 % of the target. Betas come from all eight peers. "
                    "The NLTG listing prospectus (16 Oct, supplement 26 Nov 2026) is the one document that could settle NLTG's IFRS figures, the bond terms and "
                    "2027E EPS; it could not be read (the IR site refuses automated requests) and is on Oscar's list."),
    cap_rows=[("Shares outstanding / pro forma (m)", f"{_f(N.SHARES, 1)} / {_f(_SH_PF, 1)}"),
              ("Market cap today / pro forma (NOKm)", f"{_f(_PRICE * N.SHARES)} / {_f(_PRICE * _SH_PF)}"),
              ("Net cash excl. leases, 30 Sep 2026 (NOKm)", "6 551"),
              ("Pro forma net cash after the NLTG cash leg (NOKm)", _f(6551 - N.DEAL["nibd_add"])),
              ("Lease liabilities: airline / NLTG (est.) (NOKm)", f"12 612 / {_f(5344 * N.SEKNOK)}"),
              ("EV excl. leases: today / pro forma (NOKm)", f"{_f(_PRICE * N.SHARES - 6551 + 418 - 51)} / {_f(_PRICE * _SH_PF - 6551 + N.DEAL['nibd_add'] + 418 - 51)}"),
              ("EV incl. leases: today / pro forma (NOKm)", f"{_f(_PRICE * N.SHARES - 6551 + 418 - 51 + 12612)} / {_f(_PRICE * _SH_PF - 6551 + N.DEAL['nibd_add'] + 418 - 51 + 12612 + 5344 * N.SEKNOK)}"),
              ("52-week high / low", "17.98 / 10.79"), ("Free float", N.MARKET["free_float"])],
    growth_labels=("– of which fleet growth (aircraft; history only)", "– of which capacity (ASK) beyond the fleet", "– of which revenue per ASK (2027E: incl. NLTG's entry)"),
    driver_rows=[("Capacity (ASK) growth – {a}", "vol_a", "p"), ("Capacity (ASK) growth – {b}", "vol_b", "p"), ("Revenue per ASK growth – {a}", "px_a", "p"),
                 ("Revenue per ASK growth – {b}", "px_b", "p"), ("Revenue growth – {c} (from 2028E; enters in 2027E)", "px_c", "p"), ("Fuel in % of revenue", "cogs", "p"),
                 ("Lease payments in % of revenue", "lease", "p"), ("Owned D&A in % of revenue", "da", "p"), ("Capex in % of revenue (fleet + base)", "mcapex", "p"),
                 ("NWC / sales", "nwc", "p"), ("Tax rate (P&L)", "tax", "p"), ("Payout ratio", "payout", "p")],
    revision_notes=["Reviewed edition (30 Nov 2026) after an independent red-team review of the first build (29 Nov 2026). DCF 13.9 → 7.1 with the deal, 9.5 → 4.2 without; target 14 → 8; HOLD → SELL.",
                    "NLTG at its LTM 4.5 % margin held flat (first build 5.5 % / 6.0 %): NLTG EBITA −NOK 0.1-0.2bn a year; the company's +2pp is the bull case.",
                    "EPS 2027E 1.30 → 1.03: the planned bond's carry (EST) and NLTG's IFRS 16 front-loading are now in the P&L (special items).",
                    "The long-run airline margin is earned (5.5 %) instead of forced to 6.0 %; fuel passes through in full with a one-year lag; owned aircraft over 25 years to a 15 % residual.",
                    "WACC 8.65 % → 9.70 %: a beta for Norwegian's own lease load (lease liabilities ~1x equity vs ~0.3x for the peers). Capitalised cross-check 9.1 (miscalculated) → 5.1.",
                    "Revenue and EBITDA move little; the value moves through the margin path, NLTG and the discount rate (bridge in the case notes)."],
    reverse_text=[f"Read backwards, the price implies a long-run airline EBIT margin of ~{_pc(N.IMPLIED['term_m'])} (IFRS 16) with NLTG at its LTM margin – against "
                  f"our 5.5 %, Norwegian's clean {_pc(_clean[2025])}-{_pc(_clean[2024])} and the peers' IFRS 16 median {_pc(_T['peer_median'])}.",
                  "Solved for the WACC instead, the price needs a cost of capital well below ours (see the reverse-DCF table).",
                  f"Without the deal the gap is wider: stand-alone NOK {_V['standalone']:.1f}."],
    data_map=[("Consensus by line", "Partly", "Yahoo revenue and EPS (6/4 analysts); EBITDA, EBIT, DPS not available; whether it includes NLTG is not known"),
              ("NLTG pro forma, quarterly profile, IFRS accounts", "Not available", "the listing prospectus (16 Oct, supplement 26 Nov 2026) could not be fetched – Oscar must download it by hand"),
              ("Capacity split domestic / Nordic / Europe; route market shares", "Not available", "OAG/Cirium/CAPA are paid"),
              ("Boeing/lessor delay compensation", "Not available", "netted in the lease line; a DERIVED upper bound only"),
              ("Realised fuel price per tonne", "Not available", "only the ±10 % sensitivity; the per-tonne add-on is a DERIVED residual"),
              ("Avinor charges 2027, CO2 tax 2027, PSO budget 2027", "Not verified", "2026 Avinor levels and 2024-2026 PSO budgets verified; 2027 figures left out (regjeringen.no blocks automated reads)"),
              ("Spenn Group economics", "Not available", "valued at book (NOK 51m)")],
    flips=[f"The bull story – jet falls faster than fares, Program X, NLTG at the company's +2pp – gives NOK {_story['bull']:.1f}: a BUY. It needs a long-run airline margin above 9 %.",
           f"Terminal airline margin 6.5 %: {_wis('Terminal airline EBIT margin 6.5')}; WACC −1pp: {_wis('WACC -1pp')}; without the lease-intensity beta (8.65 %): {_wis('WACC without the lease-intensity')} – still below the price.",
           f"Fares that pass only half of every fuel change on, for good: {_wis('Fuel pass-through 50 %')}.",
           f"The bear story – jet held at USD 1 127/t, 80 % passed on in the end, fare pressure – is {_story['bear']:.1f}: below zero, i.e. the equity would need new capital."],
    unknowns=["The NLTG listing prospectus and its supplement (pro forma IFRS figures, NLTG's quarterly profile, the bond terms, the locked-box date, transaction and "
              "integration costs) – not read; the one document that could settle the NLTG and EPS questions. To be downloaded by hand.",
              "The Middle East hit to NLTG's summer 2026 and the integration costs – the company gives no figures (what-ifs only).",
              "The size of the Boeing/lessor delay compensation in 2024-2025 (only a DERIVED upper bound) and the trademark settlement in 2023.",
              "The EU decision on NLTG: no case number or decision found by 29 Nov 2026.",
              "Avinor's 2027 charges, the 2027 CO2-tax rate for non-ETS aviation and the 2027 PSO budget (search excerpts only; left out of the model).",
              "Realised fuel cost per tonne and its parts (ETS, SAF, into-plane): only the sensitivity is disclosed.",
              "Fleet financing of the remaining 75 MAX (owned vs sale-and-leaseback) and the delivery schedule by year (commitments are disclosed in NOK only).",
              "Whether Yahoo's 2027E consensus includes NLTG."],
    sources=[("Norwegian Q3 2026 report and presentation (28 Oct 2026); Q1, Q2 2026 and Q4 2025 reports", "Quarters, segments, balance sheet 30 Sep 2026, guidance, hedges, commitments", "2026"),
             ("Norwegian annual reports 2022-2025", "History, lease and tangible-asset notes, tax losses, owners", "2023-2026"),
             ("Norwegian monthly traffic reports Nov 2024-Oct 2026 (NewsWeb)", "Monthly ASK, load factor, unit revenue, hedge positions", "2024-2026"),
             ("NLTG acquisition presentation, EGM notice and minutes (NewsWeb 676265, 676411, 677824)", "Deal terms, NLTG LTM figures and balance sheet", "Jun-Jul 2026"),
             ("Yahoo Finance via yfinance", "NAS closes, consensus, peer market data and betas, NYMEX BZ/HO futures settlements", "27-29 Nov 2026"),
             ("Peers' annual reports FY2015-FY2026", "Ten-year EBIT margins (KILDER.md lists each document)", "29 Nov 2026"),
             ("Norges Bank, SSB, Riksbank, ECB, EIA, Avinor, Swedavia", "Rates, FX, CPI, consumption, jet and Brent, airport traffic", "Sep-Nov 2026"),
             ("Case model (Equity Research Toolkit workbook, model_builder/norwegian_data.py)", "Every estimate, scenario, sensitivity and valuation figure", D)],
)
