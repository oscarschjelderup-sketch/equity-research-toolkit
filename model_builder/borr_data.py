"""Borr Drilling Limited – real case data for the Equity Research DCF toolkit (first edition, 29 November 2026).

Same interface as example_data.py / elkem_data.py / europris_data.py. All figures in USD m unless stated (the company reports in USD
under US GAAP; the model and the report are in USD on the NYSE price; the Oslo price and USD/NOK are a memo). History 2019A-2025A,
forecast 2026E-2033E, valuation date 27 Nov 2026 (last close before the model date 29 Nov 2026), balance sheet 30 Sep 2026.

The case question: Borr's equity (~USD 1.3bn) sits under ~USD 2.3bn of net debt at 7.4x LTM EBITDA – a levered claim on jack-up day
rates. The forecast is therefore a rig-by-rig build in Python (_build below): every one of the 28 wholly owned rigs (Prospector 5, lost
24 Oct 2026, is out of the fleet, its backlog and its book value from that date) with its firm days per year from the Fleet Status
Report of 18 Nov 2026, an ESTIMATED rate for each contract (Borr does not disclose realised day rates per rig – every rate is EST with its
evidence), and the open days at the scenario's utilisation and deck rate. Costs per rig-day by status (operating, idle/warm-stacked,
bareboat), G&A, SPS/maintenance and activation capex. The workbook (segment mode) receives the drivers the build implies:
A = dayrate revenue (volume = operating rig-days, price = revenue per operating rig-day), B = bareboat charter revenue (and the related-
party bareboat/services revenue of 2019-2024), C = management contract revenue; rig opex in "COGS", G&A as a fixed cost.

2026E = nine months reported + Q4E (Q4 anchored on the company's guidance "broadly in line with Q3" Adjusted EBITDA of 78.9); every
scenario keeps 2026E and the scenario switch starts in 2027E (ENGINE['scen_from']). Tax is a share of operating profit
(ENGINE['tax_base'] = 'ebit'): Borr pays tax on revenue / deemed profit where its rigs work; interest at group level shields no tax.

Sources (all public; every document with URL and date in examples/BORR/data/KILDER.md)
  [20F19]..[20F25]  Form 20-F annual reports for 2019-2025 (each year from the latest filing that shows it; split-adjusted shares)
  [Q3-26]  Q3 2026 interim report, 6-K filed 18 Nov 2026 (q320266-k.htm): balance sheet 30 Sep 2026 (p F-5), debt (note 17), shares (notes 10, 21-22),
           Prospector 5 (note 22), Mexico/JVs (notes 5, 6, 19)
  [Q3-26R] Q3 2026 earnings release, Ex 99.2 to 6-K filed 20 Nov 2026 (ef20085971_ex99-2.htm): quarter, guidance, covenant relief (p 4), contracting
  [Q3-26P] Q3 2026 presentation, Ex 99.2 to 6-K filed 20 Nov 2026 (ef20086006_ex99-2.htm): coverage 79 % / 52 %, 2026 YTD contracting statistics
  [FSR]    Fleet Status Report 18 Nov 2026, Ex 99.3 to 6-K filed 20 Nov 2026 (ef20085971_ex99-3.htm)
  [CALL]   Q3 2026 earnings call, 19 Nov 2026 – transcript published by Investing.com (third-party transcript of management's words; SECONDARY)
  [SSRCF]  Amended and restated super senior RCF, Ex 4.2 to 6-K filed 12 Aug 2026, clause 26 (covenants)
  [Q1..Q2-26, Q4-25..Q4-24]  earlier quarterly releases (6-K); [NW] Oslo Børs NewsWeb (BORR); [13D/G, F4] SEC Schedules 13D/13G, Form 4
  [YF]     Yahoo Finance via yfinance, 27-29 Nov 2026: BORR / BORR.OL closes, consensus, peer market data, weekly prices for the betas
  [UST]    U.S. Treasury daily par yield curve (home.treasury.gov), 27 Nov 2026; [EIA] EIA Brent spot (RBRTE) and STEO 10 Nov 2026
  [FT]     Finanstilsynet short-selling register, 24 Nov 2026
EST marks a case-team estimate (inputs stated); DERIVED a calculation from reported figures; everything else is reported. No broker research,
no paid rig databases (Westwood/RigLogix, Esgian, Clarksons, Petrodata – the Petrodata utilisation quoted below is cited by Borr itself).
"""

import math

YEARS = list(range(2019, 2026))
FY = list(range(2026, 2034))
DAYS = {y: (366 if y % 4 == 0 else 365) for y in range(2019, 2060)}

# ---- revenue lines [20F21 p F-3 (2019), 20F22 (2020), 20F23 (2021), 20F24 (2022), 20F25 p F-4 (2023-2025)] ----
_DAYRATE = [327.6, 265.2, 205.8, 358.7, 642.0, 848.2, 906.7]
_BAREBOAT = [0.0, 0.0, 0.0, 0.0, 0.0, 90.8, 78.2]
_RELATED = [6.5, 42.3, 39.5, 85.1, 129.6, 35.0, 0.0]          # Mexican JVs (Perfomex): bareboat and services to the related party until 2024
_MGMT = [0.0, 0.0, 0.0, 0.0, 0.0, 36.6, 35.9]
SEG_REV = {"A": _DAYRATE, "B": [round(a + b, 1) for a, b in zip(_BAREBOAT, _RELATED)], "C": _MGMT}
AVG_OPERATING_RIGS = [11.9, 12.8, 11.9, 15.9, 20.1, 20.1, 19.2]   # 20-F Item 5 operational measures (incl. rigs on bareboat)
# Volume A = operating rig-days on the company's definition (average operating rigs x days in the year, DERIVED); B and C carry no volume
# (the bareboat and management lines grow as revenue). Revenue per operating rig-day is NOT a contractual day rate (it mixes dayrate,
# mobilisation amortisation and reimbursables, and divides by rigs that earn bareboat revenue in segment B).
SEG_VOL = {"A": [round(r * DAYS[y] / 1000, 4) for r, y in zip(AVG_OPERATING_RIGS, YEARS)], "B": [0.0] * 7, "C": [0.0] * 7}   # '000 rig-days
SEG_LOC = {"A": [27, 24, 23, 22, 22, 24, 24], "B": [0] * 7, "C": [0] * 7}   # jack-ups owned at year end (20-F fleet sections; 2019 + one semi-sub)
LOCATIONS = list(SEG_LOC["A"])

