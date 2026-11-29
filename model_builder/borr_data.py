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
SEG_VOL = {"A": [round(r * DAYS[y], 0) for r, y in zip(AVG_OPERATING_RIGS, YEARS)], "B": [0.0] * 7, "C": [0.0] * 7}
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
# u_open: share of a rig's open (uncontracted) days that is worked; deck: day rate on newly contracted open days (USD k); opex: rig opex per
# operated working day (USD k, 2027, then inflation); idle: cost of a rig without work (warm, USD k/day). Year index 0 = 2027.
SCN = {
    "base": dict(
        # 2027: 45 % of the open days worked – what it takes to land on the company's own "2027 broadly in line with 2026" (see _check_guidance);
        # the 2026 YTD pace (6 300 days in ten and a half months) would fill ~2 500 of the 5 637 open days. 2028: 80 % (the 2025 rig utilisation),
        # 85 % from 2029 (the 2023-2025 average was 88 %). Deck: 128 = Borr's average on added backlog in 2026 [Q3-26R]; 133 in 2028 ("gradual
        # tightening on a thin order book"); 140 in 2029 (below the 145-149 of the 2025 coverage); inflation after.
        u_open=[0.45, 0.80, 0.85, 0.85, 0.85, 0.85, 0.85],
        deck=[128.0, 133.0, 140.0, 142.8, 145.7, 148.6, 151.5],
        opex=75.0, opex_g=0.030, idle=30.0,
        aramco=[("Groa", 2027.75, 2030.75, 145.0)],   # one rig in the Saudi tender (nine rigs, postponed in 2026) from Q4 2027 at 145 for three years (EST)
        capex=[100.0, 75.0, 66.0, 67.3, 68.7, 70.0, 71.4],
        nwc_extra=[0.0] * 7, arabia3_suspended=None, equity_raise=None, bb_rate=1.0,
    ),
    "bull": dict(
        # The open tenders are awarded (Aramco two rigs from Q3 2027), Nigeria and SE Asia absorb the rest, leading-edge rates rise towards the 2023 peak
        u_open=[0.60, 0.88, 0.90, 0.90, 0.90, 0.90, 0.90],
        deck=[135.0, 150.0, 160.0, 164.0, 168.1, 172.3, 176.6],
        opex=73.0, opex_g=0.030, idle=30.0,
        aramco=[("Groa", 2027.5, 2030.5, 150.0), ("Arabia II", 2027.5, 2030.5, 150.0)],
        capex=[110.0, 80.0, 68.0, 69.4, 70.7, 72.1, 73.6],
        nwc_extra=[0.0] * 7, arabia3_suspended=None, equity_raise=None, bb_rate=1.0,
    ),
    "bear": dict(
        # The Middle East stays disrupted (Arabia III suspended from Jul 2027 to the end of its contract, Sep 2028, at zero rate), Mexico pays slowly
        # (receivables +USD 60m in 2027, collected in 2029), open days recontract at 115 or stay idle; interest cover approaches the relaxed 1.2x
        # covenant and the company raises USD 200m of equity at a 15 % discount in mid-2027 (explicit dilution, see _debt)
        u_open=[0.30, 0.65, 0.75, 0.75, 0.75, 0.75, 0.75],
        deck=[115.0, 115.0, 120.0, 121.8, 123.6, 125.5, 127.4],
        opex=77.0, opex_g=0.030, idle=30.0,
        aramco=[],
        capex=[85.0, 66.0, 64.0, 65.3, 66.6, 67.9, 69.3],
        nwc_extra=[60.0, 60.0, 0.0, 0.0, 0.0, 0.0, 0.0], arabia3_suspended=(2027.5, 2028.75), equity_raise=dict(year=2027, usd=200.0, discount=0.15, fees=0.03),
        bb_rate=0.95,
    ),
}
BB_RATE = 65.9        # USD k per bareboat rig-day: Q3 2026 bareboat revenue 36.4 / (six rigs on bareboat x 92 days) – DERIVED; the split by rig is not disclosed
BB_COST = 3.0         # owner's cost per bareboat rig-day (insurance, oversight), EST – the charterer operates and pays the rig
REIMB = (0.075, 0.62)  # reimbursable revenue 7.5 % of dayrate revenue (Q3 2026: 16.4 / 216.8 = 7.6 %; 2025: 8.4 %), cost 62 % of it (Q3 2026: 10.1 / 16.4)
MGMT = (40.0, 0.020, 0.85)   # management contract revenue 2027 (Q3 2026 9.9 a quarter), growth, cost share (EST: services to the JV rigs near cost)
GA = (55.0, 0.030)    # G&A 2027 (9M 2026 41.3 -> 55 a year) and growth
HILD_MOB = 8.5        # Hild mobilisation fee "7-10 million" [CALL], recognised in 2027 (EST)
TAX_REV = 0.042       # tax 4.2 % of revenue (2025: 40.9 / 1 020.8 = 4.0 %; 9M 2026: 32.9 / 742.4 = 4.4 %): deemed-profit and withholding regimes, EST
DA27 = 172.0          # depreciation 2027E: Q3 2026 43.7 x 4 less Prospector 5; then +1.5 % a year with SPS capitalisation (EST)
LIFE = 30             # Borr depreciates jack-ups over 30 years [20F25 note 2 p F-14]: the run-off retires each rig at 30 (35 and 40 are what-ifs)
NEWBUILD = 159.9      # the last newbuild price Borr paid: final delivery payment per rig for Vali and Var (Seatrium, Aug/Nov 2024) incl. a 12.5 acceleration
                      # fee [20F24] – an old (pre-2017) contract, so a floor for today's replacement cost, not a quote
INFL = 0.02


def _yearfrac_overlap(a0, a1, y):
    """Days of year y inside the interval [a0, a1) given as fractional years."""
    lo, hi = max(a0, y), min(a1, y + 1)
    return max(0.0, hi - lo) * DAYS[y]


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
    infl_c = (1 + p["opex_g"]) ** i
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
    opex = (work * p["opex"] * infl_c + idle * p["idle"] * infl_c + bb_days * BB_COST * infl_c) / 1000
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


if __name__ == "__main__":
    d = simulate()
    print("9M", G9)
    print("Q4E", Q4E)
    print("FY26", FY26)
    for k in ("bear", "base", "bull"):
        b = _build(k)
        print(k, "rev", [round(x) for x in b["rev"]], "\n   EBITDA", [round(x) for x in b["ebitda"]], "\n   util", [round(x, 3) if x else None for x in b["fleet_util"]],
              "rate", [round(x, 1) if x else None for x in b["avg_rate"]])
    print("firm 2027/2028", FIRM27, FIRM28, _check_guidance())