HIST = dict(
    revA=SEG_REV["A"], revB=SEG_REV["B"], revC=SEG_REV["C"],
    cogs=[-307.9, -270.4, -180.5, -264.9, -359.3, -456.4, -500.6],     # rig operating and maintenance expenses (incl. reimbursables, credit losses)
    pers=[0.0] * 7,                                                    # not disclosed separately (inside rig opex and G&A)
    oth=[-50.4, -49.1, -34.7, -36.8, -45.1, -49.2, -50.4],             # general and administrative expenses
    da=[-101.4, -117.9, -119.6, -116.5, -117.4, -131.2, -148.0],       # depreciation of non-current assets
    rou_dep=[0.0] * 7,                                                 # US GAAP; operating leases are immaterial (ROU asset 1.5) – lease cost in opex
    special=[-25.2, -58.1, 1.2, -127.5, 0.6, 0.4, 0.3],                # impairments (-11.4/-77.1/0/-131.7) + acquired-backlog amortisation (-20.2, 2019) + gains on disposals
    netfin=[-137.1, -113.4, -95.0, -172.5, -194.3, -233.9, -236.2],    # other non-operating income + equity-method result + interest income + interest expense + other financial items
    lease_int=[0.0] * 7,
    tax=[-11.2, -16.2, -9.7, -18.4, -34.0, -58.2, -40.9],
    minority_pl=[1.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],                   # 2019: net loss attributable to NCI
    lease_pay=[0.0] * 7,
    # ---- balance sheet 31 Dec [20F20 p F-6 ... 20F25 p F-6] ----
    gw=[0.0] * 7, intang=[0.0] * 7,
    ppe=[2952.0, 2965.7, 2870.0, 2596.5, 2587.2, 2826.0, 2744.7],      # jack-up rigs, net + newbuildings + PP&E
    rou=[0.0] * 7,
    other_nca=[50.1, 64.6, 26.3, 47.3, 83.0, 77.0, 112.5],             # equity-method investments + other non-current assets (incl. the USD 36m Noble deposit at YE2025)
    inv=[0.0] * 7,
    rec=[80.5, 78.1, 97.3, 166.0, 224.9, 377.1, 327.0],                # trade receivables + due from related parties (Mexican JVs) + accrued revenue
    oca=[68.9, 43.5, 40.7, 73.4, 82.4, 77.0, 60.7],                    # other current assets (prepaid, deferred mobilisation costs, other)
    cash=[128.5, 19.2, 46.0, 118.5, 102.6, 62.5, 380.7],               # cash and cash equivalents incl. restricted cash (= the cash-flow statement's closing cash)
    equity=[1293.9, 1036.8, 889.9, 897.8, 984.0, 993.3, 1222.6], minority_bs=[0.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    debt_nc=[1709.8, 1906.2, 1915.9, 1191.1, 1618.8, 1992.5, 2021.0], debt_c=[0.0, 0.0, 0.0, 445.9, 82.9, 118.1, 129.3],   # carrying (net of fees/discounts)
    lease_nc=[0.0] * 7, lease_c=[0.0] * 7,
    deftax=[199.9, 156.0, 194.2, 338.4, 281.9, 166.1, 142.9],          # accrued interest + deferred revenue + onerous contracts + other liabilities (held flat in the forecast)
    pay=[14.1, 20.4, 34.7, 47.7, 35.5, 81.6, 33.8],                    # trade payables
    ocl=[62.1, 51.7, 45.6, 80.8, 77.0, 68.0, 76.0],                    # accrued expenses (accrued interest is outside working capital: a debt-like item)
    # ---- cash flow [20F21 p F-6 ... 20F25 p F-7] ----
    cfo=[-89.0, -54.8, -58.9, 62.5, -50.7, 77.3, 251.9],                # interest paid is inside CFO (2025: 205.1)
    capex=[-271.8, -42.4, -18.9, -83.3, -114.0, -409.4, -88.5],        # additions to rigs + newbuild instalments + PP&E
    acq=[0.7, -77.3, 59.8, 0.7, 9.8, 0.0, -36.0],                      # disposal proceeds, JV loans/securities, the Noble deposit (2025)
    div_paid=[0.0, 0.0, 0.0, 0.0, 0.0, -76.3, -4.7],
    fin_other=[397.3, 65.2, 44.8, 92.6, 139.0, 368.3, 195.5],          # equity issued + debt drawn - debt repaid + treasury shares/options
    # ---- KPIs and per-share data ----
    volA=SEG_VOL["A"], volB=SEG_VOL["B"], volC=SEG_VOL["C"],
    locA=SEG_LOC["A"], locB=SEG_LOC["B"], locC=SEG_LOC["C"], locations=LOCATIONS,
    ftes=[694, 418, 517, 1504, 1884, 2087, 2030],                      # employees (Item 6.D); workforce incl. contractors 2 784 in 2025
    shares=[55.409, 109.429, 136.812, 228.948, 252.582, 244.927, 307.215],   # outstanding at year end, m, adjusted for the 5:1 (Jun 2019) and 2:1 (Dec 2021) reverse splits
    dps=[0.0, 0.0, 0.0, 0.0, 0.0, 0.32, 0.0],                          # distributions paid in 2024 (USD 0.32); the USD 0.02 for Q4 2024 paid in Mar 2025 is counted in 2024's 76.3
    price=[18.10, 1.63, 2.06, 4.97, 7.36, 3.90, 4.03],                 # year-end NYSE close, split-adjusted [YF]; Borr traded mainly in Oslo until the NYSE listing (Jul 2019)
)
ADJ_EBITDA = [-17.8, 7.0, 31.3, 146.3, 367.8, 505.4, 470.1]          # company definition from 2024 (2019-2022 DERIVED on it); reported 2019-2022: -2.6 / 21.5 / 38.0 / 157.3
WAVG_SHARES = [53.739, 75.177, 134.726, 178.405, 244.27, 250.891, 262.336]
EPS_REPORTED = [-5.54, -4.22, -1.43, -1.64, 0.09, 0.33, 0.17]
RIG_UTIL = [0.433, 0.483, 0.533, 0.723, 0.924, 0.908, 0.800]          # 20-F Item 5 'rig utilisation' (operating days / available days)
ECON_UTIL = [0.959, 0.940, 0.948, 0.981, 0.979, 0.977, 0.976]
BACKLOG = [308.5, 132.1, 324.8, 929.8, 1206.5, 1382.8, 962.9]         # 20-F 'Total Contract Backlog' as first reported (definition changed for 2025)
DEBT_PRINCIPAL = [1679.7, 1857.5, 1862.5, 1582.8, 1790.0, 2179.6, 2210.0]
INTEREST_PAID = [69.0, 40.1, 57.2, 83.9, 217.4, 186.9, 205.1]


def simulate():
    """Return the historical data dict; assert that every balance sheet balances and every cash flow ties (cash incl. restricted)."""
    out = {k: list(v) for k, v in HIST.items()}
    for i in range(len(YEARS)):
        rev = out["revA"][i] + out["revB"][i] + out["revC"][i]
        ta = sum(out[k][i] for k in ["gw", "intang", "ppe", "rou", "other_nca", "inv", "rec", "oca", "cash"])
        tel = sum(out[k][i] for k in ["equity", "minority_bs", "debt_nc", "debt_c", "lease_nc", "lease_c", "deftax", "pay", "ocl"])
        assert abs(ta - tel) < 0.5, (YEARS[i], ta, tel)
        if i:
            d_cash = out["cash"][i] - out["cash"][i - 1]
            cf = sum(out[k][i] for k in ["cfo", "capex", "acq", "lease_pay", "div_paid", "fin_other"])
            assert abs(cf - d_cash) < 0.5, (YEARS[i], cf, d_cash)
        ebit = rev + out["cogs"][i] + out["pers"][i] + out["oth"][i] + out["da"][i] + out["special"][i]
        assert abs(ebit + out["netfin"][i] + out["tax"][i] - [-299.1, -317.6, -193.0, -292.8, 22.1, 82.1, 45.0][i]) < 0.5, YEARS[i]
        out.setdefault("rev", []).append(rev)
    return out


# ================================================================================================================
# 2026E = nine months reported + Q4E
# ================================================================================================================
QTR = {  # USD m [quarterly releases; Q3-26R]: dayrate, bareboat, mgmt, revenue, rig opex, G&A, gains, D&A, other non-op, equity method,
         # interest income, interest expense, other financial, tax, net result, Adj. EBITDA, avg operating rigs
    "Q1 2026": dict(dr=209.5, bb=26.6, mg=10.9, rev=247.0, opex=-144.7, ga=-13.8, gain=0.0, da=-42.5, nonop=0.0, eqm=-1.2, ii=1.7, ie=-63.2, of=-1.2,
                    tax=-11.1, net=-29.0, ebitda=88.5, rigs=22.4),
    "Q2 2026": dict(dr=187.7, bb=32.9, mg=11.7, rev=232.3, opex=-175.1, ga=-13.5, gain=0.1, da=-43.5, nonop=6.0, eqm=-0.3, ii=1.7, ie=-236.4, of=-1.8,
                    tax=-10.9, net=-241.4, ebitda=43.8, rigs=21.2),
    "Q3 2026": dict(dr=216.8, bb=36.4, mg=9.9, rev=263.1, opex=-170.5, ga=-14.0, gain=0.3, da=-43.7, nonop=0.0, eqm=-6.7, ii=1.5, ie=-56.0, of=-1.8,
                    tax=-10.9, net=-38.7, ebitda=78.9, rigs=22.9),
}
G9 = {k: round(sum(QTR[q][k] for q in QTR), 1) for k in QTR["Q1 2026"] if k != "rigs"}
G9["netfin"] = round(G9["nonop"] + G9["eqm"] + G9["ii"] + G9["ie"] + G9["of"], 1)          # -357.7 incl. the 176.3 extinguishment loss (Q2)
G9["capex"] = -203.0              # 9M additions to rigs incl. USD 175.1m cash for the five Noble rigs (Q1); maintenance ~27.9
G9["noble_cash"] = -175.1

# Q4 2026E. Anchor: "We currently anticipate Q4 Adjusted EBITDA performance to be broadly in line with Q3, despite the Prospector 5 impact" [Q3-26R p1]
# – 78.9 is the guided figure and our Q4. Lines (EST): dayrate revenue -3 % q/q (Prospector 5 lost 24 Oct before it started its BW Energy contract,
# so its 2026 revenue loss is small – USD 11m of backlog [Q3-26P slide 7]; Mist, Grid, Forseti, Joro and Sif roll off at the year end, Idun, Thor and
# Norve start); bareboat flat (Bestla and Forseti stay on the Noble bareboat to Dec 2026); management ~9.5; opex is what the guidance leaves.
Q4E = dict(dr=209.5, bb=36.0, mg=9.5, ga=-14.0, gain=0.0, da=-42.4, nonop=0.0, eqm=-3.0, ii=1.5, ie=-56.0, of=-1.8, tax=-11.0, ebitda=78.9, rigs=22.0)
Q4E["rev"] = round(Q4E["dr"] + Q4E["bb"] + Q4E["mg"], 1)
Q4E["opex"] = round(Q4E["ebitda"] - Q4E["rev"] - Q4E["ga"] - Q4E["gain"], 1)       # -162.1
# D&A -42.4 = Q3 43.7 less Prospector 5 (book 94.8 over ~18 remaining years ~ 1.3 a quarter), EST. Interest expense = Q3 (56.0: the new notes
# for a full quarter). Equity-method loss ~3 (BC Ventures; Q3 -6.7 incl. start-up losses), EST. Tax = 4.3 % of revenue (9M 4.4 %).
P5 = dict(insured=200.0, book=94.8, p_pay=0.90, deductible=5.0, uninsured_costs=10.0)
# Prospector 5 hull & machinery claim: insured value 200, due 24 Nov 2026, "recommended for payment" by the claims leader "subject to applicable
# policy terms and conditions"; receipt NOT confirmed in any primary source by 29 Nov 2026 [Q3-26R p1, p3; Q3-26 note 22]. Our expected value (EST):
# 90 % probability of payment in full x (200 - an assumed 5.0 deductible; the deductible is not disclosed) - 10.0 of uninsured costs (wreck removal
# and pollution are covered by the third-party liability insurance [Q3-26R p1]; the 10.0 is our allowance for what falls outside). Book value 94.8.
P5["expected"] = round(P5["p_pay"] * (P5["insured"] - P5["deductible"]) - P5["uninsured_costs"], 1)      # 165.5
P5["gain_expected"] = round(P5["expected"] - P5["book"], 1)                                           # 70.7 – the 2026E special item (EST)
Q4E["special"] = P5["gain_expected"]
Q4E["ebit"] = round(Q4E["ebitda"] + Q4E["da"], 1)
Q4E["netfin"] = round(Q4E["nonop"] + Q4E["eqm"] + Q4E["ii"] + Q4E["ie"] + Q4E["of"], 1)
Q4E["net"] = round(Q4E["ebit"] + Q4E["special"] + Q4E["netfin"] + Q4E["tax"], 1)
Q4E["net_ex"] = round(Q4E["net"] - Q4E["special"], 1)
Q4E["capex"] = -20.0             # maintenance; 2026 "below $50 million ... or around $50 million" [CALL] less 9M ~28
Q4E["cash_int"] = -5.3           # coupons paid in Q4: 2033 converts (3.5 % on 300, 1 Nov) ~5.25; the notes pay on 15 Jan and 15 Jul; the Noble credit is PIK
Q4E["int_accrual"] = -51.2       # cash interest accruing in the quarter at the run rate (204.7 a year, DERIVED from the coupons)

SHARES_30SEP = 309.112          # outstanding 30 Sep 2026 [Q3-26 note 21]
SHARES = 309.657                # + 326 667 + 218 180 treasury shares issued for options/RSUs in October [Q3-26 note 22] -> 309 656 941
FY26 = dict(rev=G9["rev"] + Q4E["rev"], dr=G9["dr"] + Q4E["dr"], bb=G9["bb"] + Q4E["bb"], mg=G9["mg"] + Q4E["mg"], opex=G9["opex"] + Q4E["opex"],
            ga=G9["ga"] + Q4E["ga"], gain=G9["gain"] + Q4E["gain"], ebitda=G9["ebitda"] + Q4E["ebitda"], da=G9["da"] + Q4E["da"],
            special=Q4E["special"], netfin=G9["netfin"] + Q4E["netfin"], tax=G9["tax"] + Q4E["tax"],
            capex=G9["capex"] + Q4E["capex"] - 150.0 + P5["book"])   # 9M cash capex + Q4E + the USD 150m Noble seller's credit (non-cash) - Prospector 5 leaving at book
FY26 = {k: round(v, 1) for k, v in FY26.items()}
FY26["ebit_adj"] = round(FY26["ebitda"] + FY26["da"], 1)
FY26["net"] = round(FY26["ebit_adj"] + FY26["special"] + FY26["netfin"] + FY26["tax"], 1)
FY26["net_ex_oneoffs"] = round(FY26["net"] - FY26["special"] + 176.3 - 6.0, 1)    # excl. the extinguishment loss (Q2), the non-operating 6.0 (Q2) and Prospector 5 (Q4E)
FY26["rigs"] = round((sum(QTR[q]["rigs"] for q in QTR) + Q4E["rigs"]) / 4, 2)

# ---- balance sheet 30 Sep 2026 [Q3-26 p F-5] and the bridge to the valuation (lesson from the earlier reviews: roll from the reported balance sheet)
BS_Q3 = dict(cash=202.6, restricted=0.9, trade_rec=222.3, prepaid=15.1, deferred_costs=20.7, accrued_rev=113.7, accrued_int_rp=0.7, other_ca=29.2,
             rigs=3005.4, ppe=1.5, loans_rp=36.2, other_nca=59.5, total_assets=3707.8, trade_pay=63.9, due_to_rp=1.0, accrued_exp=83.0,
             accrued_interest=68.3, debt_c=50.0, deferred_rev=28.4, other_cl=43.1, debt_nc=2442.9, other_ncl=1.5, equity=925.7,
             principal=2534.4)
NWC_Q3 = round(BS_Q3["trade_rec"] + BS_Q3["accrued_rev"] + BS_Q3["prepaid"] + BS_Q3["deferred_costs"] + BS_Q3["accrued_int_rp"] + BS_Q3["other_ca"]
               - BS_Q3["trade_pay"] - BS_Q3["due_to_rp"] - BS_Q3["accrued_exp"], 1)          # 253.8 on the workbook's definition
NWC25 = round(HIST["rec"][-1] + HIST["oca"][-1] - HIST["pay"][-1] - HIST["ocl"][-1], 1)         # 277.9

# ================================================================================================================
# The fleet – 28 wholly owned rigs, Fleet Status Report 18 Nov 2026 [FSR pp 2-4]
# ================================================================================================================
# rig, design, built, region, status/customer, firm 2027 / 2028 days (DERIVED from the FSR at month granularity: a contract runs from the 1st
# of its start month to the last day of its end month; options excluded), kind ('op' operated / 'bb' bareboat), firm end (year + fraction),
# EST rate on the firm days (USD k/day) and the evidence for it. 2029+ firm days only for the long contracts.
FLEET = [
    ("Arabia I", "KFELS B Class", 2020, "Americas", "Petrobras (charter) to Apr 2029", 365, 366, "bb", 2029.33, None, "bareboat"),
    ("Arabia II", "KFELS B Class", 2019, "MENA", "Bunduq (UAE) to Jan 2027", 31, 0, "op", 2027.08, 125, "2026 YTD added-backlog average 128 [Q3-26P]"),
    ("Arabia III", "KFELS Super A (HD/HE)", 2013, "MENA", "Saudi Aramco to Sep 2028", 365, 274, "op", 2028.75, 150, "contracted in the 2023 market: 2023 commitments averaged ~161.5 [Q3-23 release]"),
    ("Bestla", "Gusto CJ50 (HD/HE)", 2008, "Europe", "Eni (Netherlands) Dec 2026-Sep 2027", 273, 0, "op", 2027.75, 125, "North Sea benign fixtures 115-125 (Valaris FSR 2 Nov 2026)"),
    ("Forseti", "F&G JU-3000N (HD/HE)", 2013, "MENA", "Noble bareboat to Dec 2026, then open", 0, 0, "op", 2027.0, None, "open from Jan 2027"),
    ("Galar", "PPL Pacific Class 400", 2017, "Americas", "Pemex-side bareboat to May 2030", 365, 366, "bb", 2030.42, None, "bareboat"),
    ("Gerd", "PPL Pacific Class 400", 2018, "West Africa", "Foxtrot (Ivory Coast) to Mar 2027", 90, 0, "op", 2027.25, 150, "West Africa 'typically 140-160' [CALL]"),
    ("Gersemi", "PPL Pacific Class 400", 2018, "Americas", "Pemex-side bareboat to May 2030", 365, 366, "bb", 2030.42, None, "bareboat"),
    ("Grid", "PPL Pacific Class 400", 2018, "West Africa", "Halliburton (Angola) to Dec 2026, then open", 0, 0, "op", 2027.0, None, "open from Jan 2027"),
    ("Gunnlod", "PPL Pacific Class 400", 2018, "SE Asia", "PVEP-NCS (Vietnam) to Apr 2027", 120, 0, "op", 2027.33, 120, "SE Asia 'competitive pricing pressure' [CALL]: below the 128 average"),
    ("Hild", "KFELS Super B", 2020, "West Africa", "Binding LOA (Nigeria) Feb 2027-Feb 2028", 334, 59, "op", 2028.16, 150, "West Africa 140-160 [CALL]; + mobilisation fee 7-10 [CALL]"),
    ("Idun", "KFELS Super B Bigfoot", 2013, "SE Asia", "PVEP-HCM (Vietnam) to Mar 2027", 90, 0, "op", 2027.25, 120, "SE Asia, below the 128 average"),
    ("Joro", "Gusto CJ50 (HD/HE)", 2008, "Europe", "Undisclosed (UK) to Jan 2027", 31, 0, "op", 2027.08, 125, "North Sea 115-125 (Valaris FSR 2 Nov 2026)"),
    ("Mist", "KFELS Super B Bigfoot", 2013, "SE Asia", "Sarawak Shell to Dec 2026, then open", 0, 0, "op", 2027.0, None, "open from Jan 2027"),
    ("Natt", "PPL Pacific Class 400", 2018, "West Africa", "SNEPCO (Nigeria) to Aug 2027", 243, 0, "op", 2027.67, 150, "West Africa 140-160 [CALL]"),
    ("Njord", "PPL Pacific Class 400", 2019, "Americas", "Pemex-side bareboat to Apr 2028", 365, 121, "bb", 2028.33, None, "bareboat"),
    ("Norve", "PPL Pacific Class 400", 2011, "West Africa", "Eni (Congo) Dec 2026-Aug 2027", 243, 0, "op", 2027.67, 145, "West Africa, oldest rig in the fleet (2011)"),
    ("Odin", "KFELS Super B Bigfoot", 2013, "Americas", "Undisclosed (US Gulf) to Feb 2027; Cantium Apr-Jul 2027", 181, 0, "op", 2027.58, 125, "2026 YTD average 128"),
    ("Prospector 1", "F&G JU2000E (HD/HE)", 2013, "Europe", "ONE-Dyas (Netherlands) to May 2027", 151, 0, "op", 2027.42, 125, "North Sea 115-125"),
    ("Ran", "KFELS Super A (HD/HE)", 2013, "Americas", "Eni (Mexico) to Dec 2027 – drilling, then drilling or accommodation", 365, 0, "op", 2028.0, 125, "accommodation work prices below drilling"),
    ("Saga", "KFELS Super B Bigfoot", 2018, "SE Asia", "Brunei Shell to Apr 2027", 120, 0, "op", 2027.33, 125, "long-standing Shell contract (from Nov 2022)"),
    ("Sif", "F&G JU-3000N (HD/HE)", 2013, "Americas", "Petronas (Suriname) to Jan 2027", 31, 0, "op", 2027.08, 125, "2026 YTD average 128"),
    ("Skald", "KFELS Super B Bigfoot", 2018, "SE Asia", "Vestigo (Malaysia) to Jan 2027", 31, 0, "op", 2027.08, 120, "SE Asia, below the 128 average"),
    ("Thor", "KFELS Super B Bigfoot", 2019, "SE Asia", "PVEP-Cuulong; undisclosed Dec 2026-May 2027", 151, 0, "op", 2027.42, 120, "SE Asia, below the 128 average"),
    ("Vali", "KFELS Super B Bigfoot", 2024, "MENA", "Mellitah (Libya) to Sep 2027", 273, 0, "op", 2027.75, 145, "2024 newbuild; North Africa"),
    ("Freyja", "F&G JU-3000N (HD/HE)", 2014, "SE Asia", "Warm stacked (Singapore)", 0, 0, "op", 2027.0, None, "idle"),
    ("Groa", "PPL Pacific Class 400", 2018, "MENA", "Warm stacked (UAE)", 0, 0, "op", 2027.0, None, "idle; 'stranded' in the Gulf [CALL]"),
    ("Var", "KFELS Super B Bigfoot", 2024, "SE Asia", "Warm stacked (Singapore)", 0, 0, "op", 2027.0, None, "idle"),
]
N_RIGS = len(FLEET)
assert N_RIGS == 28
FIRM27 = sum(r[5] for r in FLEET)               # 4 583 days (44.8 % of 10 220)
FIRM28 = sum(r[6] for r in FLEET)               # 1 553 days (15.2 % of 10 248)
COVERAGE_COMPANY = {2026: 0.79, 2027: 0.52}     # incl. priced options [Q3-26R p1; Q3-26P slide 7]
COVERAGE_RATE = {2026: 133.0, 2027: 137.0}      # USD k/day: 2026 [Q3-26P slide 4]; 2027 "approximately $137,000 a day" [CALL] (dayrate-equivalent, incl. bareboat)
ADDED_2026 = dict(n=30, days=6300, usd=810.0, rate=128.0)   # 2026 YTD contract commitments [Q3-26R p1; Q3-26P slide 6]


def _firm_days(rig, y):
    """Firm days of a rig in year y (2027-2028 from the FSR count; later years from the contract end for the long contracts)."""
    if y == 2027:
        return rig[5]
    if y == 2028:
        return rig[6]
    end = rig[8]
    if end <= y:
        return 0
    return round(min(1.0, end - y) * DAYS[y])


# ================================================================================================================
# Scenarios – stories with explicit drivers (2027E onwards; 2026E is the same in every scenario)
# ================================================================================================================
# ---- Opex per operated working rig-day: reconciliation from the filings (review 1, F3). Rig operating and maintenance expenses contain the
# reimbursable expenses, credit-loss provisions, the amortisation of deferred mobilisation/contract-preparation costs, the cost of the management
# contracts, idle rigs and bareboat owner costs. Day rates (Dayrate Equivalent Backlog) include mobilisation fees [Q3-26R p1 fn 2], so the cost
# basis keeps the amortised mobilisation costs. Operated working days = average operating rigs (incl. bareboat rigs) x days - bareboat days
# (bareboat revenue / 65.9k); idle days = 29 rigs x days - operating rig-days, at 30k; bareboat days at 3k; management costs 85 % of the
# management revenue (EST). Sources: quarterly releases; Q3-26 interim report cash flow (amortisation of deferred costs 9M 37.5, Q3 15.4; Q1 and
# Q2 from the Q1 and H1 reports) and note 5 (credit-loss provisions 8.4 / 11.5 / 0.7); Q2-26 release ("the Odin ... incurred $22.5 million of
# costs during the quarter, an increase of $11.1 million").
OPEX_RECON = {  # quarter: rig opex, reimbursable expenses, credit losses, amortised mobilisation costs, management revenue, bareboat revenue,
                #          average operating rigs, days, one-off (Odin preparation, the Q2 increase the company names)
    "Q1 2026": dict(opex=144.7, reimb=11.8, credit=8.4, amort=10.4, mgmt=10.9, bb=26.6, rigs=22.4, days=90, oneoff=0.0),
    "Q2 2026": dict(opex=175.1, reimb=10.1, credit=11.5, amort=11.7, mgmt=11.7, bb=32.9, rigs=21.2, days=91, oneoff=11.1),
    "Q3 2026": dict(opex=170.5, reimb=10.1, credit=0.7, amort=15.4, mgmt=9.9, bb=36.4, rigs=22.9, days=92, oneoff=0.0),
}


def _opex_recon():
    out, tot = {}, dict(cost=0.0, cost_ex=0.0, cost_noam=0.0, work=0.0)
    for q, x in OPEX_RECON.items():
        bb_days = x["bb"] / 0.0659
        op_days = x["rigs"] * x["days"]
        work = op_days - bb_days
        idle = 29 * x["days"] - op_days
        cost = x["opex"] - x["reimb"] - x["credit"] - 0.85 * x["mgmt"] - idle * 0.030 - bb_days * 0.003
        out[q] = dict(work=work, idle=idle, bb_days=bb_days, cost=cost, per_day=cost / work * 1000, per_day_ex=(cost - x["oneoff"]) / work * 1000,
                      per_day_noam=(cost - x["amort"]) / work * 1000)
        tot["cost"] += cost
        tot["cost_ex"] += cost - x["oneoff"]
        tot["cost_noam"] += cost - x["amort"] - x["oneoff"]
        tot["work"] += work
    out["9M 2026"] = dict(work=tot["work"], cost=tot["cost"], per_day=tot["cost"] / tot["work"] * 1000, per_day_ex=tot["cost_ex"] / tot["work"] * 1000,
                          per_day_noam=tot["cost_noam"] / tot["work"] * 1000)
    return out


OPEX = _opex_recon()
OPEX_BASE = round(OPEX["9M 2026"]["per_day_ex"], 1)     # 73.7: 9M 2026 incl. amortised mobilisation, excl. the Odin preparation increase (DERIVED/EST)
# Management guides "$55,000 to $60,000 per day for every operating rig" going forward [CALL]; the transcript does not say whether amortised
# mobilisation, shore base or idle-rig costs are inside, so it is not used as the base (a question for IR). 2025 on the same method: ~62k.

# u_open: share of a rig's open (uncontracted) days that is worked; deck: day rate on newly contracted open days (USD k); opex: rig opex per
# operated working day (USD k, 2027, then inflation); idle: cost of a rig without work (USD k/day: 30 for the first six months of a year without
# work, 15 after – the CFO's "short-term stacking 25-35k, longer-term ~15k" [CALL]). Year index 0 = 2027.
# The distribution (review 1, F1/F6): the bear and the bull are symmetric around the base on the levers – open-day rates -10 % / +10 % from 2028,
# open-day utilisation -5pp / +5pp from 2028 (2027: -2pp / +10pp, the bull's +10pp being the Aramco awards and Nigeria), opex +2 % / -2 % – and each
# adds its own events (bear: the Arabia III suspension, Mexico receivables; bull: two Aramco awards). 25/50/25 therefore stands for a symmetric
# day-rate distribution of roughly ±10 % around 140k in 2029; the probability-weighted value exceeds the base because a 7x-levered equity is convex.
SCN = {
    "base": dict(
        # 2027: the open-day utilisation is solved below so the build equals the company's guidance ("2027 broadly in line with 2026") – the
        # contract evidence (the 2026 YTD pace, ~45 %) points higher; the effect on the value is small. 2028: 80 % (the 2025 rig utilisation),
        # 85 % from 2029 (the 2023-2025 average was 88 %). Deck: 128 = Borr's 2026 YTD average on added backlog [Q3-26R]; the marginal averages
        # rose through the year (117 -> 127 -> 138k between the Q4-25, Q1, Q2 and Q3 reports, DERIVED from the YTD totals), so 128 is the trailing
        # average, not the leading edge; 133 in 2028 ("gradual tightening on a thin order book"); 140 in 2029 (below the 145-149 of the 2025
        # coverage); inflation after.
        u_open=[0.45, 0.80, 0.85, 0.85, 0.85, 0.85, 0.85],
        deck=[128.0, 133.0, 140.0, 142.8, 145.7, 148.6, 151.5],
        opex=OPEX_BASE, opex_g=0.030, idle=30.0,
        aramco=[("Groa", 2027.75, 2030.75, 145.0)],   # one rig in the Saudi tender (nine rigs, postponed in 2026) from Q4 2027 at 145 for three years (EST)
        capex=[100.0, 75.0, 66.0, 67.3, 68.7, 70.0, 71.4],   # 2027: ~90 guided (SPS, CALL) + ~10 reactivation, which the guidance excludes
        nwc_extra=[0.0] * 7, arabia3_suspended=None, equity_raise=None, bb_rate=1.0,
    ),
}
SCN["bull"] = dict(
    # The open tenders are awarded (Aramco two rigs from Q3 2027), Nigeria and SE Asia absorb the rest, leading-edge rates rise ~10 % above the base
    u_open=[None, 0.85, 0.90, 0.90, 0.90, 0.90, 0.90],         # 2027 = base + 10pp (set after the base is solved)
    deck=[135.0] + [round(x * 1.10, 1) for x in SCN["base"]["deck"][1:]],
    opex=round(OPEX_BASE * 0.98, 1), opex_g=0.030, idle=30.0,
    aramco=[("Groa", 2027.5, 2030.5, 150.0), ("Arabia II", 2027.5, 2030.5, 150.0)],
    capex=[110.0, 80.0, 68.0, 69.4, 70.7, 72.1, 73.6],
    nwc_extra=[0.0] * 7, arabia3_suspended=None, equity_raise=None, bb_rate=1.0,
)
SCN["bear"] = dict(
    # The Middle East stays disrupted (Arabia III suspended from Jul 2027 to the end of its contract, Sep 2028, at zero rate), Mexico pays slowly
    # (receivables +USD 60m in 2027-28, collected in 2029), open days recontract ~10 % below the base or stay idle; interest cover reaches the
    # relaxed 1.2x on the (undrawn) RCF and the company raises USD 200m of equity at the bear's own value (see BEAR_RAISE)
    u_open=[None, 0.75, 0.80, 0.80, 0.80, 0.80, 0.80],         # 2027 = base - 2pp (set after the base is solved)
    deck=[120.0] + [round(x * 0.90, 1) for x in SCN["base"]["deck"][1:]],
    opex=round(OPEX_BASE * 1.02, 1), opex_g=0.030, idle=30.0,
    aramco=[],
    capex=[85.0, 66.0, 64.0, 65.3, 66.6, 67.9, 69.3],
    nwc_extra=[60.0, 60.0, 0.0, 0.0, 0.0, 0.0, 0.0], arabia3_suspended=(2027.5, 2028.75), equity_raise=dict(year=2027, usd=200.0, discount=0.15, fees=0.03),
    bb_rate=0.95,
)
IDLE_LONG = (182, 15.0)   # idle days beyond 182 in a rig-year cost 15k/day (longer-term stacking, CALL), EST
BB_RATE = 65.9        # USD k per bareboat rig-day: Q3 2026 bareboat revenue 36.4 / (six rigs on bareboat x 92 days) – DERIVED; the split by rig is not disclosed
BB_COST = 3.0         # owner's cost per bareboat rig-day (insurance, oversight), EST – the charterer operates and pays the rig
REIMB = (0.075, 0.62)  # reimbursable revenue 7.5 % of dayrate revenue (Q3 2026: 16.4 / 216.8 = 7.6 %; 2025: 8.4 %), cost 62 % of it (Q3 2026: 10.1 / 16.4)
MGMT = (40.0, 0.020, 0.85)   # management contract revenue 2027 (Q3 2026 9.9 a quarter), growth, cost share (EST: services to the JV rigs near cost)
GA = (55.0, 0.030)    # G&A 2027 (9M 2026 41.3 -> 55 a year) and growth
HILD_MOB = 8.5        # Hild mobilisation fee "7-10 million" [CALL], recognised in 2027 (EST)
TAX_REV = 0.042       # tax 4.2 % of revenue (2025: 40.9 / 1 020.8 = 4.0 %; 9M 2026: 32.9 / 742.4 = 4.4 %): deemed-profit and withholding regimes, EST
DA27 = 172.0          # depreciation 2027E: Q3 2026 43.7 x 4 less Prospector 5; then +1.5 % a year with SPS capitalisation (EST)
LIFE = 35             # economic life in the run-off (EST): between Borr's 30-year book life [20F25 note 2 p F-14] and the global fleet, where 29 % of
                      # the 494 jack-ups were older than 40 at YE2025 [Valaris 10-K 2025 p 55] – older rigs work, at lower rates. 30 and 40 are what-ifs
NEWBUILD = 159.9      # the delivery instalment Borr paid per rig for Vali and Var (Seatrium, Aug/Nov 2024) incl. a 12.5 acceleration fee [20F24] –
                      # earlier instalments under the inherited contracts came on top, so a floor for the newbuild price and for replacement cost, not a quote
INFL = 0.02


def _yearfrac_overlap(a0, a1, y):
    """Days of year y inside the interval [a0, a1) given as fractional years."""
    lo, hi = max(a0, y), min(a1, y + 1)
    return max(0.0, hi - lo) * DAYS[y]


def _cost_index(p, i):
    """Rig cost index (2027 = 1): opex_g in 2028 (the inflationary pressure the company reports [Q3-26R risks]), then INFL – the same 2 % as the
    day rates, so the long run carries no real margin erosion or expansion that we cannot evidence."""
    return (1 + p["opex_g"]) ** min(i, 1) * (1 + INFL) ** max(0, i - 1)


def _rig_year(rig, y, p, i):
    """One rig in one forecast year (i = 0 for 2027): working/bareboat/idle days and revenue/opex (USD m)."""
    name, kind = rig[0], rig[7]
    D = DAYS[y]
    firm = _firm_days(rig, y)
    extra_firm, extra_rev = 0.0, 0.0
    for rn, a0, a1, rate in p["aramco"]:
        if rn == name:
            d = _yearfrac_overlap(a0, a1, y)
            extra_firm += d
            extra_rev += d * rate * (1 + INFL) ** max(0, i - 1) / 1000
    susp = 0.0
    if p["arabia3_suspended"] and name == "Arabia III":
        susp = _yearfrac_overlap(*p["arabia3_suspended"], y)
    infl_c = _cost_index(p, i)
    open_days = max(0.0, D - firm - extra_firm)
    if kind == "bb" and firm > 0:
        bb_days = firm
        op_firm = 0.0
    else:
        bb_days = 0.0
        op_firm = max(0.0, firm - susp)
    work_open = open_days * p["u_open"][i]
    rate_firm = (rig[9] or 0.0)
    rev_dr = (op_firm * rate_firm + work_open * p["deck"][i]) / 1000 + extra_rev
    if name == "Hild" and y == 2027:
        rev_dr += HILD_MOB
    rev_bb = bb_days * BB_RATE * p["bb_rate"] / 1000
    work = op_firm + work_open + extra_firm
    idle = D - work - bb_days
    idle_cost = min(idle, IDLE_LONG[0]) * p["idle"] + max(0.0, idle - IDLE_LONG[0]) * IDLE_LONG[1]
    opex = (work * p["opex"] * infl_c + idle_cost * infl_c + bb_days * BB_COST * infl_c) / 1000
    return dict(rig=name, firm=op_firm + extra_firm, bb=bb_days, open_work=work_open, work=work, idle=idle, rev_dr=rev_dr, rev_bb=rev_bb, opex=opex,
                rate_firm=rate_firm)


def _build(name="base"):
    """Rig-by-rig build 2027E-2033E on top of 2026E = 9M + Q4E. Returns per-year lines (USD m) and the rig table."""
    p = SCN[name]
    out = {k: [] for k in ("rev", "rev_dr", "rev_bb", "rev_mg", "reimb", "opex", "ga", "ebitda", "da", "ebit_adj", "special", "tax", "capex",
                           "work", "bb_days", "idle", "op_days", "avail", "fleet_util", "avg_rate", "nwc_extra")}
    # ---- 2026E
    out["rev"].append(FY26["rev"]); out["rev_dr"].append(FY26["dr"]); out["rev_bb"].append(FY26["bb"]); out["rev_mg"].append(FY26["mg"])
    out["reimb"].append(None); out["opex"].append(FY26["opex"] + FY26["gain"]); out["ga"].append(FY26["ga"]); out["ebitda"].append(FY26["ebitda"])
    out["da"].append(FY26["da"]); out["ebit_adj"].append(FY26["ebit_adj"]); out["special"].append(FY26["special"]); out["tax"].append(FY26["tax"])
    out["capex"].append(FY26["capex"]); out["work"].append(None); out["bb_days"].append(None); out["idle"].append(None)
    out["op_days"].append(round(FY26["rigs"] * DAYS[2026])); out["avail"].append(None); out["fleet_util"].append(None); out["avg_rate"].append(None)
    out["nwc_extra"].append(0.0)
    rigs = {}
    da = DA27
    for i, y in enumerate(FY[1:]):
        rows = [_rig_year(r, y, p, i) for r in FLEET]
        rigs[y] = rows
        rev_dr = sum(x["rev_dr"] for x in rows)
        rev_bb = sum(x["rev_bb"] for x in rows)
        reimb = REIMB[0] * rev_dr
        rev_mg = MGMT[0] * (1 + MGMT[1]) ** i
        rev = rev_dr + reimb + rev_bb + rev_mg
        opex = -(sum(x["opex"] for x in rows) + reimb * REIMB[1] + rev_mg * MGMT[2])
        ga = -GA[0] * (1 + GA[1]) ** i
        ebitda = rev + opex + ga
        if i:
            da *= 1.015
        work = sum(x["work"] for x in rows)
        bbd = sum(x["bb"] for x in rows)
        out["rev"].append(rev); out["rev_dr"].append(rev_dr + reimb); out["rev_bb"].append(rev_bb); out["rev_mg"].append(rev_mg); out["reimb"].append(reimb)
        out["opex"].append(opex); out["ga"].append(ga); out["ebitda"].append(ebitda); out["da"].append(-da); out["ebit_adj"].append(ebitda - da)
        out["special"].append(0.0); out["tax"].append(-TAX_REV * rev); out["capex"].append(-p["capex"][i])
        out["work"].append(work); out["bb_days"].append(bbd); out["idle"].append(sum(x["idle"] for x in rows)); out["op_days"].append(work + bbd)
        out["avail"].append(N_RIGS * DAYS[y]); out["fleet_util"].append((work + bbd) / (N_RIGS * DAYS[y]))
        out["avg_rate"].append((rev_dr * 1000 - (HILD_MOB * 1000 if y == 2027 else 0)) / work if work else None)
        out["nwc_extra"].append(p["nwc_extra"][i])
    out["rigs"] = rigs
    out["name"] = name
    return out


def _check_guidance(b=None):
    """2027E Adjusted EBITDA of the build against the company's 'broadly in line with 2026' (2026E = 9M + Q4E = 290.1)."""
    b = b or _build("base")
    return dict(build_2027=b["ebitda"][1], guided_2026=FY26["ebitda"], gap=b["ebitda"][1] - FY26["ebitda"])




# The build at the evidence-based 45 % of open days lands ABOVE the guidance (2027E Adjusted EBITDA ~311 vs "broadly in line with 2026" = 290):
# the company sees its own book and pipeline, we do not, so the base case takes the more conservative number – the open-day utilisation for
# 2027 is solved so the build equals the guidance. The contracts do not say otherwise: the 52 % coverage includes priced options.
GUIDE = dict(u_evidence=SCN["base"]["u_open"][0], ebitda_evidence=_build("base")["ebitda"][1])


def _solve_u27(target=FY26["ebitda"]):
    lo, hi = 0.0, 1.0
    base = SCN["base"]["u_open"]
    for _ in range(50):
        mid = (lo + hi) / 2
        base[0] = mid
        v = _build("base")["ebitda"][1]
        lo, hi = (mid, hi) if v < target else (lo, mid)
    base[0] = round((lo + hi) / 2, 4)
    return base[0]


GUIDE["u_base"] = _solve_u27()
GUIDE["ebitda_base"] = _build("base")["ebitda"][1]
SCN["bull"]["u_open"][0] = round(GUIDE["u_base"] + 0.10, 4)     # the scenarios are set around the solved base (review 1, F6.1)
SCN["bear"]["u_open"][0] = round(GUIDE["u_base"] - 0.02, 4)
SCN["base"]["u_open_evidence"] = GUIDE["u_evidence"]

# ================================================================================================================
# Capital structure – instrument by instrument from 30 Sep 2026 [Q3-26 note 17 pp F-18-F-20; 6-Ks Apr-Jun 2026]
# ================================================================================================================
DEBT = dict(
    n32=dict(p=1100.0, c=0.0875, amort=27.5, label="Senior secured notes 2032 (8.75 %)"),     # 5 % of original a year, semi-annual from Jul 2027 at 102.5 %
    n34=dict(p=935.0, c=0.0900, amort=23.375, label="Senior secured notes 2034 (9.00 %)"),
    cb33=dict(p=300.0, c=0.035, conv=8.00, shares=37.5, label="Convertible notes 2033 (3.50 %, conversion ~USD 8.00)"),
    cb28=dict(p=44.2, c=0.050, conv=6.9376, shares=6.371, label="Convertible bonds 2028 (5.00 %, conversion USD 6.94)"),
    sc=dict(p=155.2, c=0.075, label="Noble seller's credit 2032 (7.5 %, PIK to Jul 2027, steps to 15 % from Feb 2031)"),
    rcf=dict(commit=250.0, margin=0.030, label="Super senior RCF (USD 250m, undrawn)"),
)
# EST: the step-ups of the seller's credit are 'predetermined' but only the 15 % end point (from Feb 2031) is disclosed; interpolated from 2028
SC_RATE = {2026: 0.075, 2027: 0.075, 2028: 0.094, 2029: 0.1125, 2030: 0.131, 2031: 0.15, 2032: 0.15, 2033: 0.15}
# Jan 2032: the rest of the 2032 notes (852.5) and the seller's credit are refinanced at the 2032 coupon; May 2033: the 2033 converts (out of the
# money at our prices) are refinanced into secured debt at the same coupon (EST). The what-if 'refinancing +1pp' raises this coupon.
REFI = dict(coupon=0.0875)
NONCASH_INT = 19.0      # amortisation of fees and discounts inside interest expense: Q3 2026 56.0 reported vs 51.2 cash run-rate ~ 4.8 a quarter (DERIVED)
FEES = 8.0              # RCF commitment fee (~35 % of the 3.00 % margin on 250), guarantees, bank charges (2025 other financial items -8.8), EST
CASH_YIELD = 0.030      # interest on cash (3-month bill 4.35 % on 27 Nov 2026 [UST]; Borr earned 3.7 on ~220 of average cash in 2025), EST
MIN_CASH = 100.0        # operating cash floor before the RCF is drawn (EST; the covenant minimum liquidity is 30 incl. the undrawn RCF)
COV = dict(icr_relief=1.2, icr=1.5, lev_relief=8.0, lev_2027=7.0, lev_2028=6.0, equity_ratio=0.20, liquidity=30.0, spring=0.40, relief_to=2028.25)
OTHER_LIAB = round(BS_Q3["total_assets"] - BS_Q3["equity"] - BS_Q3["debt_c"] - BS_Q3["debt_nc"], 1)   # 289.2 non-debt liabilities at 30 Sep 2026
UNAMORT_FEES = round(BS_Q3["principal"] - BS_Q3["debt_c"] - BS_Q3["debt_nc"], 1)                     # 41.5 fees/discounts net at 30 Sep 2026
PRICE_USD = 4.17        # NYSE close 27 Nov 2026 [YF]


def _nwc_pct():
    return NWC_Q3 / FY26["rev"]          # 25.4 %: the 30 Sep 2026 working capital on the 2026E revenue, held (EST)


def _debt(b, name="base", refi_add=0.0, insurance=None, raise_=None):
    """Debt schedule, cash, interest, covenants and book equity 2026E-2033E (semi-annual coupons, annual totals).
    Starts from the reported 30 Sep 2026 position and rolls through Q4 2026E with every item shown."""
    p = SCN[name]
    ins = P5["expected"] if insurance is None else insurance
    er = p["equity_raise"] if raise_ is None else raise_
    pr = {k: DEBT[k]["p"] for k in ("n32", "n34", "cb33", "cb28", "sc")}
    pr["refi"] = 0.0
    rcf = 0.0
    nwc_ye = FY26["rev"] * _nwc_pct()
    q4_cf = Q4E["ebitda"] + Q4E["tax"] + Q4E["capex"] - (nwc_ye - NWC_Q3) + Q4E["cash_int"] + Q4E["ii"] + Q4E["of"]
    pr["sc"] += DEBT["sc"]["p"] * 0.075 / 4                             # PIK capitalised in Q4 (2.9)
    cash = BS_Q3["cash"] + BS_Q3["restricted"] + q4_cf
    accrued = BS_Q3["accrued_interest"] - Q4E["int_accrual"] + Q4E["cash_int"]     # 114.2 at YE2026: paid with the 15 Jan 2027 coupons
    eq = BS_Q3["equity"] + Q4E["net"]
    fees_left = UNAMORT_FEES - NONCASH_INT / 4
    shares = SHARES
    principal = sum(pr.values()) + rcf
    rows = [dict(year=2026, cash=cash, principal=principal, nd=principal - cash, rcf=rcf, equity=eq, q4_cf=q4_cf, accrued=accrued, shares=shares,
                 ebitda=b["ebitda"][0], cash_int=None, icr=None, lev=(principal - cash) / b["ebitda"][0], liquidity=cash + DEBT["rcf"]["commit"],
                 total_assets=eq + principal - fees_left + OTHER_LIAB, pr=dict(pr))]
    rows[0]["equity_ratio"] = eq / rows[0]["total_assets"]
    for i, y in enumerate(FY[1:], start=1):
        ebitda = b["ebitda"][i]
        cash_int, accr, amort, premium, repay = 0.0, 0.0, 0.0, 0.0, 0.0
        for h in (0, 1):
            t = y + 0.5 * h
            if y == 2032 and h == 0 and pr["n32"] > 0:  # maturity 15 Jan 2032: the rest of the 2032 notes and the seller's credit are refinanced
                pr["refi"] += pr["n32"] + pr["sc"]
                pr["n32"], pr["sc"] = 0.0, 0.0
            if y == 2033 and h == 0 and pr["cb33"] > 0:  # 1 May 2033
                pr["refi"] += pr["cb33"]
                pr["cb33"] = 0.0
            for k in ("n32", "n34"):
                cpn = pr[k] * DEBT[k]["c"] / 2
                accr += cpn
                cash_int += cpn
                if t >= 2027.5 and pr[k] > 0:          # amortisation on 15 Jan / 15 Jul from Jul 2027 at 102.5 %
                    a = min(pr[k], DEBT[k]["amort"])
                    pr[k] -= a
                    amort += a
                    premium += 0.025 * a
            accr += pr["cb33"] * DEBT["cb33"]["c"] / 2
            cash_int += pr["cb33"] * DEBT["cb33"]["c"] / 2
            if pr["cb28"] > 0:
                accr += pr["cb28"] * DEBT["cb28"]["c"] / 2
                cash_int += pr["cb28"] * DEBT["cb28"]["c"] / 2
                if y == 2028 and h == 0:                # Feb 2028 maturity, repaid in cash
                    repay += pr["cb28"]
                    pr["cb28"] = 0.0
            sc_int = pr["sc"] * SC_RATE[y] / 2
            accr += sc_int
            if t < 2027.5:
                pr["sc"] += sc_int                      # PIK for the first 18 months (to Jul 2027)
            else:
                cash_int += sc_int
            r_int = pr["refi"] * (REFI["coupon"] + refi_add) / 2
            accr += r_int
            cash_int += r_int
        rcf_int = rcf * (0.0435 + DEBT["rcf"]["margin"])
        accr += rcf_int
        cash_int += rcf_int
        ii = CASH_YIELD * cash
        tax = b["tax"][i]
        nwc_prev = b["rev"][i - 1] * _nwc_pct() + b["nwc_extra"][i - 1]
        nwc = b["rev"][i] * _nwc_pct() + b["nwc_extra"][i]
        dnwc = nwc - nwc_prev
        fcf = ebitda + tax + b["capex"][i] - dnwc                              # free cash flow before financing
        debt_service = -cash_int - premium - FEES - amort - repay + ii
        ins_y = ins if y == 2027 else 0.0
        raise_y, new_sh = 0.0, 0.0
        if er and y == er["year"]:
            new_sh = er["usd"] / er.get("price", PRICE_USD * (1 - er["discount"]))
            raise_y = er["usd"] * (1 - er["fees"])
        cash = cash + fcf + debt_service + ins_y + raise_y
        if cash < MIN_CASH:
            draw = min(DEBT["rcf"]["commit"] - rcf, MIN_CASH - cash)
            rcf += draw
            cash += draw
        elif rcf > 0:
            rep = min(rcf, cash - MIN_CASH)
            rcf -= rep
            cash -= rep
        shares += new_sh
        netfin = -(accr + NONCASH_INT + premium + FEES) + ii
        np_ = b["ebit_adj"][i] + b["special"][i] + netfin + tax
        eq = eq + np_ + raise_y
        fees_left = max(0.0, fees_left - NONCASH_INT)
        principal = sum(pr.values()) + rcf
        total_assets = eq + (principal - fees_left) + OTHER_LIAB
        icr = ebitda / cash_int if cash_int else None
        lev = (principal - cash) / ebitda if ebitda > 0 else None
        icr_min = COV["icr_relief"] if y + 1 <= COV["relief_to"] else COV["icr"]      # tested at the year end
        lev_max = COV["lev_relief"] if y + 1 <= COV["relief_to"] else COV["lev_2028"]
        rows.append(dict(year=y, ebitda=ebitda, tax=tax, capex=b["capex"][i], dnwc=dnwc, fcf=fcf, cash_int=cash_int, accr=accr, premium=premium, fees=FEES,
                         amort=amort, repay=repay, ii=ii, insurance=ins_y, equity_raise=raise_y, new_shares=new_sh, cash=cash, rcf=rcf, principal=principal,
                         nd=principal - cash, netfin=netfin, np=np_, equity=eq, total_assets=total_assets, equity_ratio=eq / total_assets,
                         liquidity=cash + DEBT["rcf"]["commit"] - rcf, icr=icr, icr_min=icr_min, lev=lev, lev_max=lev_max,
                         lev_tested=(rcf - cash) > COV["spring"] * DEBT["rcf"]["commit"], shares=shares,
                         fcf_after_debt=fcf + debt_service, pr=dict(pr)))
    return rows


def breakeven(name="base", y=2027):
    """Cash break-even average day rate on the operated working days of year y, at the scenario's utilisation (USD k/day). Three levels:
    covering opex, G&A, capex and tax; + cash interest; + amortisation (incl. the 2.5 % premium) – before the insurance and any equity."""
    b = _build(name)
    i = FY.index(y)
    d = _debt(b, name)[i]
    work = b["work"][i]
    other_rev = b["rev_bb"][i] + b["rev_mg"][i] * (1 - MGMT[2])           # bareboat revenue + management margin
    reimb_m = REIMB[0] * (1 - REIMB[1])                                    # margin on reimbursables per USD of dayrate revenue
    opex_ex = -b["opex"][i] - b["reimb"][i] * REIMB[1] - b["rev_mg"][i] * MGMT[2]
    fixed = opex_ex - b["ga"][i] - b["capex"][i] + d["dnwc"]               # rig opex (operating, idle, bareboat) + G&A + capex + working capital
    out = {}
    for lab, extra in (("ops", 0.0), ("interest", d["cash_int"] + FEES - d["ii"]), ("debt_service", d["cash_int"] + FEES - d["ii"] + d["amort"] + d["premium"] + d["repay"])):
        # rate x work x (1 + reimb_m) + other_rev - tax (4.2 % of revenue) = fixed + extra
        k = work * (1 + reimb_m) / 1000 - TAX_REV * work * (1 + REIMB[0]) / 1000
        rate = (fixed + extra - b["rev_bb"][i] * (1 - TAX_REV) - b["rev_mg"][i] * (1 - MGMT[2]) + TAX_REV * b["rev_mg"][i]) / k
        out[lab] = rate
    out.update(work=work, util=b["fleet_util"][i], fixed=fixed, other_rev=other_rev, cash_int=d["cash_int"], amort=d["amort"] + d["premium"] + d["repay"],
               avg_rate=b["avg_rate"][i], opex_day=SCN[name]["opex"] * _cost_index(SCN[name], i - 1))
    return out


# ================================================================================================================
# Market data, peers and the cost of capital
# ================================================================================================================
USDNOK = 9.7562         # 27 Nov 2026 [YF USDNOK=X]; memo only (the model and the report are in USD)
PRICE_OSLO = 40.42      # Oslo close 27 Nov 2026, NOK [YF BORR.OL]; 4.17 x 9.7562 = NOK 40.68 (different closing times)

# Peers [YF, 27-29 Nov 2026]: market cap and EV in USD m at Yahoo FX of 27 Nov 2026 (SAR 0.27529, HKD 0.12761, CNY 0.15006, NOK 0.1025).
# EV = market cap + total debt - cash, computed by us in the reporting currency of each company (Yahoo's own EV/EBITDA mixes currencies for
# COSL and Odfjell, which list in HKD/NOK and report in CNY/USD); EBITDA = Yahoo trailing twelve months. One basis for every peer: trailing
# EV/EBITDA. EV/EBIT and P/E are left blank (Borr is loss-making; trailing EBIT not on one basis). Raw beta: our own regression of weekly log
# returns on the home index, 25 Nov 2024 - 23 Nov 2026 (105 weeks; Saudi peers on the iShares MSCI Saudi Arabia ETF because Yahoo carries no
# TASI history), see BETAS. D/E = total debt / market cap. Tax = statutory rate of the country of incorporation/operation (EST).
PEERS = [  # name, country, mcap, ev, evs(3), evebitda(3), evebit(3), pe(3), ebit margin, growth, raw beta, D/E, tax
    ("Valaris", "BM/US", 5408, 6041, (2.83, None, None), (14.35, None, None), (None, None, None), (None, None, None), 0.115, -0.004, 1.185, 0.214, 0.15),
    ("ADES Holding", "SA", 5253, 10803, (4.48, None, None), (10.39, None, None), (None, None, None), (None, None, None), 0.244, 0.348, 1.007, 1.163, 0.20),
    ("Arabian Drilling", "SA", 2274, 2991, (3.37, None, None), (11.21, None, None), (None, None, None), (None, None, None), 0.022, -0.030, 0.994, 0.355, 0.20),
    ("COSL", "CN", 3982, 5119, (0.67, None, None), (2.98, None, None), (None, None, None), (None, None, None), 0.124, 0.035, 0.454, 0.567, 0.25),
    ("Noble", "UK/US", 6230, 7801, (2.78, None, None), (8.76, None, None), (None, None, None), (None, None, None), 0.115, -0.097, 1.206, 0.306, 0.25),
    ("Transocean", "CH/US", 5786, 10305, (2.56, None, None), (7.07, None, None), (None, None, None), (None, None, None), 0.217, -0.089, 1.382, 0.867, 0.15),
    ("Seadrill", "BM/US", 2595, 2871, (1.88, None, None), (6.39, None, None), (None, None, None), (None, None, None), 0.105, 0.148, 1.233, 0.293, 0.15),
    ("Odfjell Drilling", "BM/NO", 2517, 3419, (3.00, None, None), (6.45, None, None), (None, None, None), (None, None, None), 0.295, 0.181, 1.313, 0.376, 0.15),
]
PEER_GROUPS = {"Jack-up contractors": ["Valaris", "ADES Holding", "Arabian Drilling", "COSL"],
               "Offshore drillers (floaters, harsh environment)": ["Noble", "Transocean", "Seadrill", "Odfjell Drilling"]}
# Not in the table: ADNOC Drilling (no Yahoo history), Shelf Drilling (taken over by ADES, Dec 2025), Transocean-Valaris closes ~1 Dec 2026.
BETAS = [  # name, ticker, index, n weeks, raw beta, standard error
    ("Borr Drilling (NYSE)", "BORR", "S&P 500", 105, 1.245, 0.378), ("Borr Drilling (Oslo)", "BORR.OL", "OSEBX", 56, 0.752, 0.427),
    ("Valaris", "VAL", "S&P 500", 105, 1.185, 0.351), ("Noble", "NE", "S&P 500", 105, 1.206, 0.259), ("Transocean", "RIG", "S&P 500", 105, 1.382, 0.342),
    ("Seadrill", "SDRL", "S&P 500", 105, 1.233, 0.255), ("ADES Holding", "2382.SR", "MSCI Saudi (KSA ETF)", 105, 1.007, 0.180),
    ("Arabian Drilling", "2381.SR", "MSCI Saudi (KSA ETF)", 105, 0.994, 0.212), ("COSL", "2883.HK", "Hang Seng", 105, 0.454, 0.160),
    ("Odfjell Drilling", "ODL.OL", "OSEBX", 105, 1.313, 0.174),
]
WACC_INPUTS = dict(rf=0.0494, erp=0.050, size=0.0, specific=0.0, spread=0.03925, target_dv=0.40, blume=1, tax_shield=0,
                   rf_label="Risk-free rate (US 10-year Treasury, 27 Nov 2026)",
                   rf_note="U.S. Treasury par yield curve 27 Nov 2026: 4.94 % (3-month average of daily 10-year yields 27 Aug-27 Nov 2026: 5.02 %, 63 days)",
                   erp_note="House default 5.0 % (ANALYSE.md 1.2), applied to USD cash flows; 4.5 % and 5.5 % are what-ifs")
# rf: USD cash flows -> US 10-year Treasury on the valuation date [UST] (the 3-month average 5.02 % is a what-if). ERP 5.0 %: the house default
# (ANALYSE.md 1.2: PwC/FFN median; outside 4-6 % needs a reason) – no reason to deviate, and no USD-specific survey is used. Beta: median of the
# eight peers' Blume-adjusted (0.67 x raw + 0.33) betas unlevered at their own D/E and tax, relevered at the target D/V; Borr's own NYSE beta
# (1.245, SE 0.378, n = 105) is in BETAS beside it – too noisy to use alone. Size premium 0 %: equity USD 1.29bn = NOK 12.6bn at 9.7562, above the
# NOK 5bn line of the house table (as written). Specific premium 0 % in the base (review 1, F5): the realised counterparty and country risks
# (Pemex arrears, 20.6 of credit losses in 2026, Middle East suspensions) are in the bear cash flows and its 25 % weight – counting them again in
# the rate would count the same risk twice; 1.0 % is a what-if and a choice listed for Oscar. No debt tax shield (review 1, F4): Borr pays tax
# on revenue / deemed profit where its rigs work, so interest at group level shields no tax – Kd is not reduced and beta is relevered at t = 0
# (WACC_INPUTS['tax_shield'] = 0). Cost of debt 8.865 % = the coupons of the 2032/2034 notes weighted by principal, with debt deducted at face; on
# one basis with the market: the notes were carried at 93-94 % of par in Q3-26 note 20 (YTM ~11.1 % EST), and Kd at 11.1 % with debt at its
# fair value (2 368.8) gives about the same equity value (what-if). Target D/V 40 %: between the peers' median (~30 % at market) and today's 64 %
# – the notes amortise ~USD 100m a year, so the modelled path reaches ~40 % around 2030 at the current market value; today's leverage is not a target.
TAX_SHIELD_NOTE = "No debt tax shield: interest shields no tax (tax is ~4.2 % of revenue)."

COST_CAPITAL = dict(pers_fixsh=0.50, oth_fixsh=1.00, central=0.30, lev_t=3.0, bb_on=0, bb_g=0.05)
# Personnel costs are not disclosed (inside rig opex and G&A) – the personnel rows are zero. G&A is a fixed cost (oth_fixsh 100 %): it grows with
# the 'cpi' driver, which is solved from the G&A path of the build. No buybacks: the notes restrict restricted payments [20F25 p 73-74].
ENGINE = dict(rev_mode=1, ramp=(0.35, 0.75, 0.95), util_tol=0.15, tax_base="ebit", scen_from=1)
S2C = 10000.0           # growth capex through sales-to-capital is switched off (all capex is in mcapex from the build)
STUB = 34 / 365         # 27 Nov -> 31 Dec 2026, as the workbook computes it


def _wacc(term_tax=None, dv=None, specific=None, rf=None, erp=None):
    import statistics
    w = WACC_INPUTS
    t = (TERMINAL["tax"] if term_tax is None else term_tax) if w.get("tax_shield", 1) else 0.0     # no debt tax shield (review 1, F4)
    bu = statistics.median([(0.67 * pz[10] + 0.33) / (1 + (1 - pz[12]) * pz[11]) for pz in PEERS])
    dv = w["target_dv"] if dv is None else dv
    rf = w["rf"] if rf is None else rf
    bl = bu * (1 + (1 - t) * dv / (1 - dv))
    ke = rf + bl * (w["erp"] if erp is None else erp) + w["size"] + (w["specific"] if specific is None else specific)
    return (1 - dv) * ke + dv * (rf + w["spread"]) * (1 - t), ke, bu, bl


# ================================================================================================================
# Terminal value for a finite-life fleet. CHOICE: a finite-life run-off (each rig retires at LIFE years, no replacement) – the existing fleet's
# cash flows are what the equity owns; new rigs are bought only if they earn the WACC, so they add nothing (RONIC = WACC). In the workbook the
# run-off enters as the terminal NOPAT: g = 0, RONIC = WACC, and 2033E carries an economic depreciation (book D&A + the capital-recovery charge of a
# finite life) so that NOPAT(2033) / WACC = PV of the run-off. The 2033E free cash flow is unchanged (the tax driver is solved on the new EBIT).
# CROSS-CHECK: a going concern that replaces the fleet at the last newbuild price (Vali/Var 159.9, inflated 2 %) over LIFE years, g = 2 %,
# RONIC = WACC (in _replacement below) – and the day rate a newbuild needs to earn the WACC (newbuild parity).
# ================================================================================================================
def _runoff(b, wacc, life=LIFE, infl=INFL):
    i = len(FY) - 1
    per_rig = (b["ebitda"][i] + b["tax"][i] + b["capex"][i]) / N_RIGS      # 2033E cash flow per rig before working capital
    nwc_rig = (b["rev"][i] * _nwc_pct() + b["nwc_extra"][i]) / N_RIGS
    pv, flows = 0.0, []
    for k in range(1, 60):
        y = FY[-1] + k
        alive = sum(1 for r in FLEET if r[2] + life > y)
        died = sum(1 for r in FLEET if r[2] + life == y)
        if alive == 0 and died == 0:
            break
        cf = per_rig * alive * (1 + infl) ** k + nwc_rig * died * (1 + infl) ** k
        flows.append((y, alive, cf))
        pv += cf / (1 + wacc) ** k
    return pv, flows


def _replacement(b, wacc, g=0.02, life=LIFE):
    i = len(FY) - 1
    d_repl = N_RIGS * NEWBUILD * (1 + INFL) ** (FY[-1] - 2024) / life
    nopat = (b["ebitda"][i] + b["tax"][i] + b["capex"][i] - d_repl) * (1 + g)
    return nopat * (1 - g / wacc) / (wacc - g), d_repl


def newbuild_parity(wacc=None, util=0.85, year=2027):
    """Day rate at which a newbuild at the Vali/Var delivery instalment (inflated; a floor for the price) earns the WACC over LIFE years."""
    wacc = wacc or _wacc()[0]
    price = NEWBUILD * (1 + INFL) ** (year - 2024)
    crf = wacc / (1 - (1 + wacc) ** -LIFE)
    p = SCN["base"]
    ga_rig = GA[0] / N_RIGS
    maint = SCN["base"]["capex"][2] / N_RIGS
    days = 365 * util
    cost = days * p["opex"] / 1000 + (365 - days) * p["idle"] / 1000 + ga_rig + maint
    rev_needed = (price * crf + cost) / (1 - TAX_REV)
    return rev_needed / (days * (1 + REIMB[0] * (1 - REIMB[1]))) * 1000, price, crf


# ================================================================================================================
# From the build to the workbook drivers (segment mode), and the workbook replica in Python
# ================================================================================================================
NIBD25 = round(HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1], 1)     # 1 769.6 (carrying debt less cash incl. restricted)
OP_DAYS25 = SEG_VOL["A"][-1] * 1000


def _wb_path(b, rows, da, tax_rate):
    """The workbook's own FCFF, net debt (carrying basis, from YE2025) and P&L in Python (Model sections 2-4; no dividends, no buybacks)."""
    nwc_prev, nibd = NWC25, NIBD25
    out = {k: [] for k in ("fcff", "nibd", "netfin", "rate", "np", "nwc", "nopat", "ebit_adj")}
    for i in range(8):
        R = b["rev"][i]
        ebit_adj = b["ebitda"][i] - da[i]
        nopat = ebit_adj * (1 - tax_rate[i])
        nwc = R * _nwc_pct() + b["nwc_extra"][i]
        fcff = nopat + da[i] + b["capex"][i] - (nwc - nwc_prev)
        netfin = FY26["netfin"] if i == 0 else rows[i]["netfin"]
        rate = -netfin / nibd
        np_ = nopat + b["special"][i] + netfin
        nibd = nibd - (fcff + netfin + b["special"][i])
        for k, v in (("fcff", fcff), ("nibd", nibd), ("netfin", netfin), ("rate", rate), ("np", np_), ("nwc", nwc), ("nopat", nopat), ("ebit_adj", ebit_adj)):
            out[k].append(v)
        nwc_prev = nwc
    return out


def _pv(fcff, nopat_ty, wacc, g=0.0, ronic=None):
    ronic = ronic or wacc
    per = [STUB / 2] + [STUB + n - 1.5 for n in range(2, 9)]
    pv = sum(fcff[i] * (STUB if i == 0 else 1) / (1 + wacc) ** per[i] for i in range(8))
    tv = nopat_ty * (1 + g) * (1 - g / ronic) / (wacc - g)
    return pv, tv / (1 + wacc) ** per[-1], tv


def _calibrate(b, name="base", life=LIFE, tv_target=None, wacc=None):
    """Economic D&A for 2033E, the tax drivers and the WACC (fixed point: the terminal tax rate enters the WACC)."""
    da = [-x for x in b["da"]]
    tax_rate = [(-b["tax"][i]) / (b["ebitda"][i] - da[i]) for i in range(8)]
    t_term = tax_rate[-1]
    for _ in range(40):
        w = wacc or _wacc(t_term)[0]
        tv = tv_target if tv_target is not None else _runoff(b, w, life)[0]
        nopat_ty = w * tv                                  # g = 0, RONIC = WACC: TV = NOPAT / WACC
        ebit_ty = nopat_ty - b["tax"][-1]                  # tax is negative in the build
        da[-1] = b["ebitda"][-1] - ebit_ty
        tax_rate[-1] = -b["tax"][-1] / ebit_ty
        if abs(tax_rate[-1] - t_term) < 1e-10:
            break
        t_term = tax_rate[-1]
    return da, tax_rate, w, tv


TERMINAL = dict(tg=0.0, ronic=0.10, tax=0.15, exit=6.0)    # ronic and tax are set below from the calibration (RONIC = WACC; tax = 2033E rate)


def value(name="base", life=LIFE, wacc=None, tv_target=None, other_adj=None, shares=None, refi_add=0.0, insurance=None, raise_=None):
    """DCF of a scenario on the workbook's formulas (Python replica): EV, equity and value per diluted share."""
    b = _build(name)
    rows = _debt(b, name, refi_add=refi_add, insurance=insurance, raise_=raise_)
    da, tax_rate, w, tv = _calibrate(b, name, life, tv_target, wacc)
    wp = _wb_path(b, rows, da, tax_rate)
    pv, pvtv, tv_ = _pv(wp["fcff"], wp["nopat"][-1], w)
    oa = (_other_adj(wp["fcff"][0]) if other_adj is None else other_adj)
    if insurance is not None:
        oa += insurance - P5["expected"]
    er = SCN[name]["equity_raise"] if raise_ is None else raise_
    sh = (MARKET["shares"] + MARKET["dilutive"]) if shares is None else shares
    extra_cash, new_sh = 0.0, 0.0
    if er:                                                  # the bear raise: cash in (net of fees) and the new shares
        new_sh = er["usd"] / er.get("price", PRICE_USD * (1 - er["discount"]))
        extra_cash = er["usd"] * (1 - er["fees"])
    eq = pv + pvtv - (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["minority_q"] + MARKET["associates_q"] - MARKET["pension_q"] + oa + extra_cash
    return dict(b=b, rows=rows, da=da, tax=tax_rate, wacc=w, tv=tv, wp=wp, pv=pv, pvtv=pvtv, ev=pv + pvtv, eq=eq, ps=max(0.0, eq) / (sh + new_sh),
                ps_raw=eq / (sh + new_sh), shares=sh + new_sh, other_adj=oa)


# ---- EV bridge items after the 30 Sep 2026 balance sheet (lesson 9b: every item shown, no plug) ----
PERFOMEX_REC = 8.7      # receivable from CME for 51 % of Perfomex/Perfomex II, four quarterly instalments from 31 Mar 2028, 9 % interest [Q3-26 note 6]
BCV_LOANS = 36.2        # loans to BC Ventures (50 % JV, five ex-Fontis rigs; 40.9 lent less 4.7 of equity losses) [Q3-26 notes 6, 19]
PREMIUM_PV = 9.0        # PV of the 2.5 % premium on the 2027-2031 amortisations (2.5 % x ~458 = 11.4, discounted), a debt-like item (EST)


def _q4_bridge(fcff_2026_model):
    q4_fcff = Q4E["ebitda"] + Q4E["tax"] + Q4E["capex"] - (FY26["rev"] * _nwc_pct() - NWC_Q3)
    items = [("Q4 2026E free cash flow (EBITDA 78.9 - tax 11.0 - capex 20.0 - working capital 0)", q4_fcff),
             ("less the stub of the 2026E model FCFF that the DCF already values (34/365)", -STUB * fcff_2026_model),
             ("Q4 2026E interest income and other financial items", Q4E["ii"] + Q4E["of"]),
             ("Interest accrued at 30 Sep 2026 (paid with the 15 Jan 2027 coupons)", -BS_Q3["accrued_interest"]),
             ("Interest accruing in Q4 2026E (cash coupons at the run rate)", Q4E["int_accrual"]),
             ("Premium on the scheduled amortisations (2.5 %, PV)", -PREMIUM_PV),
             ("Prospector 5 hull claim at its expected value (EST: 90 % x (200 - 5) - 10)", P5["expected"])]
    return items


def _other_adj(fcff_2026_model):
    return round(sum(v for _, v in _q4_bridge(fcff_2026_model)), 1)


MARKET = dict(
    company="Borr Drilling Limited", ticker="BORR", exchange="NYSE and Oslo Børs", sector="Offshore drilling – modern shallow-water jack-ups",
    currency="USD", unit="USDm", team="[Case team name]",
    model_date=(2026, 11, 29), val_date=(2026, 11, 27), price_date=(2026, 11, 27), bs_date=(2026, 9, 30),
    share_price=PRICE_USD,            # NYSE close 27 Nov 2026 (half-day session) [YF]; Oslo NOK 40.42 at USD/NOK 9.7562 (memo)
    shares=SHARES,                    # m, 309 656 941 outstanding after the October issues [Q3-26 notes 21-22]
    dilutive=6.0,                     # RSUs 2.93m (2.66m at 30 Sep + 0.27m PDMR grant 18 Nov) + PSUs 3.05m in full [Q3-26 note 10; NW 686881]; options and
                                      # converts by the treasury / if-converted method at the target price: out of the money (see DILUTION)
    high52=6.61, low52=3.12,          # NYSE closes, 12 months to 27 Nov 2026 (18 May 2026 / 5 Nov 2026) [YF]
    consensus_tp=4.36,                # mean of 7 analysts (3.80-5.00), Yahoo Finance 27 Nov 2026; the company publishes no consensus
    debt_q=BS_Q3["principal"], cash_q=BS_Q3["cash"] + BS_Q3["restricted"], leases_q=0.0,   # principal 2 534.4 (carrying 2 492.9), cash 202.6 + restricted 0.9
    minority_q=0.0, pension_q=0.0,
    associates_q=round(BCV_LOANS + PERFOMEX_REC, 1),     # 44.9: loans to BC Ventures at book + the Perfomex receivable at face (9 % ~ WACC)
    other_adj=0.0,                    # set below: the bridge from 30 Sep 2026 (Q4 cash flow, accrued interest, the Prospector 5 claim)
    equity_issue_fc1=0.0,             # no share issue in 2026 (treasury shares for options/RSUs only)
    seg_a="Dayrate (operated rigs)", seg_b="Bareboat charters", seg_c="Management contracts", vol_unit="operating rig-days ('000)",
    loc_label="rigs owned", rpu_label="revenue per operating rig-day (USD '000)", px_decimals=2,
    peer_lease=0, peer_year=1,
    norm_tax=0.10, norm_tax_note="Historical NOPAT: tax ~4 % of revenue (deemed profit) ~ 10 % of mid-cycle EBIT, EST",
    fictional=False,
    data_note="Borr 20-F 2019-2025, 6-K interim reports and releases to Q3 2026, Fleet Status Report 18 Nov 2026; Yahoo Finance; U.S. Treasury; EIA – line by line in KILDER.md and borr_data.py",
    yahoo="BORR", index_yahoo="^GSPC", free_float="~61 % (EST)",
    beta_note="Raw betas: our regression of weekly log returns on the home index, 25 Nov 2024-23 Nov 2026 (Yahoo prices); adjusted = 0.67 x raw + 0.33. "
              "D/E = total debt / market cap (Yahoo, 27 Nov 2026).",
    cons_note="Source: Yahoo Finance 27-29 Nov 2026 at the FX of 27 Nov. EV = market cap + debt - cash, computed in each company's reporting currency; EV/EBITDA "
              "on trailing twelve-month EBITDA for every peer (one basis). EV/EBIT and P/E blank: Borr is loss-making and trailing EBIT is not on one basis.",
)


# ================================================================================================================
# The base calibration -> TERMINAL, the EV bridge and the workbook drivers
# ================================================================================================================
_B = _build("base")
_ROWS = _debt(_B, "base")
_DA, _TAX, _W, _TV = _calibrate(_B, "base")
TERMINAL["ronic"] = round(_W, 6)          # RONIC = WACC: new rigs earn their cost of capital and add no value
TERMINAL["tax"] = round(_TAX[-1], 6)      # the 2033E rate on the economic EBIT (tax 4.2 % of revenue)
_DA, _TAX, _W, _TV = _calibrate(_B, "base")
TERMINAL["ronic"] = math.ceil(_W * 1e6) / 1e6      # rounded up so the workbook's 'RONIC at least WACC' holds to the last digit
_WP = _wb_path(_B, _ROWS, _DA, _TAX)
Q4_BRIDGE = _q4_bridge(_WP["fcff"][0])
MARKET["other_adj"] = _other_adj(_WP["fcff"][0])


def _drivers(b, rows, da, tax_rate):
    wp = _wb_path(b, rows, da, tax_rate)
    out = {k: [] for k in ("volA", "priceA", "priceB", "priceC", "cogs", "cpi", "da", "mcapex", "nwc", "tax", "rate_debt")}
    prev = dict(vol=OP_DAYS25, a=SEG_REV["A"][-1], bb=SEG_REV["B"][-1], mg=SEG_REV["C"][-1], ga=-HIST["oth"][-1], rev=sum(SEG_REV[k][-1] for k in "ABC"))
    nibd_prev = NIBD25
    for i in range(8):
        R = b["rev"][i]
        vol = b["op_days"][i]
        g_vol = vol / prev["vol"] - 1
        out["volA"].append(g_vol)
        out["priceA"].append(b["rev_dr"][i] / prev["a"] / (1 + g_vol) - 1)
        out["priceB"].append(b["rev_bb"][i] / prev["bb"] - 1 if prev["bb"] else 0.0)
        out["priceC"].append(b["rev_mg"][i] / prev["mg"] - 1)
        out["cogs"].append(-b["opex"][i] / R)
        out["cpi"].append(-b["ga"][i] / prev["ga"] - 1)
        out["da"].append(da[i] / R)
        out["mcapex"].append((-b["capex"][i] - max(0.0, R - prev["rev"]) / S2C) / R)
        out["nwc"].append(_nwc_pct() + b["nwc_extra"][i] / R)
        out["tax"].append(tax_rate[i])
        out["rate_debt"].append(-wp["netfin"][i] / nibd_prev)
        nibd_prev = wp["nibd"][i]
        prev = dict(vol=vol, a=b["rev_dr"][i], bb=b["rev_bb"][i], mg=b["rev_mg"][i], ga=-b["ga"][i], rev=R)
    return out


def _drv_full(name="base", **kw):
    b = _build(name)
    rows = _debt(b, name, **{k: v for k, v in kw.items() if k in ("refi_add", "insurance", "raise_")})
    da, tax_rate, w, tv = _calibrate(b, name, kw.get("life", LIFE), kw.get("tv_target"), kw.get("wacc"))
    return _drivers(b, rows, da, tax_rate)


_D = _drivers(_B, _ROWS, _DA, _TAX)
R6 = lambda xs: [round(x, 6) for x in xs]     # noqa: E731
BASE = dict(
    volA=R6(_D["volA"]),                 # operating rig-days: 2026E 22.1 average rigs (Q1-Q3 reported 22.4 / 21.2 / 22.9, Q4E 22.0); 2027E+ the build
    priceA=R6(_D["priceA"]),             # dayrate revenue per operating rig-day (incl. reimbursables and mobilisation; NOT a contractual day rate)
    volB=[0.0] * 8, priceB=R6(_D["priceB"]),   # bareboat: Galar, Gersemi, Njord (Pemex side) and Arabia I (Petrobras) at USD 65.9k/day; Noble bareboats end Dec 2026
    volC=[0.0] * 8, priceC=R6(_D["priceC"]),   # management contracts (BC Ventures rigs and others): 40 in 2027E, +2 %
    lflA=[0.0] * 8, lflB=[0.0] * 8, lflC=[0.0] * 8, netA=[4] + [0] * 7, netB=[0] * 8, netC=[0] * 8,   # rigs owned 24 -> 28 in 2026 (+5 Noble, -1 Prospector 5)
    cogs=R6(_D["cogs"]),                 # rig opex / revenue from the rig-day build (operating 75k/day in 2027, idle 30k, bareboat 3k; reimbursables, management costs)
    pers_var=[0.0] * 8, oth_var=[0.0] * 8,
    cpi=R6(_D["cpi"]),                   # = G&A growth (G&A is the fixed cost line): 2026E 55.3 (9M 41.3 + Q4E 14.0), 55.0 in 2027E, +3 %
    fix_real=[0.0] * 8, lease=[0.0] * 8, s2c=[S2C] * 8, capex_loc=[0.0] * 8,
    da=R6(_D["da"]),                     # depreciation: 2026E 9M + Q4E; 172 in 2027E, +1.5 %; 2033E = economic depreciation of a finite-life fleet (run-off)
    mcapex=R6(_D["mcapex"]),             # 2026E incl. the Noble rigs (175.1 cash + 150 seller's credit) less Prospector 5 at book (94.8); then SPS/maintenance
    nwc=R6(_D["nwc"]),                   # 25.4 % of revenue (30 Sep 2026 working capital on 2026E revenue); bear: + Mexico receivables
    tax=R6(_D["tax"]),                   # tax / EBIT adj. (tax = 4.2 % of revenue; ENGINE tax_base = 'ebit')
    payout=[0.0] * 8,                    # no distributions: the notes restrict restricted payments; none since Mar 2025
    rate_debt=R6(_D["rate_debt"]),       # net financial items of the debt schedule over the workbook's opening net debt; 2026E incl. the 176.3 extinguishment loss
    rate_cash=[0.03] * 8, lease_int=[0.0] * 8, min_share=[0.0] * 8,
    special=[round(FY26["special"], 1)] + [0.0] * 7,     # 2026E: Prospector 5 – expected insurance recovery less book value (EST, 70.7)
)


def _wb_value(drv, adj=None, wacc=None, other_adj=None, shares=None):
    """The workbook's Model/DCF in Python from a full driver set (segment mode): revenue, EBIT adj., FCFF and the DCF per share."""
    a = dict(vol=0.0, price=0.0, cogs=0.0, capex=0.0)
    a.update(adj or {})
    rev = {k: SEG_REV[k][-1] for k in "ABC"}
    vol = OP_DAYS25
    ga = -HIST["oth"][-1]
    nwc_prev = NWC25
    o = {k: [] for k in ("rev", "ebitda", "ebit_adj", "fcff", "nopat")}
    R_prev = sum(rev.values())
    for i in range(8):
        s_ = 1.0 if i >= ENGINE["scen_from"] else 0.0
        v = vol * (1 + drv["volA"][i] + a["vol"] * s_)
        rev["A"] = rev["A"] * v / vol * (1 + drv["priceA"][i] + a["price"] * s_)
        rev["B"] = rev["B"] * (1 + a["vol"] * s_) * (1 + drv["priceB"][i] + a["price"] * s_)     # segments without volume: the volume
        rev["C"] = rev["C"] * (1 + a["vol"] * s_) * (1 + drv["priceC"][i] + a["price"] * s_)     # adjustment grows their revenue (as the Model sheet)
        vol = v
        R = sum(rev.values())
        ga *= 1 + drv["cpi"][i]
        ebitda = R - R * (drv["cogs"][i] + a["cogs"] * s_) - ga
        da = R * drv["da"][i]
        ebit_adj = ebitda - da
        nopat = ebit_adj * (1 - drv["tax"][i])
        nwc = R * drv["nwc"][i]
        capex = R * (drv["mcapex"][i] + a["capex"] * s_) + max(0.0, R - R_prev) / S2C
        fcff = nopat + da - capex - (nwc - nwc_prev)
        for k, x in (("rev", R), ("ebitda", ebitda), ("ebit_adj", ebit_adj), ("fcff", fcff), ("nopat", nopat)):
            o[k].append(x)
        nwc_prev, R_prev = nwc, R
    t_term = drv.get("lt_tax", TERMINAL["tax"])                  # the workbook's long-term tax rate = the 2033E rate of the driver set
    w = wacc or _wacc(t_term)[0]
    nop_ty = o["rev"][-1] * (o["ebit_adj"][-1] / o["rev"][-1]) * (1 - t_term)
    pv, pvtv, _ = _pv(o["fcff"], nop_ty, w, TERMINAL["tg"], TERMINAL["ronic"])
    oa = MARKET["other_adj"] if other_adj is None else other_adj
    eq = pv + pvtv - (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["minority_q"] + MARKET["associates_q"] - MARKET["pension_q"] + oa
    sh = MARKET["shares"] + MARKET["dilutive"] if shares is None else shares
    return eq / sh, o


def _wbkeys(drv):
    out = {k: drv[k] for k in ("volA", "priceA", "priceB", "priceC", "cogs", "cpi", "da", "mcapex", "nwc", "tax")}
    out["lt_tax"] = drv["tax"][-1]
    if "rate_debt" in drv:
        out["rate_debt"] = drv["rate_debt"]          # net financial items (EPS, net debt) – not in the DCF
    return out


STORY = {k: _wbkeys(_drv_full(k)) for k in ("bear", "base", "bull")}
STORY_VALUE = {k: value(k)["ps_raw"] for k in STORY}


def _solve_price(target, extra):
    """The uniform price adjustment (pp a year from 2027E, all segments) that – with the volume adjustment in `extra` – gives the workbook the DCF
    value of the explicit story run before its equity raise (bisection on the workbook replica)."""
    lo, hi = -0.15, 0.15
    for _ in range(60):
        mid = (lo + hi) / 2
        v = _wb_value(_wbkeys(BASE), dict(extra, price=mid))[0]
        lo, hi = (mid, hi) if v < target else (lo, mid)
    return round((lo + hi) / 2, 4)


def _story_value_noraise(name):
    v = value(name, raise_=False if name == "bear" else None)
    return v["ps_raw"]


_BEAR_X = dict(vol=-0.03, cogs=0.0)         # bear: fewer working days (utilisation 80 % vs 85 % long run) – the price adjustment carries the rest
_BULL_X = dict(vol=0.015, cogs=0.0)
_PX_BEAR = _solve_price(_story_value_noraise("bear"), _BEAR_X)
_PX_BULL = _solve_price(_story_value_noraise("bull"), _BULL_X)

SCENARIO_ADJ = [  # key, label, bear, base, bull, comment
    # The scenarios are stories built rig by rig (SCN, _build): bear = Middle East disrupted, Mexico slow, open days at 120-126 or idle, equity raise;
    # bull = Aramco awards and leading-edge rates towards the 2023 peak. The switch applies uniform adjustments from 2027E (2026E = 9M + Q4E in every
    # scenario); the price adjustment is solved so the switch gives the DCF of the story run before any equity raise (the story runs in the what-if
    # table write the full driver paths; the bear's USD 200m raise at -15 % is a separate run).
    ("vol", "Operating rig-days (pp p.a. from 2027E)", _BEAR_X["vol"], 0.0, _BULL_X["vol"], "Idle rigs and suspensions / Aramco awards and fuller use"),
    ("price", "Revenue per rig-day, all segments (pp p.a. from 2027E) – solved to the story value", _PX_BEAR, 0.0, _PX_BULL,
     "Bear: open days at 120-126 / bull: leading-edge rates rise to 150-160 (uniform equivalent of the story runs)"),
    ("open", "Net new locations (not used)", 0, 0, 0, "Not used – segment mode"),
    ("cogs", "Rig opex in % of revenue (pp)", 0.0, 0.0, 0.0, "Costs per rig-day are in the story runs"),
    ("pers", "Personnel expenses, variable part (pp)", 0.0, 0.0, 0.0, "Not disclosed separately"),
    ("oth", "Other opex, variable part (pp)", 0.0, 0.0, 0.0, ""),
    ("capex", "Capex in % of revenue (pp)", 0.0, 0.0, 0.0, "SPS and activation capex are in the story runs"),
    ("tg", "Terminal growth (pp)", 0.0, 0.0, 0.0, "0 % in every scenario: the run-off is in the terminal NOPAT"),
    ("exit", "Exit multiple, EV/EBITDA (x)", -1.0, 0.0, 1.0, "Cross-check only"),
    ("prob", "Scenario probability (for weighted value)", 0.25, 0.50, 0.25, "Must sum to 100%"),
]

# ================================================================================================================
# NAV on transaction evidence (USD m per rig; broker fleet values – Clarksons, VesselsValue, Fearnley – are NOT available)
# ================================================================================================================
NAV_ANCHORS = [  # label, USD m per rig, date, source, comment
    ("Fontis fleet to BC Ventures (5 rigs, USD 287m)", 57.4, "Jul 2026", "Borr 6-K 24 Mar 2026 and 29 Jul 2026",
     "Older designs (2 F&G JU-2000E, 3 LeTourneau Super 116); 82 % seller-financed"),
    ("Noble fleet to Borr (5 rigs, USD 360m)", 72.0, "Jan 2026", "Borr 6-K 29 Jan 2026; 20-F 2025",
     "Two CJ50 and three JU-3000N HD/HE rigs; three came with bareboats to Noble"),
    ("Book value per rig, 30 Sep 2026 (excl. Prospector 5)", round((BS_Q3["rigs"] - P5["book"]) / N_RIGS, 1), "30 Sep 2026", "Borr Q3 2026 interim report p F-5",
     "Accounting cost less depreciation – not a market value"),
    ("VALARIS 247 single-rig sale (harsh environment)", 103.9, "Aug 2025", "Valaris 10-K 2025",
     "Net proceeds; one rig, a different design class"),
    ("Newbuild floor: Vali / Var delivery instalment", NEWBUILD, "Aug/Nov 2024", "Borr 20-F 2024",
     "The delivery instalment on an old (pre-2017) contract incl. a 12.5 acceleration fee; earlier instalments came on top – a floor for the price"),
    ("Prospector 5 hull & machinery insured value (2014 F&G JU2000E)", 200.0, "Oct 2026", "Borr Q3 2026 release p 1",
     "Agreed insurance value, not a market price"),
]


def nav(per_rig, shares=None):
    sh = (MARKET["shares"] + MARKET["dilutive"]) if shares is None else shares
    eq = N_RIGS * per_rig - (MARKET["debt_q"] - MARKET["cash_q"]) + MARKET["associates_q"] + MARKET["other_adj"]
    return dict(per_rig=per_rig, fleet=N_RIGS * per_rig, eq=eq, ps=max(0.0, eq) / sh, ps_raw=eq / sh)


NAV = [(lab, v, dt, src, com, nav(v)) for lab, v, dt, src, com in NAV_ANCHORS]
MCAP = PRICE_USD * SHARES
IMPLIED_PER_RIG = (MCAP + (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["associates_q"] - MARKET["other_adj"]) / N_RIGS
EV_PLUS10 = dict(ev=_W, up=None)


def leverage_arith(v=None):
    """What +-10 % on enterprise value does to the equity (page 1)."""
    v = v or value("base")
    ev = MCAP + (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["associates_q"] - MARKET["other_adj"]
    claims = ev - MCAP
    return dict(ev=ev, debt_claims=claims, mcap=MCAP, up=(1.1 * ev - claims) / MCAP - 1, down=(0.9 * ev - claims) / MCAP - 1,
                ev_dcf=v["ev"], eq_dcf=v["eq"])


# ================================================================================================================
# Consensus, variant view, scenarios, kill criteria, audit
# ================================================================================================================
CONSENSUS = dict(
    # Borr publishes no consensus page (it cited Bloomberg consensus in 2025 guidance statements). Yahoo Finance, 27 Nov 2026: revenue 2026E-2027E
    # (8 analysts), EPS (7-8; the 2026 basis – reported or adjusted – is not stated), Q4 2026E revenue and EPS, mean target USD 4.36 (3.80-5.00, 7).
    # EBITDA, EBIT and DPS: not available as forward estimates (Yahoo's 'ebitda' 315.9 is trailing).
    source="Yahoo Finance (27 Nov 2026): revenue 8 analysts, EPS 7-8; EBITDA, EBIT and DPS not available – Borr publishes no consensus",
    date=(2026, 11, 27), n=8, buy=5, hold=3, sell=0,
    rev=[990.3, 1001.8, None], ebitda=[None, None, None], ebit=[None, None, None], eps=[-0.649, -0.376, None], dps=[None, None, None],
)
CONSENSUS_Q = dict(source="Yahoo Finance, 6 analysts (27 Nov 2026); EBITDA, EBIT and net profit not available", date="27 Nov 2026",
                   rev=247.1, eps=-0.075, ebitda=None, ebitdaal=None, ebit_adj=None, ebit=None, np=None)


def pnl(name="base"):
    v = value(name)
    rows = v["rows"]
    sh = MARKET["shares"] + MARKET["dilutive"]
    eps = [FY26["net"] / sh] + [rows[i]["np"] / (rows[i]["shares"] + MARKET["dilutive"]) for i in range(1, 8)]
    return dict(eps=eps, np=[FY26["net"]] + [r["np"] for r in rows[1:]], ebitda=v["b"]["ebitda"], rev=v["b"]["rev"], rows=rows)


PNL = pnl("base")
_V = value("base")
_VB, _VU = value("bear"), value("bull")


# ================================================================================================================
# Review 1 (30 Nov 2026): the equity is valued on its distribution, with an option-style cross-check; the peer leg on one basis
# ================================================================================================================
import datetime as _dt
from math import erf as _erf, exp as _exp, log as _log, sqrt as _sqrt

SIGMA_E = 0.5644          # BORR equity volatility: 252 daily log returns 25 Nov 2025-27 Nov 2026, annualised (Yahoo daily closes [YF]), DERIVED
VAL_DATE = _dt.date(2026, 11, 27)
NON_DEBT = round(MARKET["cash_q"] + MARKET["associates_q"] + sum(v for k, v in Q4_BRIDGE if k.startswith(("Q4 2026E free", "less the stub", "Q4 2026E interest",
                                                                                                          "Prospector 5"))), 1)
# cash 203.5 + JV loans/Perfomex 44.9 + the Q4 cash flow + the claim at its expected value: the assets beside the fleet. The debt side is the
# promised payments of the existing debt (coupons incl. the interest accrued at 30 Sep and in Q4, amortisation at 102.5 %, the converts and the
# seller's credit at par at maturity) – not the refinancing the base case assumes.


def _promised():
    """Promised payments of the debt outstanding at 30 Sep 2026: (date, USD m)."""
    cf = []
    p = {"n32": 1100.0, "n34": 935.0}
    for y in range(2027, 2035):
        for m in (1, 7):
            d = _dt.date(y, m, 15)
            for k, c, amort, mat in (("n32", 0.0875, 27.5, _dt.date(2032, 1, 15)), ("n34", 0.09, 23.375, _dt.date(2034, 1, 15))):
                if p[k] <= 0 or d > mat:
                    continue
                pay = p[k] * c / 2
                if d == mat:
                    pay += p[k]
                    p[k] = 0.0
                elif d >= _dt.date(2027, 7, 15):
                    pay += amort * 1.025
                    p[k] -= amort
                cf.append((d, pay))
    for y in range(2027, 2034):                      # 2033 converts, 3.5 % semi-annual (1 May / 1 Nov), par 1 May 2033
        for m in (5, 11):
            d = _dt.date(y, m, 1)
            if d <= _dt.date(2033, 5, 1):
                cf.append((d, 300 * 0.035 / 2 + (300.0 if d == _dt.date(2033, 5, 1) else 0.0)))
    cf += [(_dt.date(2027, 2, 1), 44.2 * 0.025), (_dt.date(2027, 8, 1), 44.2 * 0.025), (_dt.date(2028, 2, 1), 44.2 * 1.025)]
    sc = 155.2
    for y in range(2027, 2033):                      # seller's credit: PIK to Jul 2027, then cash at the interpolated steps, par Jan 2032
        for m in (1, 7):
            d = _dt.date(y, m, 15)
            if d > _dt.date(2032, 1, 15):
                continue
            i = sc * SC_RATE[min(y, 2033)] / 2
            if d <= _dt.date(2027, 7, 15):
                sc += i
            else:
                cf.append((d, i + (sc if d == _dt.date(2032, 1, 15) else 0.0)))
    return sorted(cf)


def _debt_pv(rf=WACC_INPUTS["rf"]):
    cf = [((d - VAL_DATE).days / 365.25, x) for d, x in _promised()]
    pv = sum(x / (1 + rf) ** t for t, x in cf)
    dur = sum(t * x / (1 + rf) ** t for t, x in cf) / pv
    return dict(nominal=sum(x for _, x in cf), pv=pv, duration=dur, strike=pv * (1 + rf) ** dur, r=_log(1 + rf))


DEBT_PV = _debt_pv()


def _ncdf(x):
    return 0.5 * (1 + _erf(x / _sqrt(2)))


def _call(V, K, sig, T, r):
    d1 = (_log(V / K) + (r + sig * sig / 2) * T) / (sig * _sqrt(T))
    return V * _ncdf(d1) - K * _exp(-r * T) * _ncdf(d1 - sig * _sqrt(T)), _ncdf(d1)


def _merton_market():
    """Asset value and asset volatility implied by the market equity (USD 4.17 x diluted shares) and its volatility (Merton)."""
    E = PRICE_USD * (SHARES + 6.0)
    K, T, r = DEBT_PV["strike"], DEBT_PV["duration"], DEBT_PV["r"]
    V, sv = E + DEBT_PV["pv"], SIGMA_E * E / (E + DEBT_PV["pv"])
    for _ in range(200):
        lo, hi = E, E + 3 * K
        for _ in range(80):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _call(mid, K, sv, T, r)[0] < E else (lo, mid)
        V = (lo + hi) / 2
        sv_new = SIGMA_E * E / (_call(V, K, sv, T, r)[1] * V)
        if abs(sv_new - sv) < 1e-9:
            break
        sv = sv_new
    return dict(E=E, V=V, sigma_v=sv, debt_value=V - E)


MERTON_MKT = _merton_market()


def merton(ev, sigma=None, shares=None):
    """Equity per share as a call on the firm: V = DCF enterprise value + the non-debt assets; strike = the promised debt payments (EST)."""
    sig = sigma or MERTON_MKT["sigma_v"]
    sh = shares or (MARKET["shares"] + MARKET["dilutive"])
    return _call(ev + NON_DEBT, DEBT_PV["strike"], sig, DEBT_PV["duration"], DEBT_PV["r"])[0] / sh


def _bull_diluted(v):
    """The bull with the converts if-converted (2028: 6.4m shares at 6.94; 2033: 37.5m at ~8.00) and the options by the treasury method."""
    eq, sh0 = v["eq"], MARKET["shares"] + MARKET["dilutive"]
    P = v["ps"]
    for _ in range(50):
        conv = [k for k in ("cb28", "cb33") if P > DEBT[k]["conv"]]
        add_debt = sum(DEBT[k]["p"] for k in conv)
        add_sh = sum(DEBT[k]["shares"] for k in conv) + OPTIONS_N * max(0.0, 1 - OPTIONS_K / P)
        P_new = (eq + add_debt) / (sh0 + add_sh)
        if abs(P_new - P) < 1e-9:
            break
        P = P_new
    return P


OPTIONS_N, OPTIONS_K = 9.022, 4.45          # options outstanding 30 Sep 2026 [Q3-26 note 10]; weighted strike at YE2025 [20F25 p F-36]
SCN_PROB = dict(bear=0.25, base=0.50, bull=0.25)
_EV = {k: value(k)["ev"] for k in ("bear", "base", "bull")}
BEAR_OPTION = merton(_EV["bear"])
BEAR_RAISE_PRICE = round(0.85 * max(BEAR_OPTION, 0.05), 2)      # the bear raises at its own value less 15 % (review 1, F6.2)
SCN["bear"]["equity_raise"]["price"] = BEAR_RAISE_PRICE
_VB = value("bear")
BULL_DILUTED = _bull_diluted(_VU)
SCENARIO_PS = dict(bear=BEAR_OPTION, base=_V["ps"], bull=BULL_DILUTED)
MERTON_PS = {k: merton(_EV[k]) for k in _EV}
PW = sum(SCN_PROB[k] * SCENARIO_PS[k] for k in SCN_PROB)
PW_FLOOR = sum(SCN_PROB[k] * (max(0.0, value(k, raise_=False)["ps_raw"]) if k != "bull" else BULL_DILUTED) for k in SCN_PROB)   # bear at the 0 floor

# ---- the peer leg on one basis: the jack-up contractors' trailing EV/EBITDA on Borr's trailing (LTM Q3 2026) EBITDA
LTM_EBITDA = 316.4        # Q4 2025 105.2 + Q1-Q3 2026 211.2 (company Adjusted EBITDA), DERIVED
LTM_REV = 1001.8
import statistics as _stats
PEER_JU = PEER_GROUPS["Jack-up contractors"]
M_JU = _stats.median([pz[5][0] for pz in PEERS if pz[0] in PEER_JU])
M_ALL = _stats.median([pz[5][0] for pz in PEERS])
_SH_DIL = MARKET["shares"] + MARKET["dilutive"]
_BRIDGE = -(MARKET["debt_q"] - MARKET["cash_q"]) + MARKET["associates_q"] + MARKET["other_adj"]
KE = _wacc()[1]
_T28 = ((_dt.date(2028, 12, 31) - VAL_DATE).days / 365.25)
PEER_VARIANTS = [  # label, multiple, EBITDA, value per share, comment
    ("Jack-up contractors (4): trailing multiple on Borr's LTM EBITDA – used", M_JU, LTM_EBITDA, (M_JU * LTM_EBITDA + _BRIDGE) / _SH_DIL, "one basis: both trailing"),
    ("All eight drillers: trailing on LTM", M_ALL, LTM_EBITDA, (M_ALL * LTM_EBITDA + _BRIDGE) / _SH_DIL, "half the set are floater owners"),
    ("All eight drillers: trailing on 2026E (first edition)", M_ALL, FY26["ebitda"], (M_ALL * FY26["ebitda"] + _BRIDGE) / _SH_DIL, "the first edition's leg"),
    ("Jack-up contractors: trailing on 2028E, at end-2028 net debt, discounted at Ke", M_JU, _B["ebitda"][2],
     (M_JU * _B["ebitda"][2] - _ROWS[2]["nd"] + MARKET["associates_q"]) / _SH_DIL / (1 + KE) ** _T28,
     "biased up: the peers' trailing multiples are on their own trough EBITDA"),
    ("NAV at book value per rig (cross-check)", None, None, NAV[2][5]["ps"], "accounting cost, not a market value"),
]
PEER_LEG = PEER_VARIANTS[0][3]
W_DCF = 0.70
FAIR = W_DCF * PW + (1 - W_DCF) * PEER_LEG
TP = round(FAIR * (1 + KE), 1)
TSR = TP / PRICE_USD - 1


def _rating(tsr, ke=KE):
    return "BUY" if tsr - ke >= 0.05 else ("SELL" if tsr - ke <= -0.05 else "HOLD")


RATING = _rating(TSR)
_E27 = {k: (value(k)["b"]["ebitda"][1]) for k in ("bear", "base", "bull")}


def _scn_value(k):
    sh = _SH_DIL if k != "bull" else _SH_DIL + DEBT["cb33"]["shares"] + DEBT["cb28"]["shares"]
    peer = PEER_LEG + M_JU * (_E27[k] - _E27["base"]) / sh                  # each scenario's peer leg moves with its own 2027E EBITDA
    tp = round((W_DCF * SCENARIO_PS[k] + (1 - W_DCF) * max(0.0, peer)) * (1 + KE), 1)
    return dict(prob=SCN_PROB[k], value=SCENARIO_PS[k], up=SCENARIO_PS[k] / PRICE_USD - 1, tp=tp, rating=_rating(tp / PRICE_USD - 1), peer=peer)


SCENARIO_VALUES = {k: _scn_value(k) for k in ("bear", "base", "bull")}
SCENARIO_VALUES["pw"] = PW
MARKET.update(
    pw_uplift=round(PW - _V["ps"], 4),
    pw_uplift_label="Scenario-weighting uplift: probability-weighted value (bear as option value, bull diluted) less base DCF",
    pw_uplift_note="borr_data.PW: 25 % bear (Merton option value) / 50 % base / 25 % bull (if-converted); held constant in one-at-a-time what-ifs",
    peer_ext=round(PEER_LEG, 4),
    peer_ext_label="Peer value: jack-up contractors' median trailing EV/EBITDA on Borr's LTM EBITDA (316.4)",
    peer_ext_note="borr_data.PEER_VARIANTS row 1 – the alternatives are in the report's peer exhibit",
    tp_leg_labels=("probability-weighted DCF", "jack-up peers (trailing EV/EBITDA on LTM EBITDA)"),
)


def _implied_wacc(price=PRICE_USD):
    lo, hi = 0.06, 0.16
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if value("base", wacc=mid)["ps"] > price else (lo, mid)
    return (lo + hi) / 2


IMPLIED_WACC = _implied_wacc()
WACC_GRID = {L: {round(_W + d, 4): value("base", wacc=_W + d, life=L)["ps"] for d in (-0.01, -0.005, 0.0, 0.005, 0.01)} for L in (30, 35, 40)}

VARIANT = [  # topic, our view, consensus view, why we differ (evidence), what proves it – and when, metric key, year (1-3)
    ("2027 earnings: the open days",
     f"2027E revenue USD {_B['rev'][1]:,.0f}m and Adjusted EBITDA {_B['ebitda'][1]:,.0f}m (= the guidance): 52 % of the days contracted at ~USD 137k, "
     f"~{GUIDE['u_base'] * 100:.0f} % of the open days worked at USD 128k",
     "Revenue 2027E USD 1 002m (Yahoo, 8 analysts) – close to ours; EPS 2027E -0.38",
     f"At the 2026 contracting pace (6 300 days in 10.5 months) our evidence-based build gives ~USD {GUIDE['ebitda_evidence']:,.0f}m; the company guides "
     "'broadly in line with 2026' with a weak Q1 – we take the lower number [Q3-26R p1; FSR]",
     "Q4 2026 report (date not published, EST mid-Feb 2027): 2027 coverage and its average rate", "rev", 2),
    ("2028+: does the cycle pay for the debt?",
     f"Base: 85 % of available days at USD 140k from 2029 – EBITDA ~USD {_B['ebitda'][3]:,.0f}m; cash after interest and amortisation turns positive only in 2029",
     "Consensus targets (mean USD 4.36) sit above our base DCF – the street pays for a recovery to 2024-25 rates (USD 145-150k) on a 93 %-utilised modern fleet",
     "Borr's own 2027 coverage rate (~137k) is below 2025 (145-149k); SE Asia has 'pricing pressure'; the modern fleet is 93 % utilised and only 11 newbuilds "
     "(2.5 %) are under construction [Q3-26R; CALL]",
     "Average rate of the 2027-28 fixtures in each quarterly report through 2027", "eps", 2),
    ("What the rigs are worth",
     f"USD {IMPLIED_PER_RIG:,.0f}m per rig is what the share price implies – above the two 2026 fleet deals (57 and 72) and Borr's own book (104)",
     "Not in any public estimate; bulls point to replacement cost (USD 160m+ per newbuild)",
     "Newbuild parity needs ~USD 156k/day at 85 % utilisation (our calculation at the WACC); today's fixtures are 120-150k – nobody orders newbuilds at these rates",
     "Any second-hand jack-up sale with a price (company filings); Borr's half-year collateral test (broker values, not published)", "eps", 1),
]
SCENARIO_STORIES = {  # story, what has to happen, signpost to watch
    "bear": ("The Middle East stays disrupted (Arabia III suspended mid-2027 to Sep 2028), Mexico pays slowly and open days recontract at USD 120-126 or idle; "
             "interest cover reaches the relaxed 1.2x on the undrawn RCF (waiver or loss of the facility), the equity-ratio covenant breaks in 2029 and the "
             "Jan 2032 maturity is the cliff; Borr raises USD 200m at its own depressed value – the equity is an option",
             "2027 coverage below 58 % at the Q4 report and LTM EBITDA / cash interest below 1.35x in 2027",
             "Coverage and rate in each report; Aramco suspension notices; Mexico receivables"),
    "base": ("2027 flat on 2026 as guided (EBITDA ~USD 290m), then a gradual tightening on a thin order book: 80 % utilisation in 2028 and 85 % at USD 140k from 2029",
             "2027 coverage above 65 % by mid-2027 and new fixtures at or above USD 130k",
             "Fixture rates vs 128k; modern-fleet utilisation (Petrodata, cited by Borr) above 90 %"),
    "bull": ("The open tenders are awarded (two rigs to Saudi Aramco from mid-2027), Nigeria and SE Asia absorb the rest and open-day rates run ~10 % above the base (USD 154k in 2029)",
             "Aramco awards to Borr and fixtures above USD 145k in 2027",
             "Aramco tender outcome; Borr's average rate on added backlog"),
}
KILL = [  # KPI label, Model row key, kill if ('below'/'above'), threshold, watch buffer, format ('pct'/'mult')
    ("EBITDA margin, full year (LTM Q3 2026: 31.6 %)", "ebitda_m", "below", 0.22, 0.03, "pct"),
    ("Net debt (carrying) / EBITDA, full year (LTM Q3 2026: 7.4x)", "lev", "above", 8.0, 1.0, "mult"),
    ("Cash conversion (FCFF / EBITDA)", "cconv", "below", -0.10, 0.10, "pct"),
]
KILL_TEXT = [
    "2027 contract coverage below 58 % of available days in the Q4 2026 report (date not published – EST mid-February 2027; 52 % at 18 Nov 2026)",
    "LTM Adjusted EBITDA / cash interest below 1.35x at the Q1 2027 report (EST May 2027; LTM Q3 2026 ~1.5x; covenant 1.2x to 31 Mar 2028 on the undrawn RCF)",
    "Liquidity (cash + undrawn RCF, excl. insurance) below USD 300m at the Q4 2026 or Q1 2027 report (30 Sep 2026: USD 452.6m)",
    "Prospector 5 hull claim not confirmed received by the Q4 2026 report (EST mid-February 2027), or received below USD 150m (our expected value: USD 165.5m)",
    "Mexico: trade receivables + accrued revenue above USD 400m at any 2027 quarter end (30 Sep 2026: USD 336m), or a credit-loss provision above USD 10m in a quarter",
    "LTM Adjusted EBITDA below USD 270m at the Q1 2027 report (EST May 2027; LTM Q3 2026: USD 316.4m, base 2027E USD 290m)",
]

ONE_OFFS = [  # year, item, USD m (pre- and post-tax: no tax effect), line, source
    (2019, "Impairment (Eir) -11.4; acquired-backlog amortisation -20.2; disposal gains +6.4; Valaris forwards and securities -45.1", -70.3, "operating / financial", "20F21 notes"),
    (2020, "Impairments (Atla, Balder, MSS1) -77.1; disposal gains +19.0; Valaris forwards -26.6", -84.7, "operating / financial", "20F22 notes"),
    (2022, "Impairments (three newbuilds sold, Gyme) -131.7; disposal gains +4.2", -127.5, "operating", "20F22-23 notes"),
    (2026, "Q2: loss on debt extinguishment -176.3 (cash 123.7 + write-offs 52.6); other non-operating +6.0", -170.3, "financial", "Q3-26 note 7"),
    (2026, "Q4E: Prospector 5 – expected insurance recovery 165.5 less book value 94.8 (EST; not yet recognised)", P5["gain_expected"], "special", "Q3-26 note 22"),
]

META = dict(
    sector="oil_service", cyclical=True, commodity="brent", reporting_currency="USD",
    commodity_deck=dict(model=81.9, forward=81.9, date="27 Nov 2026",
                        note="Oil is context, not a model input: the scenarios assume the futures curve (2027 average of the Feb-Dec 2027 Brent contracts "
                             "~81.9, Yahoo closes 27 Nov 2026) and EIA's STEO (2027 average 86, 10 Nov 2026). The model price is the forward by construction."),
    fx=dict(pair="USD/NOK", rate=USDNOK, nok_per_unit=USDNOK, date="27 Nov 2026", source="Yahoo Finance USDNOK=X"),
    binary_event=None,
    last_share_issue="2025-12-09",    # 21m shares at USD 4.00 (Dec 2025); in 2026 only treasury shares for options/RSUs (309.66m incl. October)
    guidance=dict(ebit_margin=None),  # the guidance is Adjusted EBITDA (Q4 2026 ~ Q3; 2027 ~ 2026), not an EBIT margin: see the guidance table
    conflicts=None,                   # author's holdings and other conflicts – to be filled by the author (VPFF Standard 3)
    disclosures=dict(
        author="Case author (private student case study)",
        price_datetime="27 Nov 2026, close (NYSE half-day session; Oslo Børs [[NOK]] 40.42), Yahoo Finance – the last close before the model date 29 Nov 2026",
        rating_definitions="BUY: 12-month expected total return above the cost of equity + 5pp; SELL: below Ke − 5pp; HOLD in between",
        valuation_summary="70% probability-weighted DCF (25/50/25; bear as option value, bull diluted; FCFF, finite-life run-off, RONIC = WACC) + 30% jack-up peers (trailing EV/EBITDA on LTM EBITDA), rolled forward 12 months at Ke; base DCF, Merton cross-check and NAV shown beside",
        update_frequency="After each quarterly report",
        history_12m="First build 29 Nov 2026 (SELL, TP USD 2.5) withdrawn after the internal review; this reviewed edition 30 Nov 2026",
        status="Private student case study; not investment research or advice",
    ),
    reasons=dict(
        A8="Cyclical: the terminal EBIT is the economic EBIT of a finite-life fleet (2033E D&A includes the capital-recovery charge), so the terminal margin is "
           "not a peak-cycle margin; 2033E EBITDA margin ~34 % vs 46 % in 2024 and 2025 (company definition).",
        B27="Peak net debt / EBITDA 7.9x (2026E) and interest cover 1.5x in 2027E: the bear case is the distress scenario – interest cover at the relaxed covenant "
            "and a USD 200m equity raise at -15 % modelled explicitly (what-if 'Equity raise'); the debt schedule and the covenant headroom per scenario are in deep dive 3.",
        A2="The value range is wide: bear ~USD 0.5 (option value on the bear enterprise value; liquidation floor 0), bull ~2.5x base (diluted).",
        B21="USD cash flows: US 10-year Treasury (4.94 %), house ERP 5.0 %; size premium 0 % (NOK 12.6bn equity at 9.7562); no specific premium – the "
            "counterparty/country risks sit in the bear cash flows and weight (1.0 % is a what-if, flagged for Oscar); no debt tax shield.",
        A5="RONIC = WACC by construction (new rigs add no value); with g = 0 the terminal value carries no growth at all – the run-off is in the terminal NOPAT.",
        B20="Target D/V 40 % against a modelled average of ~59 %: today's leverage (64 % at market) is not a target – the notes amortise ~USD 100m a year and the "
            "base case reaches ~40 % around 2030; on the modelled structure the DCF is USD 2.90 (stress test), on 30 % (peers) and 55 % in the what-ifs.",
        A10="Borr guides Adjusted EBITDA (Q4 2026 ~ Q3; 2027 ~ 2026), not an EBIT margin or revenue range, so the audit cannot test it. Our 2027E EBITDA equals the "
            "guidance by choice: the rig-by-rig build at the evidence-based utilisation (45 %) was ~USD 29m above it; the base takes the lower number (worth ~USD 0.1 a share).",
        B18="Capex below D&A in the forecast: the fleet is young (average 9.9 years at 2026) and SPS is the only reinvestment; the finite life is carried in the terminal value.",
    ),
)


MARKET["round_to"] = 0.1          # a USD 4 share: target rounded to 10 cents

# ---- oil: spot, futures and a forecast in one exhibit (ANALYSE.md commodity-deck rule). Oil is context: the scenarios assume the curve.
BRENT = dict(
    spot=[("16 Nov 2026", 92.90), ("17 Nov", 92.94), ("18 Nov", 92.88), ("19 Nov", 95.17), ("20 Nov", 92.76), ("23 Nov", 91.20), ("24 Nov", 91.80)],
    spot_src="EIA Brent spot price FOB (RBRTE), daily, release of 25 Nov 2026 (25-27 Nov not yet published)",
    oct_avg=123.93,                 # EIA monthly average, October 2026
    futures=[("Feb-27", 90.84), ("Mar-27", 88.05), ("Jun-27", 82.95), ("Dec-27", 77.02), ("Jun-28", 73.81), ("Dec-28", 72.08), ("Dec-29", 70.20), ("Dec-30", 68.83)],
    futures_src="Brent (NYMEX BZ) contract closes on 27 Nov 2026 via Yahoo Finance (exchange-derived; a short post-Thanksgiving session – closes may differ from "
                "the official settlements; ICE's settlement page could not be read without a script, CME data not obtained)",
    steo=[("2026", 97.0), ("Q1 2027", 95.0), ("Q2 2027", 89.0), ("Q3 2027", 83.0), ("Q4 2027", 77.0), ("2027", 86.0)],
    steo_src="EIA Short-Term Energy Outlook, 10 Nov 2026 (quarters Q1-Q3 2027 DERIVED from the monthly table; the forecast ends in Dec 2027)",
)


def _curve_avg_2027():
    pts = {2: 90.84, 3: 88.05, 6: 82.95, 12: 77.02}
    ms = sorted(pts)
    vals = []
    for m in range(2, 13):
        lo = max(k for k in ms if k <= m)
        hi = min(k for k in ms if k >= m)
        vals.append(pts[lo] if lo == hi else pts[lo] + (pts[hi] - pts[lo]) * (m - lo) / (hi - lo))
    return sum(vals) / len(vals)


BRENT["curve_2027"] = round(_curve_avg_2027(), 1)
META["commodity_deck"]["model"] = BRENT["curve_2027"]
META["commodity_deck"]["forward"] = BRENT["curve_2027"]
META["commodity_deck"]["note"] = (f"Oil is context, not a model input: the scenarios assume the futures curve (Feb-Dec 2027 contracts interpolated: "
                                  f"{BRENT['curve_2027']:.1f}, Yahoo closes 27 Nov 2026) beside EIA's STEO (2027 average 86, 10 Nov 2026).")

# ---- dilution at the target price (treasury method for options, if-converted for the converts) ----
OPTIONS = dict(n=9.022, strike=4.45, rsu=2.930, psu=3.053)   # 30 Sep 2026 [Q3-26 note 10]; strike = YE2025 weighted average 4.45 [20F25 p F-36] (the June
                                                             # exercises at 1.66 raise the average of what is left – 4.45 is the conservative read)


def dilution(price):
    opt = OPTIONS["n"] * max(0.0, 1 - OPTIONS["strike"] / price)
    cb = {k: (DEBT[k]["shares"] if price > DEBT[k]["conv"] else 0.0) for k in ("cb28", "cb33")}
    return dict(rsu=OPTIONS["rsu"], psu=OPTIONS["psu"], options=opt, cb28=cb["cb28"], cb33=cb["cb33"],
                total=OPTIONS["rsu"] + OPTIONS["psu"] + opt + cb["cb28"] + cb["cb33"])


# ---- returns and cash (deep dive): ROIC on book and on replacement cost, economic profit, EBITDA -> cash after debt service
def returns(name="base"):
    v = value(name)
    b, rows, wp = v["b"], v["rows"], v["wp"]
    ic_book0 = NWC25 + HIST["ppe"][-1]
    out = []
    ppe = HIST["ppe"][-1]
    for i, y in enumerate(FY):
        ppe = ppe - b["capex"][i] - v["da"][i]
        ic = wp["nwc"][i] + ppe
        repl = N_RIGS * NEWBUILD * (1 + INFL) ** (y - 2024) + wp["nwc"][i]
        nopat = wp["nopat"][i]
        out.append(dict(year=y, rev=b["rev"][i], ebitda=b["ebitda"][i], nopat=nopat, margin=nopat / b["rev"][i], ic=ic, turnover=b["rev"][i] / ic,
                        roic=nopat / ic, roic_repl=nopat / repl, ep=nopat - v["wacc"] * ic, cfo=b["ebitda"][i] + b["tax"][i] - (wp["nwc"][i] - (wp["nwc"][i - 1] if i else NWC25)),
                        fcf=wp["fcff"][i], after_debt=rows[i].get("fcf_after_debt") if i else None))
    return out


# ---- reverse: what the share price implies (day rate on open days from 2028, holding the base everything else)
def implied_rate(price=PRICE_USD):
    base = [list(SCN["base"]["deck"])]
    lo, hi = -40.0, 60.0
    for _ in range(40):
        mid = (lo + hi) / 2
        SCN["base"]["deck"] = [base[0][0]] + [x + mid for x in base[0][1:]]
        p_ = value("base")["ps"]
        lo, hi = (mid, hi) if p_ < price else (lo, mid)
    SCN["base"]["deck"] = base[0]
    return (lo + hi) / 2


IMPLIED = dict(rate_shift=implied_rate())
IMPLIED["deck_2029"] = SCN["base"]["deck"][2] + IMPLIED["rate_shift"]

# ---- quarterly series for the report [quarterly releases; Q3-26R]: ebitda = Adjusted EBITDA (no leases: EBITDAaL = EBITDA), ebit = operating income
def _q(rev, ebitda, ebit, np_, sh, rigs, util, backlog, dr, bb, mg):
    return dict(rev=rev, ebitda=ebitda, ebitdaal=ebitda, ebit=ebit, ebit_adj=ebit, np=np_, eps=np_ / sh, rigs=rigs, econ_util=util, backlog=backlog,
                dayrate=dr, bareboat=bb, mgmt=mg)


QUARTERS = dict(
    source="Borr Drilling quarterly earnings releases Q4 2024-Q3 2026 (6-K)", date="18 Nov 2026", unit="USDm",
    seg_ebitda_label="revenue by type", seg_volume_label="rigs",
    kpis=[("Average operating rigs", "rigs", "n1"), ("Economic utilisation", "econ_util", "p"), ("Dayrate-equivalent backlog (USD m)", "backlog", "n"),
          ("Dayrate revenue (USD m)", "dayrate", "n"), ("Bareboat revenue (USD m)", "bareboat", "n"), ("Management revenue (USD m)", "mgmt", "n")],
    q4_residual=True,
    preview_lines=[("Revenue", "rev", "n"), ("Adjusted EBITDA", "ebitda", "n"), ("Operating income (EBIT)", "ebit", "n"), ("Net result", "np", "n"),
                   ("EPS (USD)", "eps", "n2")],
    rows={
        "Q4 2024": _q(263.1, 136.7, 101.0, 26.3, 244.9, None, 0.971, 1500, 224.8, 25.5, 12.8),
        "Q1 2025": _q(216.6, 96.1, 60.2, -16.9, 244.9, 16.0, 0.979, 1380, 202.2, 7.6, 6.8),
        "Q2 2025": _q(267.7, 133.2, 96.5, 35.1, 245.6, 22.0, 0.978, 1330, 238.5, 20.3, 8.9),
        "Q3 2025": _q(277.1, 135.6, 98.0, 27.8, 286.0, 23.0, 0.974, 1110, 241.0, 26.7, 9.4),
        "Q4 2025": _q(259.4, 105.2, 67.4, -1.0, 300.0, None, 0.978, 1130, 225.0, 23.6, 10.8),
        "Q1 2026": _q(247.0, 88.5, 46.0, -29.0, 307.5, 22.4, 0.970, 1170, 209.5, 26.6, 10.9),
        "Q2 2026": _q(232.3, 43.8, 0.3, -241.4, 308.3, 21.2, 0.964, 1040, 187.7, 32.9, 11.7),
        "Q3 2026": _q(263.1, 78.9, 35.2, -38.7, 309.0, 22.9, 0.973, 1110, 216.8, 36.4, 9.9),
    },
)
# Quarterly EPS = net result / an approximate average share count (DERIVED; the releases report EPS on weighted shares: Q3 2026 -0.13).
EVENTS = [  # date, event, source
    ("2026-12-31", "Noble bareboats end", "Fleet Status Report 18 Nov 2026 (Forseti open, Bestla to Eni); 2021 options expire (NewsWeb 679754)"),
    ("2027-01-15", "First coupons on the 2032/2034 notes (~USD 90m)", "Q3 2026 interim report note 17"),
    ("2027-02-17", "Q4 2026 report – EST (Yahoo; not announced by the company; Q4 2025 was 18 Feb 2026)", "Yahoo Finance; borrdrilling.com financial calendar"),
    ("2027-03-24", "Annual report 2026 (20-F)", "NewsWeb 678229; company financial calendar"),
    ("2027-07-15", "First amortisation of the new notes (5 % p.a. at 102.5 %, 50.9 in 2027)", "Q3 2026 interim report note 17"),
    ("2028-02-01", "2028 convertible bonds mature (USD 44.2m)", "Q3 2026 interim report note 17"),
    ("2028-03-31", "Temporary covenant relief (interest cover 1.2x, leverage 8.0x) ends", "Q3 2026 release p 4"),
]
HISTORY = []
SOTP = None

# ---- what-if story runs (model_builder/whatif_borr.py writes these driver paths into Drivers, one run at a time)
def _scn_variant(key, **chg):
    SCN[key] = dict(SCN["base"], **chg)
    return key


_scn_variant("no_aramco", aramco=[])
_scn_variant("open_rate_m10", deck=[x * 0.9 for x in SCN["base"]["deck"]])
_scn_variant("open_rate_p10", deck=[x * 1.1 for x in SCN["base"]["deck"]])
_scn_variant("util_m5", u_open=[max(0.0, x - 0.05) for x in SCN["base"]["u_open"]])
_scn_variant("util_p5", u_open=[min(1.0, x + 0.05) for x in SCN["base"]["u_open"]])
_scn_variant("opex_65", opex=65.0)
_scn_variant("opex_80", opex=80.0)
_scn_variant("u27_evidence", u_open=[GUIDE["u_evidence"]] + SCN["base"]["u_open"][1:])
WHATIF_STORY = {k: _wbkeys(_drv_full(k)) for k in ("bear", "bull", "no_aramco", "open_rate_m10", "open_rate_p10", "util_m5", "util_p5", "opex_65", "opex_80",
                                                     "u27_evidence")}
WHATIF_WACC = {d: (_W + d, _wbkeys(_drv_full("base", wacc=_W + d))) for d in (-0.01, 0.01)}     # the run-off re-valued at the new WACC (review 1, F8)
WHATIF_EXPECT = {k: round(_wb_value(v)[0], 3) for k, v in WHATIF_STORY.items()}
WHATIF_EXPECT.update({f"wacc{d:+.2f}": round(_wb_value(dv, wacc=w)[0], 3) for d, (w, dv) in WHATIF_WACC.items()})


def _life_drv(life):
    return _wbkeys(_drv_full("base", life=life))


WHATIF_LIFE = {L: _life_drv(L) for L in (30, 40)}
WHATIF_REFI = _wbkeys(_drv_full("base", refi_add=0.01))          # the net financial items change only after 2032 (rate_debt); FCFF and DCF unchanged


def _anchor_drv(per_rig):
    """Explicit cash flows 2026E-2033E plus the fleet sold at an anchor value per rig at the end of 2033E (inflated 2 % a year from the anchor date, EST)."""
    tv_target = N_RIGS * per_rig * (1 + INFL) ** 7
    return _wbkeys(_drv_full("base", tv_target=tv_target))


WHATIF_ANCHOR = {lab: _anchor_drv(v) for lab, v, *_ in NAV_ANCHORS}
WHATIF_ANCHOR_EXPECT = {lab: round(_wb_value(d)[0], 3) for lab, d in WHATIF_ANCHOR.items()}

if __name__ == "__main__":
    simulate()
    print("Q4E", Q4E, "\nFY26", FY26, "\nGUIDE", GUIDE)
    print("TERMINAL", TERMINAL, "WACC", round(_W, 4), "Ke", round(_wacc()[1], 4), "bu", round(_wacc()[2], 3), "bl", round(_wacc()[3], 3))
    print("other_adj", MARKET["other_adj"], "associates", MARKET["associates_q"])
    for k in ("bear", "base", "bull"):
        v = value(k)
        print(k, "DCF", round(v["ps"], 2), "raw", round(v["ps_raw"], 2), "EV", round(v["ev"]), "EBITDA", [round(x) for x in v["b"]["ebitda"]])
    print("replica", round(_wb_value(_wbkeys(BASE))[0], 3), "story", {k: round(x, 2) for k, x in STORY_VALUE.items()}, "adj", _PX_BEAR, _PX_BULL)
    print("NAV", [(x[0][:22], x[1], round(x[5]["ps"], 2)) for x in NAV], "implied/rig", round(IMPLIED_PER_RIG, 1))
    print("breakeven", {k: round(v, 1) for k, v in breakeven().items()})
    print("implied", IMPLIED, "brent 2027", BRENT["curve_2027"], "parity", newbuild_parity())
    print("whatif", WHATIF_EXPECT, WHATIF_ANCHOR_EXPECT)
    print("dilution @5", dilution(5.0))
