"""Norwegian Air Shuttle ASA – real case data for the Equity Research DCF toolkit (first edition, 29 November 2026).

Same interface as example_data.py / sats_data.py / europris_data.py. All figures in NOKm unless stated. History 2022A-2025A in the
workbook (HIST_START = 3: 2019-2021 are before and during the reconstruction – long-haul, 156 -> 51 aircraft, a 1:100 reverse
split in Dec 2020 – and are not "history" for this case), forecast 2026E-2033E, valuation date 27 November 2026 (last close
before the model date 29 November 2026), balance sheet 30 September 2026.

The first airline in the toolkit. The forecast is a unit build in Python (_build): capacity (ASK) x unit revenue per segment,
fuel = ASK x consumption per ASK x (jet price USD/t x USD/NOK, hedged share at the disclosed hedge prices) + a calibrated
non-price add-on per tonne, unit cost excluding fuel per ASK (non-aircraft costs and the fleet), and NLTG as a third segment from
2027E (revenue x margin from the company-published LTM figures under Swedish GAAP). The workbook (segment mode) receives the group
drivers the build implies – fuel in % of revenue in the COGS line, personnel and other costs in % of revenue, lease payments,
owned D&A and capex – so 2026E is nine months reported + an explicit Q4 2026E and every later year is the build. A Python copy of
the workbook (_wb_forecast / _wb_value) checks that the workbook reproduces the build and values the scenarios, the stand-alone
case without the deal and every story run.

ONE LEASE BASIS: leases are an operating cost (pre-IFRS 16). FCFF is after lease payments (rent appears once, inside EBITDAaL),
net debt excludes lease liabilities (net cash NOK 6 551m at 30 Sep 2026), betas are unlevered with debt excluding leases, and the
target D/V excludes leases. Aircraft financing loans (USD, ECA/bank) are financial debt. Owned aircraft are capex; sale-and-leaseback
(SLB) aircraft become lease payments.

Sources (all public; every document with URL and date in examples/NAS/data/KILDER.md; NewsWeb numbers in brackets)
  [AR22]..[AR25] Norwegian annual reports 2022-2025 (each year from the latest report that shows it: 2022 restated in AR23, 2024 in AR25)
  [Q3-26]  Q3 2026 report, 28 Oct 2026 [684954]: 9M 2026, balance sheet 30 Sep 2026 (p14), segments (note 3), sensitivities (note 2),
           commitments (note 13), shares (note 11); [Q3-26P] presentation (guidance p21, fleet p19, liquidity p15-16)
  [Q1-26], [Q2-26], [Q4-25] quarterly reports; [TR yyyy-mm] monthly traffic reports (hedge positions at month end)
  [NLTG-P] NLTG acquisition investor presentation, 16 Jun 2026 [676265]; [EGM-07] EGM notice [676411] and minutes [677824]
  [YF]     Yahoo Finance via yfinance, 27-29 Nov 2026: NAS closes, consensus (6 analysts), peer market data, weekly prices for the betas,
           NYMEX Brent (BZ) and NY Harbor ULSD (HO) futures settlements of 27 Nov 2026
  [NB]     Norges Bank: 10-year government bond 26 Nov 2026 (4.165 %, latest published; 3-month average 4.460 %), USD/NOK 9.7518 and
           SEK/NOK 0.9533 (27 Nov 2026)
  [EIA]    US EIA: Gulf Coast kerosene-type jet fuel spot (daily, to 24 Nov 2026), STEO 10 Nov 2026
  [PEERS]  peers' annual reports FY2015-FY2026 (operating margins; scratch file peer_margins.json, sources per year in KILDER.md)
EST marks a case estimate (inputs stated); DERIVED a calculation from reported figures; everything else is reported. No broker research.
"""
import math
import statistics

YEARS = list(range(2019, 2026))
HIST_START = 3                       # 2022 is the first workbook history year (post-reconstruction short-haul; see module docstring)
_N = [None] * HIST_START

# ================================================================================================================
# History 2022-2025 (workbook keys). Mapping from the company's lines (tallpakke.json HIST; AR23 p65-68, notes 13 p87 and 15 p90;
# AR25 p121-124, notes 15 p144, 16 p147-148):
#   revA = segment Norwegian (2022-2023 = the group, one segment); revB = Widerøe (consolidated from 12 Jan 2024) NET of the
#          intersegment elimination (-269 / -349, handling Widerøe sells to Norwegian); revC = NLTG (from 2027E; zero in history)
#   cogs = aviation fuel (incl. EU ETS, into-plane costs and hedge results)
#   special = other losses/(gains) + gains on buying leased aircraft (2025: 858 inside the lease/depreciation line) + the 2022
#          reversal of the PDP impairment (2 099.4)
#   rou_dep = lease principal paid (so that EBIT adj. = EBIT - special items - lease interest in every year, as in the forecast)
#   da = depreciation of owned assets (AR23 note 13 p87; AR25 note 15 p144)
#   oth = airport/ATC + handling + technical maintenance + other opex + depreciation of heavy maintenance on leased aircraft
#         (AR23 p90; AR25 p147) + right-of-use depreciation above the principal paid + the rest of the lease/depreciation line
#         (short-term and wet leases, amortisation, less lessor/manufacturer compensation – the delay compensation is NOT disclosed)
# ================================================================================================================
_LD = [-2960.5, -3522.0, -5034.0, -4155.0]            # 'Aircraft lease, depreciation and amortisation', 2022-2025
_ROU = [-1260.4, -1742.6, -2138.0, -2018.0]           # right-of-use depreciation excl. maintenance (AR23 p90; AR25 p147)
_MNT = [-1109.4, -1634.4, -2040.0, -2069.0]           # 'depreciation maintenance' on leased aircraft (same pages)
_OWN = [-114.6, -147.1, -579.0, -941.0]               # owned assets (AR23 note 13 p87; AR25 note 15 p144)
_GAIN = [0.0, 0.0, 0.0, 858.0]                        # gains on purchase of 13 leased 737-800s (AR25 note 15 p143), inside the line
_PRIN = [-891.4, -1460.2, -1840.0, -1780.0]           # lease principal (cash flow)
_LINT = [-329.5, -543.9, -749.0, -844.0]              # lease interest (cash flow)
_REST = [ld - g - (r + m + o) for ld, g, r, m, o in zip(_LD, _GAIN, _ROU, _MNT, _OWN)]   # 2022 -476.1, 2023 +2.1, 2024 -277, 2025 +15 (DERIVED)
_OPEX = [-(2095.5 + 1668.7 + 556.4 + 1936.2), -(2769.5 + 2134.2 + 697.6 + 2409.1), -(3465 + 2588 + 1170 + 3561), -(4204 + 2692 + 1316 + 3738)]
_ELIM = [0.0, 0.0, -269.0, -349.0]                    # intersegment revenue elimination (AR25 note 6 p135)
_OTH = [op + m + (r - p) + rest for op, m, r, p, rest in zip(_OPEX, _MNT, _ROU, _PRIN, _REST)]
# the revenue elimination is netted against Widerøe's revenue (external revenue); the group cost lines are as reported (already eliminated).

SEG_REV = {"A": [None] * 3 + [18869.3, 25539.3, 28344.0, 30092.0],
           "B": [None] * 3 + [0.0, 0.0, 7241.0 - 269.0, 7903.0 - 349.0],
           "C": [None] * 3 + [0.0, 0.0, 0.0, 0.0]}
SEG_VOL = {"A": [None] * 3 + [27382.0, 32322.0, 36531.0, 37640.0],      # ASK million (AR25 p196; Q4-25 p5)
           "B": [None] * 3 + [0.0, 0.0, 2083.0, 2147.0],
           "C": [None] * 3 + [0.0, 0.0, 0.0, 0.0]}
SEG_LOC = {"A": [None] * 3 + [70, 87, 86, 95],                          # aircraft at year end (AR23 p11; AR24 p14; Q4-25 p7-8)
           "B": [None] * 3 + [0, 0, 49, 51],
           "C": [None] * 3 + [0, 0, 0, 0]}

_ROUND = [0.0, 0.0, 0.0, 0.0]          # filled below: the pack's rounding difference to the reported balance-sheet total, put in 'ocl'
HIST = dict(
    revA=SEG_REV["A"], revB=SEG_REV["B"], revC=SEG_REV["C"],
    cogs=_N + [-7371.4, -7714.7, -9377.0, -9573.0],
    pers=_N + [-2884.8, -4025.1, -7959.0, -8645.0],
    oth=_N + [round(x, 1) for x in _OTH],
    da=_N + _OWN,
    rou_dep=_N + _PRIN,
    special=_N + [7.3 + 2099.4, -35.1, -291.0, 409.0 + 858.0],
    netfin=_N + [-455.9 + 329.5 + 0.0, -428.2 + 543.9, -508.0 + 749.0 - 9.0, -717.0 + 844.0 + 1.0],   # excl. lease interest, incl. associates
    lease_int=_N + _LINT,
    tax=_N + [-41.0, -66.9, 0.0, -308.0],
    minority_pl=_N + [0.0, 0.0, 0.0, 0.0],                             # none; NB the company's basic EPS also deducts the perpetual-bond interest (80 / 129 / 140 / 62),
                                                                       # so the workbook's EPS (net profit / weighted shares) is 1-8 % above the reported 0.99 / 1.70 / 1.26 / 2.60
    lease_pay=_N + [p + i for p, i in zip(_PRIN, _LINT)],
    # balance sheet 31 Dec: cash incl. current financial investments (the company's NIBD treats them as cash: 2025 NIBD 9 491 = 19 551 - 7 434 - 2 625)
    gw=_N + [0.0, 0.0, 0.0, 0.0],                                      # Widerøe goodwill (119) sits in intangibles
    intang=_N + [189.1, 261.0, 587.0, 566.0],
    ppe=_N + [1087.5 + 2937.5 + 350.8, 1415.4 + 3072.1 + 391.1, 4239 + 3497 + 754, 7288 + 3554 + 727],   # owned aircraft + PDPs + other
    rou=_N + [5522.0 + 180.1, 9818.4 + 319.3, 10302 + 611, 12644 + 577],
    other_nca=_N + [1900.7 + 457.1, 1900.7 + 328.2, 1842 + 513, 1692 + 469],   # deferred tax asset + other non-current
    inv=_N + [81.3, 259.6, 502.0, 566.0],
    rec=_N + [2184.8, 2313.1, 2899.0, 3129.0],
    oca=_N + [0 + 19.9, 956.4 + 36.9, 932 + 40, 729 + 29],              # current intangibles (EU ETS allowances) + derivatives
    cash=_N + [7759.0, 9477.9, 9868 + 1012, 7434 + 2625],
    equity=_N + [4203.4, 5772.6, 7241.0, 7668.0],                      # total equity, incl. perpetual bonds classified as equity (1 800 / 1 505 / 1 486 / 0)
    minority_bs=_N + [0.0, 0.0, 0.0, 0.0],
    debt_nc=_N + [4050.0, 3623.3, 2948.0, 3782.0],
    debt_c=_N + [198.5, 121.9, 1805.0, 2065.0],
    lease_nc=_N + [4646.2, 8688.8, 9301.0, 11930.0],
    lease_c=_N + [1190.6, 1591.4, 2024.0, 1774.0],
    deftax=_N + [202.3 + 1883.9 + 59.9 + 0, 210.1 + 3162.6 + 64.7 + 67.4, 327 + 4554 + 66 + 38, 418 + 4077 + 65 + 63],  # pension, maintenance provisions, DTL, other
    pay=_N + [3651.2, 3859.0, 4860.0, 5520.0],
    ocl=None,                                                          # set below: air traffic settlement liabilities + derivatives + tax payable (+ rounding)
    # cash flow (cash = cash + current financial investments): CFO as reported (before interest paid – it is in financing in this company's
    # cash flow); capex = tangible + intangible + pre-delivery payments - asset sales; fin_other = the rest of financing (debt, perpetuals,
    # interest paid, equity, treasury shares) + FX on cash + the movement in financial investments not explained by 'other investing'
    cfo=_N + [2425.7, 5257.5, 6946.0, 7840.0],
    capex=_N + [-29.0 - 19.6 - 825.6 + 72.7, -459.6 - 82.8 - 43.3 + 7.8, -1171 - 76 - 61 + 139, -4946 - 40 - 464 + 530],
    acq=_N + [0.0, 0.0, -1045.0, -2.0],
    div_paid=_N + [0.0, 0.0, 0.0, -950.0],
    fin_other=None,                                                    # set below (DERIVED reconciliation of reported lines)
    volA=SEG_VOL["A"], volB=SEG_VOL["B"], volC=SEG_VOL["C"],
    locA=SEG_LOC["A"], locB=SEG_LOC["B"], locC=SEG_LOC["C"],
    locations=_N + [70, 87, 135, 146],
    ftes=_N + [3871, 4470, 8754, 8992],                                # employees at year end (AR); 2024+ incl. Widerøe
    shares=_N + [934.7, 946.1, 964.3, 1017.7],                         # m, WEIGHTED average (DERIVED: (net profit - perpetual interest) / reported basic EPS);
                                                                       # year-end outstanding 930.0 / 961.8 / 963.9 / 1 052.2 – the 2025 conversion added 91.4m in May-June
    dps=_N + [0.25, 0.60, 0.60, 0.80],                                 # declared for the year (FY2022-24 paid as one NOK 0.90 in Aug 2025)
    price=_N + [7.344, 10.72, 11.00, 17.45],                           # year-end close (Yahoo, adjusted series not used)
)
_ATSL = [2548.5, 3202.5, 4143.0, 4396.0]
_DERL = [21.7, 108.7, 233.0, 167.0]
_TAXP = [13.4, 76.9, 61.0, 107.0]
_TA = [22669.6, 30550.0, 37600.0, 42031.0]                            # reported total assets
_ocl, _fo = [], []
for j in range(4):
    i = j + 3
    ta = sum(HIST[k][i] for k in ("gw", "intang", "ppe", "rou", "other_nca", "inv", "rec", "oca", "cash"))
    tl = sum(HIST[k][i] for k in ("equity", "minority_bs", "debt_nc", "debt_c", "lease_nc", "lease_c", "deftax", "pay"))
    _ocl.append(round(ta - tl, 1))                                    # = ATSL + derivatives + tax payable +/- rounding of the pack (|diff| < 2)
    _ROUND[j] = round(ta - tl - (_ATSL[j] + _DERL[j] + _TAXP[j]), 1)
HIST["ocl"] = _N + _ocl
_CFF_X = [  # financing excl. lease payments and dividends, + FX on cash + (other investing + change in current financial investments)
    (-1561.1 + 1220.9 - 0.0) + 1.0 + (0.0 + 0.0),
    (-2967.4 + 2004.1 - 0.0) + 6.6 + (0.0 + 0.0),
    (-3397 + 2589 - 0.0) + 56 + (-1000 + 1012),
    (-3751 + 2624 + 950) + (-68) + (-1532 + (2625 - 1012)),
]
_cash_open = [7694.8, 7759.0, 9477.9, 9868 + 1012]
for j in range(4):
    i = j + 3
    flows = HIST["cfo"][i] + HIST["capex"][i] + HIST["acq"][i] + HIST["lease_pay"][i] + HIST["div_paid"][i]
    d_cash = HIST["cash"][i] - _cash_open[j]
    _fo.append(round(d_cash - flows, 1))
HIST["fin_other"] = _N + _fo
FIN_OTHER_RECON = [round(a - b, 1) for a, b in zip(_fo, _CFF_X)]     # residual vs the reported lines (cash-flow rounding / fund value changes) – shown in KILDER


def simulate():
    """Return the historical data dict; assert that every balance sheet balances and every cash flow ties (2022-2025)."""
    out = {k: list(v) for k, v in HIST.items()}
    out["rev"] = []
    for i in range(len(YEARS)):
        if i < HIST_START:
            out["rev"].append(None)
            continue
        rev = out["revA"][i] + out["revB"][i] + out["revC"][i]
        ta = sum(out[k][i] for k in ["gw", "intang", "ppe", "rou", "other_nca", "inv", "rec", "oca", "cash"])
        tel = sum(out[k][i] for k in ["equity", "minority_bs", "debt_nc", "debt_c", "lease_nc", "lease_c", "deftax", "pay", "ocl"])
        assert abs(ta - tel) < 0.5, (YEARS[i], ta, tel)
        assert abs(ta - _TA[i - HIST_START]) < 2.5, (YEARS[i], ta, _TA[i - HIST_START])
        if i > HIST_START:
            d_cash = out["cash"][i] - out["cash"][i - 1]
            cf = sum(out[k][i] for k in ["cfo", "capex", "acq", "lease_pay", "div_paid", "fin_other"])
            assert abs(cf - d_cash) < 0.5, (YEARS[i], cf, d_cash)
        ebit = rev + out["cogs"][i] + out["pers"][i] + out["oth"][i] + out["da"][i] + out["rou_dep"][i] + out["special"][i]
        assert abs(ebit - [1502.3, 2232.1, 1873.0, 3732.0][i - HIST_START]) < 2.5, (YEARS[i], ebit)
        out["rev"].append(rev)
    return out


# reported → underlying EBIT (IFRS 16) per year: special items out; the undisclosed delay compensation is still inside
EBIT_REP = {2022: 1502.3, 2023: 2232.1, 2024: 1873.0, 2025: 3732.0}
SPECIAL = {2022: 2106.7, 2023: -35.1, 2024: -291.0, 2025: 1267.0}
REV_REP = {2022: 18869.3, 2023: 25539.3, 2024: 35317.0, 2025: 37646.0}
EBIT_UND = {y: EBIT_REP[y] - SPECIAL[y] for y in EBIT_REP}            # 2022 -604, 2023 2 267, 2024 2 164, 2025 2 465
COMP_UPPER = {2024: 207.0, 2025: 485.0}   # DERIVED upper bound of the undisclosed compensation: short-term leases (AR25 note 16: 484 / 470) less the
                                           # residual of the lease/depreciation line after its disclosed parts (+277 / -15)

# ================================================================================================================
# 2026: nine months reported [Q3-26] + the explicit Q4 2026E
# ================================================================================================================
USDNOK = 9.7518                    # Norges Bank, 27 Nov 2026 (held flat: no currency forecast, EST)
SEKNOK = 0.9533                    # Norges Bank, 27 Nov 2026 (95.33 per 100 SEK)
G9 = dict(rev=30051.0, fuel=-8101.0, pers=-6813.0, airport=-3326.0, handling=-2058.0, maint=-1027.0, oth=-2955.0, other_gl=-197.0, ebitdar=5572.0,
          lease_dep=-3668.0, ebit=1905.0, netfin=-591.0, assoc=-12.0, pbt=1300.0, tax=-379.0, np=921.0, eps=0.88)   # Q1-Q3 2026 sums [Q3-26 note 7 p24]
N9 = dict(rev=24219.0, ask=30174.0, fuel=-7361.0, ebit_x=1641.0, ebit=1373.0 + 0.0, fuel_kt=569.0, lease_dep=-3060.0)  # Norwegian segment 9M (Q1-Q3 sums)
W9 = dict(rev=6076.0, ask=1647.0, fuel=-740.0, ebit_x=461.0, lease_dep=-608.0)                                        # Widerøe 9M
GAIN_2026 = 95.0                   # gain on buying one leased 737-800 (Q2 2026, inside the lease/depreciation line) [Q3-26 note 8 p25]
SPECIAL_9M26 = G9["other_gl"] + GAIN_2026        # -102: ETS 2020 case -733, FX on operating items +490, asset sale +43, other +3, gain +95

# ---- Q4 2026E inputs (each with its evidence)
Q4I = dict(
    ask_n_g=0.02,          # guided +2 % vs Q4 2025 (8 242) [Q3-26 p11]
    rask_n_g=0.01,         # revenue per ASK +1 %: October RASK 0.87 vs 0.85, +2.7 % as the company prints it [TR 2026-10 p1]; 'some fare pressure' in winter and a stronger NOK [Q3-26P p8]
    cask_xf_g=0.005,       # underlying CASK ex fuel +0.5 % y/y: FY guided 'unchanged'; 9M underlying +0.3 % (DERIVED: 0.5075 vs 0.5058)
    ask_w_g=0.03,          # Widerøe: FY +2 % guided, 9M +1.0 % -> Q4 ~+3 %
    rask_w_g=0.02, cask_w_g=0.02,   # Widerøe 9M revenue/ASK +1.4 %, cost/ASK +1.9 % (DERIVED); PSO indexation
    elim=-85.0,            # quarterly intersegment elimination (Q1-Q3 2026: -85, -81, -80)
    netfin=-210.0,         # net financial items incl. lease interest (Q1-Q3: -231, -153, -207); lower interest income after the RCB repayment
    hedge=0.55, hedge_px=759.0,     # Norwegian Q4 2026: 55 % at USD 759/t [TR 2026-10]
    jet_q4=1297.0,         # EST: Oct 1 487, Nov ~1 250 (1-24 Nov 1 287), Dec ~1 153 (Jan-27 Brent 95.44 + crack 50.9) USD/t
)
_Q4_25 = dict(n_rev=6648.0, n_ask=8242.0, n_ebit_x=15.0, n_fuel=-1866.0, n_kt=157.0, w_rev=1971.0, w_ask=518.0, w_ebit_x=98.0, w_fuel=-246.0)  # [Q4-25 p20, p5]

# fuel – the non-price add-on per tonne (into-plane, the Europe vs US Gulf premium, EU ETS, SAF, fuel taxes), DERIVED residual:
#   2025: fuel 8 571 / 722 kt = 11 871 NOK/t; hedged 50 % at USD 771 and 50 % at the USGC average 701 -> 736 x 10.391 = 7 647 -> add-on 4 224
#   9M 2026: 7 361 / 569 kt = 12 937; hedged 48.6 % at 735 (TR 2026-03/06/09) and the rest at ~1 129 (EIA USGC Jan-Sep, EST) -> 938 x 9.55 = 8 955 -> 3 982
ADDON = 4100.0                    # NOK per tonne in 2026 (EST: mean of the two), +2 % a year, + SAF step in 2030
SAF_2030 = 560.0                  # EST: ReFuelEU 2 % -> 6 % in 2030 at the 2025 SAF-jet gap (EASA EUR 1 925 vs 640/t): +EUR 52/t of fuel x EUR/NOK 10.69
BURN26_9M = N9["fuel_kt"] / N9["ask"] * 1000          # tonnes per million ASK: 18.86 (9M 2026); 9M 2025 19.25; Q4 2025 19.05
BURN_Q4 = 157.0 / 8242.0 * 1000 * (BURN26_9M / ((139 + 201 + 226) / 29397.0 * 1000))


def _q4():
    n_ask = _Q4_25["n_ask"] * (1 + Q4I["ask_n_g"])
    n_rev = _Q4_25["n_rev"] / _Q4_25["n_ask"] * (1 + Q4I["rask_n_g"]) * n_ask
    kt = n_ask * BURN_Q4 / 1000
    px = (Q4I["hedge"] * Q4I["hedge_px"] + (1 - Q4I["hedge"]) * Q4I["jet_q4"]) * USDNOK + ADDON
    n_fuel = -kt * px / 1000
    cask_xf25 = (_Q4_25["n_rev"] - _Q4_25["n_ebit_x"] + _Q4_25["n_fuel"]) / _Q4_25["n_ask"]       # 0.578
    n_costxf = -cask_xf25 * (1 + Q4I["cask_xf_g"]) * n_ask
    n_ebit = n_rev + n_fuel + n_costxf
    w_ask = _Q4_25["w_ask"] * (1 + Q4I["ask_w_g"])
    w_rev = _Q4_25["w_rev"] / _Q4_25["w_ask"] * (1 + Q4I["rask_w_g"]) * w_ask
    w_cost = -(_Q4_25["w_rev"] - _Q4_25["w_ebit_x"]) / _Q4_25["w_ask"] * (1 + Q4I["cask_w_g"]) * w_ask
    w_fuel = _Q4_25["w_fuel"] / _Q4_25["w_ask"] * w_ask * (px / (11885.0))          # Widerøe fuel/ASK moved with Norwegian's price per tonne (Q4 2025 11 885)
    w_ebit = w_rev + w_cost
    rev = n_rev + w_rev + Q4I["elim"]
    ebit = n_ebit + w_ebit
    pbt = ebit + Q4I["netfin"]
    tax = -0.22 * pbt
    np_ = pbt + tax
    return dict(n_ask=n_ask, n_rev=n_rev, n_kt=kt, n_fuel=n_fuel, n_costxf=n_costxf, n_ebit=n_ebit, fuel_px=px, w_ask=w_ask, w_rev=w_rev, w_fuel=w_fuel,
                w_cost=w_cost, w_ebit=w_ebit, rev=rev, fuel=n_fuel + w_fuel, ebit=ebit, netfin=Q4I["netfin"], pbt=pbt, tax=tax, np=np_,
                eps=np_ / 1053.73, cask_xf=-n_costxf / n_ask)


Q4E = _q4()
FY26 = dict(rev=G9["rev"] + Q4E["rev"], ebit=G9["ebit"] + Q4E["ebit"], netfin=G9["netfin"] + G9["assoc"] + Q4E["netfin"],
            pbt=G9["pbt"] + Q4E["pbt"], tax=G9["tax"] + Q4E["tax"], np=G9["np"] + Q4E["np"], fuel=G9["fuel"] + Q4E["fuel"],
            n_ask=N9["ask"] + Q4E["n_ask"], n_rev=N9["rev"] + Q4E["n_rev"], w_ask=W9["ask"] + Q4E["w_ask"], w_rev=W9["rev"] + Q4E["w_rev"],
            n_fuel=N9["fuel"] + Q4E["n_fuel"], w_fuel=W9["fuel"] + Q4E["w_fuel"], n_kt=N9["fuel_kt"] + Q4E["n_kt"])
FY26["eps"] = FY26["np"] / 1053.73
FY26["elim"] = FY26["rev"] - FY26["n_rev"] - FY26["w_rev"]
# underlying CASK ex fuel (company definition) 2026E: 9M costs ex fuel = revenue - EBIT excl. other gains - fuel, + the 95 gain
FY26["cask_xf_n"] = ((N9["rev"] - N9["ebit_x"] + N9["fuel"] + GAIN_2026) - Q4E["n_costxf"]) / FY26["n_ask"]
CASK_XF_25 = (30092.0 - (3159.0 - 416.0) - 8571.0 + 858.0) / 37640.0          # 0.5217 – the company's 'underlying 0.52' [Q3-26 p11]

# 2026E pre-IFRS 16 pieces (EST – the split of the lease/depreciation line is annual only)
LEASE_PAY_26 = 2700.0             # EST: 2025 2 624 on a lease book that fell 8 % to 30 Sep (13 704 -> 12 612: FX and the purchased aircraft) but added three MAX
LEASE_INT_26 = 830.0              # EST: Q3 2026 lease interest 209 (Q3-26 p6) x 4 ≈ 836; 2025 844
OWN_DA_26 = 1050.0                # EST: 2025 941 + a full year of the 13 bought 737-800s and two owned MAX
LD_UND_26 = -(G9["lease_dep"] - GAIN_2026) + (1180.0 + 205.0)  # 5 148: 9M 3 763 + Q4E (Norwegian ~Q3's 1 174, Widerøe ~205)
MAINT_26 = LD_UND_26 - (LEASE_PAY_26 - LEASE_INT_26) - OWN_DA_26   # 2 228: maintenance on leased aircraft, RoU above principal, short-term leases
CAPEX_26 = 2350.0                 # EST: base 1 050 + two owned MAX (Q3, Q4) at ~552 + one 737-800 bought in Jun 2026 (~200; price n.d.)
CAPEX_Q4 = 263.0 + 552.0          # Q4 2026E: a quarter of the base + one owned MAX
NWC_Q4_OUT = -716.0               # Q4 seasonal working-capital outflow: CFO less EBITDAR, Q4 2024 -768, Q4 2025 -662 (DERIVED average)
BUYBACK_Q4 = -40.0                # up to 3.0m shares / NOK 45m, 25 Nov-1 Dec 2026 [687354] (for the employee plans)

# ================================================================================================================
# Fuel deck: dated futures curve (27 Nov 2026) – Brent forwards + a crack spread that normalises from today's level
# ================================================================================================================
BBL_T = 7.88                      # barrels per tonne of jet fuel (FORSTAAELSE 4.1: ~7.9; IATA/Platts 7.897)
BRENT_FUT = {"2027-01": 95.44, "2027-02": 90.84, "2027-03": 88.05, "2027-04": 85.94, "2027-05": 84.31, "2027-06": 82.95, "2027-07": 81.73,
             "2027-08": 80.61, "2027-09": 79.58, "2027-10": 78.64, "2027-11": 77.79, "2027-12": 77.02, "2028-01": 76.31, "2028-02": 75.66,
             "2028-03": 75.09, "2028-06": 73.81, "2028-12": 72.08, "2029-06": 71.13, "2029-12": 70.20}     # NYMEX BZ settlements 27 Nov 2026 [YF]
HO_FUT = {"2027-01": 3.6752, "2027-02": 3.6312, "2027-03": 3.5658, "2027-04": 3.4813, "2027-05": 3.4041, "2027-06": 3.3364, "2027-07": 3.2893,
          "2027-08": 3.2487, "2027-09": 3.2140, "2027-10": 3.1797, "2027-11": 3.1344, "2027-12": 3.0779, "2028-01": 3.0214, "2028-02": 2.9641,
          "2028-03": 2.9048, "2028-04": 2.8310, "2028-05": 2.7769, "2028-06": 2.7255, "2028-07": 2.6853, "2028-08": 2.6503, "2028-09": 2.6334,
          "2028-10": 2.6252, "2028-11": 2.6164, "2028-12": 2.6024, "2029-01": 2.5767, "2029-12": 2.4994}   # NY Harbor ULSD USD/gal, 27 Nov 2026 [YF]
JET_SPOT = 1127.0                 # EIA US Gulf Coast jet, 24 Nov 2026: USD 3.397/gal x 331.8 [EIA]; Brent (Dated) 91.80
CRACK_SPOT = 50.9                 # jet crack USD/bbl on 24 Nov 2026 (EST: 3.397 x 42 - 91.80); IATA/Platts global week to 20 Nov: 62.3
CRACK_NORMAL = 20.0               # EST: 2025 average 19.9 (2019 14.6, 2024 17.7) – reached in 2031
EIA_2027 = dict(brent=85.78, jet_gal=3.45, jet_t=1145.0)          # EIA STEO 10 Nov 2026
JET_2025 = 701.0                  # USGC average 2025 (EIA, EST from daily)


def _interp(curve, y):
    """Monthly curve points for year y (linear interpolation between quoted months)."""
    pts = sorted((int(k[:4]) * 12 + int(k[5:]) - 1, v) for k, v in curve.items())
    out = []
    for m in range(1, 13):
        t = y * 12 + m - 1
        lo = max((p for p in pts if p[0] <= t), default=pts[0])
        hi = min((p for p in pts if p[0] >= t), default=pts[-1])
        out.append(lo[1] if hi[0] == lo[0] else lo[1] + (hi[1] - lo[1]) * (t - lo[0]) / (hi[0] - lo[0]))
    return sum(out) / 12


BRENT_Y = {y: _interp(BRENT_FUT, y) for y in (2027, 2028, 2029)}
_HO_CRACK = {y: _interp(HO_FUT, y) * 42 - BRENT_Y[y] for y in (2027, 2028, 2029)}
_HO_FRONT = HO_FUT["2027-01"] * 42 - BRENT_FUT["2027-01"]            # 58.9 USD/bbl
JET_CRACK = {y: CRACK_SPOT * _HO_CRACK[y] / _HO_FRONT for y in (2027, 2028, 2029)}   # today's jet crack moved with the ULSD futures crack
JET_CRACK[2030] = JET_CRACK[2029] + (CRACK_NORMAL - JET_CRACK[2029]) / 2
for y in (2031, 2032, 2033):
    JET_CRACK[y] = CRACK_NORMAL
for y in (2030, 2031, 2032, 2033):
    BRENT_Y[y] = BRENT_FUT["2029-12"]                                 # last quoted contract held flat in nominal terms (EST)
JET_BASE = {y: (BRENT_Y[y] + JET_CRACK[y]) * BBL_T for y in range(2027, 2034)}
JET_FWD_2027 = (BRENT_Y[2027] + CRACK_SPOT) * BBL_T                  # Brent futures + today's crack held (no normalisation) – the audit's 'forward'
JET_BEAR = {y: JET_SPOT for y in range(2027, 2034)}                  # fuel stays near today's level (spot held, nominal)
JET_BULL = {y: (BRENT_Y[y] + c) * BBL_T for y, c in zip(range(2027, 2034), [38.0, 22.0, 20.0, 20.0, 20.0, 20.0, 20.0])}  # crack normalises by 2028
HEDGE_27 = dict(n_share=(0.25 + 0.18) / 2, n_px=660.5)               # Norwegian H1 2027 25 % at 661, H2 18 % at 660 USD/t [TR 2026-10]

# ================================================================================================================
# The fleet (Norwegian): Boeing order, deliveries, financing and the lease book (EST where stated)
# ================================================================================================================
COMMIT = {2026: 1093.0, 2027: 8295.0, 2028: 7874.0, 2029: 7113.0, 2030: 11822.0, 2031: 6813.0}   # NOKm, aircraft + engines [Q3-26 note 13 p28]
DELIV = {2026: 2, 2027: 10, 2028: 15, 2029: 14, 2030: 21, 2031: 13}   # EST: 75 remaining; 49 MAX by summer 2027, 64 by summer 2028 [Q3-26P p19]
RETIRE_LEASED_800 = {2027: 8, 2028: 12, 2029: 9, 2030: 12}             # EST: 737-800s 59 -> 51 (summer 2027) -> 39 (summer 2028) [Q3-26P p19] -> 0 leased
RETIRE_OWNED_800 = {2030: 3, 2031: 10, 2032: 5}                        # EST: the 18 owned 737-800s sold last
OWNED_SHARE = 0.50                # EST: of the first 25 deliveries 13 owned, 12 SLB [Q4-24 p2]; Q3 2026: 1 owned, 2 SLB [Q3-26 p9-10]
MAX_PRICE = (43010.0 - 11 * 146.0) / 75                                # 552 NOKm per aircraft incl. escalation (EST: commitments less 11 spare engines at ~USD 15m)
LEASE_800 = 2624.0 / 87                                                # 30.2 NOKm a year per leased aircraft (DERIVED: 2025 lease payments / 87 leased)
LEASE_RATE_MAX = MAX_PRICE * (1 - 0.5 / 1.069 ** 12) * 0.069 / (1 - 1.069 ** -12)   # 53.5: annuity at the 6.9 % IBR of 2025, 12 years, 50 % residual (EST)
DA_LIFE = 25.0                    # EST (review 30 Nov, F23): one economic life for owned and leased aircraft – 25 years to a 15 % residual (the SLB rent
DA_RESID = 0.15                   # assumes ~50 % after 12 years, consistent with straight-line to 15 % over 25 years: 1 - 0.85 x 12/25 = 59 %)
LINT_SH = 0.31                    # interest share of lease payments (2025: 844 / 2 624 = 32 %)
FLEET0 = dict(max=41, b800=59)    # EST year-end 2026 (39 MAX + two Q4 deliveries; 59 737-800s at 30 Sep 2026)


def _fleet(owned_share=OWNED_SHARE):
    """Year-end fleet, MAX share, lease payments, owned D&A and fleet capex 2026E-2033E (airline incl. Widerøe; NOKm)."""
    yrs = list(range(2026, 2034))
    mx, b8 = [FLEET0["max"]], [FLEET0["b800"]]
    lease, da, cap = [LEASE_PAY_26], [OWN_DA_26], [CAPEX_26]
    base_capex = OWN_DA_26                                            # maintenance capex on the owned fleet, engines, IT ≈ the 2026 depreciation of the base
    for i, y in enumerate(yrs[1:], start=1):
        d = DELIV.get(y, 0)
        slb, own = d * (1 - owned_share), d * owned_share
        slb_prev = DELIV.get(y - 1, 0) * (1 - owned_share) if y > 2027 else 1.0     # 2026: one of the two Q4 deliveries in SLB (EST)
        r8 = RETIRE_LEASED_800.get(y, 0)
        r8_prev = RETIRE_LEASED_800.get(y - 1, 0)
        l = lease[-1] + LEASE_RATE_MAX * (0.5 * slb + 0.5 * slb_prev) - LEASE_800 * (0.5 * r8 + 0.5 * r8_prev) + (50.0 if y == 2028 else 0.0)
        # (2028: two leased Embraer E195-E2 for Widerøe [686540], EST NOK 25m each)
        if y <= 2031:
            fcap = COMMIT[y] * owned_share
        else:
            fcap = owned_share * (4.6 + 2.3) * MAX_PRICE * 1.02 ** (y - 2031)   # EST replacement (25-year life of ~115 aircraft) + 2 % growth
            # the sale-and-leaseback share of those aircraft adds rent (the first edition gave the SLB half of 2032-33 replacements for free – review fix)
            r_now = (1 - owned_share) * (4.6 + 2.3)
            r_prev = r_now if y > 2032 else 0.0
            l += LEASE_RATE_MAX * 1.02 ** (y - 2031) * (0.5 * r_now + 0.5 * r_prev)
        lease.append(l)
        cap.append(base_capex * 1.02 ** i + fcap)
        mx.append(mx[-1] + d)
        b8.append(b8[-1] - r8 - RETIRE_OWNED_800.get(y, 0))
    # owned D&A: the base grows 2 % a year; every year's fleet capex is depreciated over DA_LIFE from the year after (half in the year of delivery)
    fcaps = [0.0] + [c - OWN_DA_26 * 1.02 ** i for i, c in enumerate(cap) if i > 0]
    da = []
    for i in range(8):
        dep_new = (sum(fcaps[j] for j in range(1, i)) + 0.5 * fcaps[i]) * (1 - DA_RESID) / DA_LIFE if i else 0.0
        da.append(OWN_DA_26 * 1.02 ** i + dep_new)
    sh = []
    for i in range(8):
        prev_mx = 39 if i == 0 else mx[i - 1]
        prev_b8 = 60 if i == 0 else b8[i - 1]
        avg_mx = (prev_mx + mx[i]) / 2
        avg_tot = (prev_mx + prev_b8 + mx[i] + b8[i]) / 2
        sh.append(avg_mx / avg_tot)
    return dict(years=yrs, max=mx, b800=b8, lease=lease, da=da, capex=cap, max_share=sh)


FLEET = _fleet()
EFF_PER_PP = 0.0025               # fuel burn per ASK -0.25 % per pp of MAX share (EST; DERIVED 2023-2026: -5.5 % for +17pp = -0.32 %/pp incl. stage length)

# ================================================================================================================
# Scenarios: stories with fuel, unit revenue and capacity paths
# ================================================================================================================
SCN = {
    # Unit revenue (review 30 Nov, F6/F7): last year x (1 + 2 % inflation + the long-run real drift) + the same-year share of the change in fuel cost per ASK
    # + (base only) the rest of that change one year later – full pass-through with a lag. Nothing is solved year by year: the terminal margin is earned.
    # The one long-run drift (DRIFT, below) is set once so the base reaches the central 5.5 % and is then held fixed in every scenario and what-if.
    "base": dict(jet=JET_BASE, ask=[0.05, 0.04, 0.035, 0.03, 0.03, 0.025, 0.02],       # 2027 guided ~+5 % [Q3-26 p11]; fleet 100 -> 103 (2028) -> ~115
                 infl=0.02,
                 passthru=0.5, lag=0.5,  # half of the change in fuel per ASK in the year, the other half the year after (EST; 2026 evidence ~33 % in-year)
                 cask_na=[0.010] + [0.020] * 6,   # non-aircraft unit cost ex fuel: +1 % 2027 (Program X tail ~NOK 350m: >1 250 run-rate vs ~900 realised in 2026), then +2 %
                 w_ask=[-0.03] + [0.01] * 6, w_rask=0.025, w_cask=0.025,
                 nltg_g=[0.025] * 7, nltg_m=[0.045] * 7),   # NLTG at its LTM margin held flat (the company's +2pp is the bull case); LTM revenue +2.5 %
    "bear": dict(jet=JET_BEAR, ask=[0.05, 0.05, 0.05, 0.03, 0.03, 0.025, 0.02],         # capacity grows ~5 % for three years while SAS/AF-KLM compete
                 infl=0.02, real_fare=[-0.01, -0.01, 0, 0.005, 0.005, 0, 0],           # fare pressure: -1 % real in 2027-28, half won back in 2030-31 as growth slows
                 passthru=0.3, lag=0.5,  # partial pass-through in the year (the 2026 evidence), 80 % in the end – a fifth of the fuel rise is never recovered
                 cask_na=[0.025] * 3 + [0.02] * 4,   # wages ~4 %, airport charges up (Avinor 2027 not published), no further Program X – for three years
                 w_ask=[-0.03] + [0.0] * 6, w_rask=0.02, w_cask=0.03,
                 nltg_g=[0.0] + [0.02] * 6, nltg_m=[0.035] * 7),   # NLTG flies the same fuel (Sunclass) and sells the same holidays: 1pp below LTM
    "bull": dict(jet=JET_BULL, ask=[0.05, 0.04, 0.035, 0.03, 0.03, 0.025, 0.02], infl=0.02,
                 passthru=0.25, lag=0.5,  # fuel falls along the curve faster than fares: a quarter of the fall is kept for good
                 cask_na=[0.005] + [0.015] * 6,
                 w_ask=[-0.03] + [0.01] * 6, w_rask=0.025, w_cask=0.02,
                 nltg_g=[0.04] + [0.03] * 6, nltg_m=[0.065] * 7),            # the company's +2pp delivered from 2027 [NLTG-P p17]
}
TERM_CENTRAL = 0.055              # the central airline terminal EBIT margin (IFRS 16): the clean 2024-LTM record after the compensation upper bound
                                  # (2024 5.5 %, 2025 5.3 %, LTM 5.5 %); range 5.0-6.5 % as what-ifs (review 30 Nov, advisor's decision 3)
PROB = dict(bear=0.30, base=0.50, bull=0.20)
# NLTG (SEK m; Swedish GAAP, adjusted, unaudited management accounts, fiscal year Oct-Sep) [NLTG-P p19, p29-30]
NLTG = dict(rev_ltm=16995.0, ebitda=1024.0, ebita=768.0, ebit=576.0, np=517.0, amort=192.0, da_ex_gw=1024.0 - 768.0,
            lease_cash=1650.0,    # IFRS 16: opex -SEK 1.6-1.7bn (mid-point) [NLTG-P p29]
            lease_int=400.0,      # IFRS 16: interest +~SEK 400m [NLTG-P p29]
            atsl=2345.0,          # air traffic settlement liabilities (customer prepayments) Dec 2025 [NLTG-P p30]
            net_cash=1492.0 - 267.0, tax=0.206)
NLTG["nwc_pct"] = -NLTG["atsl"] / NLTG["rev_ltm"]                     # -13.8 % of revenue (EST: prepayments only)

DEAL = dict(cash_sek=3500.0 * (1 + 0.035 * 2 / 12),   # SEK 3.5bn + 3.5 % p.a. from 1 Nov 2026 to closing (31 Dec 2026, EST) [EGM-07 p4]
            shares=300.0, extra_shares_max=30.0, vwap_strike=17.0, price=13.235)
DEAL["cash_nok"] = DEAL["cash_sek"] * SEKNOK                          # 3 356
DEAL["net_cash_acq"] = NLTG["net_cash"] * SEKNOK                      # 1 168 (EST: SGAAP net cash at YE2025 as the closing estimate)
DEAL["share_value"] = DEAL["shares"] * DEAL["price"]                  # 3 971 (EST: issued at the close before closing; today's price)
DEAL["acq"] = DEAL["cash_nok"] + DEAL["share_value"] - DEAL["net_cash_acq"]   # enterprise value paid excl. leases
DEAL["nibd_add"] = DEAL["cash_nok"] - DEAL["net_cash_acq"]            # +2 188 to NIBD at closing


def _build(name="base", deal=True, owned_share=OWNED_SHARE, over=None, fix_rev=None):
    """Unit build 2026E-2033E. Returns segment lines, the group lines and everything the workbook drivers are derived from."""
    p = dict(SCN[name])
    p.update(over or {})
    fl = _fleet(owned_share)
    yrs = list(range(2026, 2034))
    n = {k: [] for k in ("ask", "rask", "rev", "burn", "kt", "fuel_t", "fuel", "cask_na", "na", "fuel_ask")}
    w = {k: [] for k in ("ask", "rask", "rev", "fuel", "cost_xf", "ebit")}
    # ---- 2026E = 9M + Q4E
    n["ask"].append(FY26["n_ask"]); n["rev"].append(FY26["n_rev"]); n["rask"].append(FY26["n_rev"] / FY26["n_ask"])
    n["kt"].append(FY26["n_kt"]); n["burn"].append(FY26["n_kt"] / FY26["n_ask"] * 1000); n["fuel"].append(-FY26["n_fuel"])
    n["fuel_t"].append(-FY26["n_fuel"] / FY26["n_kt"] * 1000); n["fuel_ask"].append(-FY26["n_fuel"] / FY26["n_ask"])
    ac26 = LD_UND_26
    n_na26 = FY26["cask_xf_n"] * FY26["n_ask"] - ac26 * 0.84            # Norwegian's share of the fleet cost 84 % (2026E: 4 335 of 5 148, EST)
    n["na"].append(n_na26); n["cask_na"].append(n_na26 / FY26["n_ask"])
    w_cost26 = (W9["rev"] - W9["ebit_x"] + W9["fuel"]) + (-Q4E["w_cost"] + Q4E["w_fuel"])    # Widerøe costs ex fuel 2026E (positive): 9M 4 875 + Q4E
    w["ask"].append(FY26["w_ask"]); w["rev"].append(FY26["w_rev"]); w["rask"].append(FY26["w_rev"] / FY26["w_ask"])
    w["fuel"].append(-FY26["w_fuel"]); w["cost_xf"].append(w_cost26 - ac26 * 0.16); w["ebit"].append(None)
    elim = [FY26["elim"]]
    jet = p["jet"]
    dfa_prev = 0.0
    for i, y in enumerate(yrs[1:], start=1):
        # ---- Norwegian: capacity, fuel, unit revenue
        ask = n["ask"][-1] * (1 + p["ask"][i - 1])
        burn = n["burn"][0] * (1 - EFF_PER_PP * (fl["max_share"][i] - fl["max_share"][0]) * 100)
        kt = ask * burn / 1000
        h, hp = (HEDGE_27["n_share"], HEDGE_27["n_px"]) if y == 2027 else (0.0, 0.0)
        addon = ADDON * 1.02 ** i + (SAF_2030 * 1.02 ** (y - 2030) if y >= 2030 else 0.0)
        fuel_t = (h * hp + (1 - h) * jet[y]) * USDNOK + addon
        fuel = kt * fuel_t / 1000
        fa = fuel / ask
        infl = p["infl"] + p.get("drift", 0.0) + (p.get("real_fare") or [0] * 7)[i - 1]
        dfa = fa - n["fuel_ask"][-1] * (1 + p["infl"])                 # this year's change in fuel cost per ASK beyond inflation
        rask = n["rask"][-1] * (1 + infl) + p["passthru"] * dfa + p.get("lag", 0.0) * dfa_prev
        dfa_prev = dfa
        cna = n["cask_na"][-1] * (1 + p["cask_na"][i - 1])
        for k, v in (("ask", ask), ("burn", burn), ("kt", kt), ("fuel_t", fuel_t), ("fuel", fuel), ("fuel_ask", fa), ("rask", rask), ("cask_na", cna)):
            n[k].append(v)
        n["rev"].append(ask * rask)
        n["na"].append(ask * cna)
        # ---- Widerøe: ASK x unit revenue (incl. PSO), unit cost ex fuel, fuel per ASK moved with Norwegian's price per tonne
        wa = w["ask"][-1] * (1 + p["w_ask"][i - 1])
        w["ask"].append(wa)
        w["rask"].append(w["rask"][-1] * (1 + p["w_rask"]))
        w["rev"].append(wa * w["rask"][-1])
        w["fuel"].append(w["fuel"][-1] / w["ask"][-2] * wa * fuel_t / n["fuel_t"][-2])
        w["cost_xf"].append(w["cost_xf"][-1] / w["ask"][-2] * wa * (1 + p["w_cask"]))
        w["ebit"].append(None)
        elim.append(elim[-1] * 1.02)
    # ---- the fleet cost (IFRS 16 basis, airline): RoU depreciation (≈ lease payments less interest) + owned D&A + maintenance & other
    lease = list(fl["lease"])
    lint = [LEASE_INT_26] + [l * LINT_SH for l in lease[1:]]
    da = list(fl["da"])
    ask_tot = [a + b for a, b in zip(n["ask"], w["ask"])]
    maint = [MAINT_26 * (ask_tot[i] / ask_tot[0]) * 1.02 ** i for i in range(8)]
    fleet_cost = [(l - li) + d + m for l, li, d, m in zip(lease, lint, da, maint)]
    # ---- airline EBIT (IFRS 16, underlying) – earned, not solved (the 2031-33 convergence of the first edition is removed)
    a_rev = [a + b + e for a, b, e in zip(n["rev"], w["rev"], elim)]   # (the elimination is revenue and cost alike: no EBIT effect)
    a_ebit = [ar - e - nf - nn - wf - wc - fc for ar, e, nf, nn, wf, wc, fc in zip(a_rev, elim, n["fuel"], n["na"], w["fuel"], w["cost_xf"], fleet_cost)]
    A_EBIT_CALC26 = a_ebit[0]                                           # the build's own 2026E (check against the reported 9M + Q4E)
    a_ebit[0] = FY26["ebit"] - SPECIAL_9M26                           # 2026E = 9M + Q4E exactly (underlying)
    if fix_rev is not None:                                             # financing what-ifs: the base case's fares, only costs and capex change
        n["rev"] = list(fix_rev)
        n["rask"] = [r / a for r, a in zip(n["rev"], n["ask"])]
        a_rev = [a + b + e for a, b, e in zip(n["rev"], w["rev"], elim)]
        a_ebit = [ar - e - nf - nn - wf - wc - fc for ar, e, nf, nn, wf, wc, fc in zip(a_rev, elim, n["fuel"], n["na"], w["fuel"], w["cost_xf"], fleet_cost)]
        a_ebit[0] = FY26["ebit"] - SPECIAL_9M26
    # ---- NLTG (from 2027E, NOK at SEK/NOK held flat)
    c = {k: [0.0] * 8 for k in ("rev", "ebita", "da", "lease", "lint", "capex", "nwc_chg")}
    if deal:
        r = NLTG["rev_ltm"]
        for i in range(1, 8):
            r *= 1 + p["nltg_g"][i - 1]
            rn = r * SEKNOK
            c["rev"][i] = rn
            c["ebita"][i] = rn * p["nltg_m"][i - 1]
            c["da"][i] = rn * NLTG["da_ex_gw"] / NLTG["rev_ltm"]
            c["capex"][i] = c["da"][i]                                   # EST: asset-light (hotels and aircraft leased); capex ≈ D&A
            c["lease"][i] = NLTG["lease_cash"] * SEKNOK * r / NLTG["rev_ltm"]
            c["lint"][i] = NLTG["lease_int"] * SEKNOK * r / NLTG["rev_ltm"]
            prev = (NLTG["rev_ltm"] * SEKNOK) if i == 1 else c["rev"][i - 1]
            c["nwc_chg"][i] = NLTG["nwc_pct"] * (rn - prev)              # prepayments grow with revenue (cash in); the acquired base is in the price
    # ---- group (pre-IFRS 16 workbook lines)
    rev = [a + b for a, b in zip(a_rev, c["rev"])]
    fuel = [nf + wf for nf, wf in zip(n["fuel"], w["fuel"])]
    a_ebit_adj = [e - li for e, li in zip(a_ebit, lint)]
    ebit_adj = [a + b for a, b in zip(a_ebit_adj, c["ebita"])]
    lease_g = [a + b for a, b in zip(lease, c["lease"])]
    lint_g = [a + b for a, b in zip(lint, c["lint"])]
    da_g = [a + b for a, b in zip(da, c["da"])]
    capex = [a + b for a, b in zip(fl["capex"], c["capex"])]
    ebitda = [e + l + d for e, l, d in zip(ebit_adj, lease_g, da_g)]   # workbook EBITDA (IFRS 16, after maintenance on leased aircraft)
    # tax (P&L): 22 % on the airline, 20.6 % on NLTG; cash tax is lower while the loss carry-forwards last – valued in the EV bridge (TAXLOSS)
    a_pbt_x = [e for e in a_ebit_adj]                                    # before net financial items excl. leases (added in the workbook)
    c_pbt = [e for e in c["ebita"]]
    tax = [None] + [(0.22 * a + NLTG["tax"] * b) / (a + b) if (a + b) else 0.22 for a, b in zip(a_pbt_x[1:], c_pbt[1:])]
    # NWC: airline -15 % of revenue (2023-2025: -14.4 / -13.9 / -15.2 %, DERIVED); NLTG only its change (the acquired base is in the price)
    a_nwc_pct = -0.15
    return dict(name=name, deal=deal, p=p, fleet=fl, years=yrs, n=n, w=w, c=c, elim=elim, a_rev=a_rev, a_ebit=a_ebit, a_ebit_adj=a_ebit_adj,
                rev=rev, fuel=fuel, ebit_adj=ebit_adj, ebitda=ebitda, lease=lease_g, lint=lint_g, da=da_g, capex=capex, tax=tax,
                a_nwc_pct=a_nwc_pct, fleet_cost=fleet_cost, maint=maint, a_lease=lease, a_lint=lint, a_da=da,
                ebit_ifrs=[a + b for a, b in zip(a_ebit, c["ebita"])], a_ebit_calc26=A_EBIT_CALC26)   # (NLTG at its pre-IFRS 16 EBITA; workbook EBIT adds the lease interest)


def _solve_drift(target, name="base", **kw):
    """The one long-run real unit-revenue drift (a year, 2027E-2033E) at which the airline's own build reaches `target` EBIT margin in 2033E."""
    lo, hi = -0.03, 0.03
    for _ in range(60):
        mid = (lo + hi) / 2
        over = dict(kw.pop("over", {}) if False else {}, drift=mid)
        b = _build(name, over=over, **kw)
        m = b["a_ebit"][7] / b["a_rev"][7]
        lo, hi = (mid, hi) if m < target else (lo, mid)
    return round((lo + hi) / 2, 6)


DRIFT = _solve_drift(TERM_CENTRAL)
for _k in SCN:
    SCN[_k]["drift"] = DRIFT       # set once on the base, held fixed: fuel, costs and SAF after 2030 now move the terminal margin in every scenario


# ================================================================================================================
# Market data, the EV bridge and the balance sheet of 30 Sep 2026
# ================================================================================================================
BS_Q3 = dict(cash=11222.0, fin_inv=37.0, ac_fin=4688.0, other_debt=20.0, leases=12612.0, equity=9209.0, atsl=5878.0, deriv_a=1727.0, dta=1337.0)  # [Q3-26 p14, notes 9-10]
SHARES = 1053.73                  # m: 1 055 238 919 issued [Q3-26 note 11] less 1 509 242 treasury [687354]
STUB = 34 / 365                   # 27 Nov -> 31 Dec 2026, as the workbook computes it (Inputs stub)


def _wacc_inputs():
    return dict(rf=0.04165, erp=0.050, size=0.0, specific=0.0, spread=0.020, target_dv=0.20, blume=1)


WACC_INPUTS = _wacc_inputs()
# rf = Norwegian 10-year government bond 26 Nov 2026 (Norges Bank GOVT_GENERIC_RATES; 27 Nov not yet published on 29 Nov): 4.165 %; the 3-month
# average (27 Aug-26 Nov, 66 observations) 4.460 % is the sensitivity. ERP 5.0 % (PwC/NFF 2025 median). Size premium 0 %: market cap NOK 13.9bn
# (pro forma 17.9bn) > NOK 5bn – ANALYSE.md 1.2 as written. Spread 200bp: aircraft financing at 5.9 % effective (AR25 note 26) ≈ rf + 1.75pp; the SEK
# bond's coupon is not known yet. Target D/(D+E) 20 % EXCLUDING leases (the lease basis): gross financial debt NOK 4.7bn + the planned SEK 2.5bn bond
# ≈ NOK 7bn against a pro forma market cap of ~NOK 18bn (28 %) and rising with owned deliveries, but net of cash ~0 – 20 % sits between; 10-30 % in the range.
# 'specific' = the lease-intensity adjustment to beta (LEASE_BETA below, review 30 Nov): not a size or risk premium.

# Peers [YF 27 Nov 2026; regression betas: weekly log returns 6 Dec 2021-23 Nov 2026 (n = 260) on each home index]. mcap, EV (incl. leases:
# market cap + total debt incl. leases - cash) in NOKm at EUR 10.702, GBP 12.770. EV/EBIT = EV incl. leases / trailing IFRS 16 operating profit
# (Yahoo operating margin x revenue), shown only between 2x and 25x (easyJet 73x on a seasonal trailing EBIT, Jet2 0.1x because its cash holds
# customer prepayments, Wizz negative); P/E shown only between 0 and 50x. D/E = total debt EXCLUDING lease liabilities / market cap (quarterly
# balance sheet; Lufthansa and Finnair: leases from the 2025 annual balance sheet).
PEERS = [  # name, country, mcap, ev, evs(3), evebitda(3), evebit(3), pe(3), ebit margin, growth, raw beta, D/E (ex leases), tax
    ("Ryanair", "IE", 280690, 259523, (1.53, None, None), (None, None, None), (12.7, None, None), (14.8, 17.1, None), 0.121, 0.040, 1.171, 0.017, 0.125),
    ("easyJet", "UK", 65864, 62442, (0.46, None, None), (None, None, None), (None, None, None), (None, 12.0, None), 0.006, 0.032, 1.317, 0.358, 0.25),
    ("Wizz Air", "UK/HU", 14755, 70236, (1.07, None, None), (None, None, None), (None, None, None), (None, None, None), -0.047, 0.199, 1.781, 0.299, 0.09),
    ("Jet2", "UK", 28274, 388, (None, None, None), (None, None, None), (None, None, None), (7.1, 7.8, None), 0.040, 0.054, 1.202, 0.416, 0.25),
    ("IAG", "UK/ES", 245419, 295633, (0.82, None, None), (None, None, None), (5.9, None, None), (7.9, 7.6, None), 0.138, 0.045, 1.472, 0.304, 0.25),
    ("Lufthansa", "DE", 112666, 175744, (0.39, None, None), (None, None, None), (13.5, None, None), (10.9, 7.0, None), 0.029, 0.093, 1.259, 1.102, 0.30),
    ("Air France-KLM", "FR", 38900, 142646, (0.38, None, None), (None, None, None), (6.0, None, None), (2.9, 2.9, None), 0.064, 0.076, 1.431, 1.355, 0.258),
    ("Finnair", "FI", 11301, 10947, (0.30, None, None), (None, None, None), (5.1, None, None), (7.8, 20.1, None), 0.058, 0.142, 1.252, 0.912, 0.20),
]
PEER_GROUPS = {"Low-cost and leisure airlines": ["Ryanair", "easyJet", "Wizz Air", "Jet2"],
               "Network airlines": ["IAG", "Lufthansa", "Air France-KLM", "Finnair"]}
NAS_BETA = dict(beta=0.380, se=0.195, n=260, r2=0.014, beta_2y=-0.209, se_2y=0.265, n_2y=105, index="OSEBX",
                note="weekly log returns 6 Dec 2021-23 Nov 2026 vs OSEBX [YF]; R² 1 % – not used (the share trades on fuel and its own news, not the index)")
PEER_MARGINS = {  # statutory EBIT margin, median of non-Covid fiscal years (FY2020-21 excluded; FY2022 excluded for Mar/Sep/Oct year-ends) [PEERS]
    "Ryanair": (0.153, "FY15-FY26"), "easyJet": (0.076, "FY15-FY25"), "Wizz Air": (0.129, "FY15-FY26"), "Jet2": (0.062, "FY15-FY26"),
    "IAG": (0.119, "FY17-FY25"), "Lufthansa": (0.052, "FY15-FY25"), "Air France-KLM": (0.045, "FY15-FY25"), "Finnair": (0.052, "FY15-FY25"),
    "SAS (to 2023)": (0.050, "FY15-FY23")}
PEER_MARGINS_IFRS16 = {  # review 30 Nov (F21): like-for-like IFRS 16 years only – Dec year-ends FY2019 and FY2022-25; March/Sept/Oct year-ends FY2023+
    "Ryanair": (0.143, "FY23-FY26"), "easyJet": (0.063, "FY23-FY25"), "Wizz Air": (0.028, "FY23-FY26"), "Jet2": (0.065, "FY23-FY26"),
    "IAG": (0.119, "FY19, FY22-25"), "Lufthansa": (0.051, "FY19, FY22-25"), "Air France-KLM": (0.047, "FY19, FY22-25"), "Finnair": (0.037, "FY19, FY22-25")}
# (SAS FY2023 -6.4 %, one IFRS 16 year, left out.) The first edition's PEER_MARGINS above mix pre-IFRS 16 years (2015-2018/19: rent in opex, so EBIT
# lower than on IFRS 16) with IFRS 16 years; kept for the record.
TERMINAL_EVIDENCE = dict(
    own={y: EBIT_UND[y] / REV_REP[y] for y in EBIT_UND},
    ltm=(1926.0 + 733.0 - 444.0 - 95.0) / 38573.0,                    # LTM Q3 2026 underlying: EBIT 1 926 + ETS 733 - other gains ex ETS 444 - gain 95 (DERIVED)
    peer_median=statistics.median([v[0] for v in PEER_MARGINS_IFRS16.values()]),
    clean={2024: (2164.0 - 207.0) / 35317.0, 2025: (2465.0 - 485.0) / 37646.0},   # underlying less the compensation upper bound (5.5 % / 5.3 %)
    nordic=statistics.median([PEER_MARGINS_IFRS16[k][0] for k in ("Finnair", "Lufthansa", "Air France-KLM")]))


def _wacc(inp=None, peers=None):
    w = inp or WACC_INPUTS
    pl = peers or PEERS
    bu = statistics.median([(0.67 * pz[10] + 0.33) / (1 + (1 - pz[12]) * pz[11]) for pz in pl])
    dv = w["target_dv"]
    bl = bu * (1 + (1 - 0.22) * dv / (1 - dv))
    ke = w["rf"] + bl * w["erp"] + w["size"] + w["specific"]
    return (1 - dv) * ke + dv * (w["rf"] + w["spread"]) * (1 - 0.22), ke, bu, bl


PEER_LEASE_E = {"Ryanair": 1520 / 280690, "easyJet": 12706 / 65864, "Wizz Air": 75529 / 14755, "Jet2": 8960 / 28274, "IAG": 73919 / 245419,
                "Lufthansa": 37018 / 112666, "Air France-KLM": 117819 / 38900, "Finnair": 8162 / 11301}   # lease liabilities / market cap [YF balance sheets]


def _lease_beta():
    """Review 30 Nov (F2), the advisor's fallback: keep leases as an operating cost but give Norwegian the beta its own lease intensity implies.
    Peers unlevered INCLUDING lease liabilities (Blume-adjusted raw beta / (1 + 0.78 x (debt + leases) / equity)), median; relevered for Norwegian's
    lease liabilities / equity (pro forma: 12 612 + NLTG's SEK 5 344m x 0.9533 over 1 353.7m shares x 13.235) to an ex-lease asset beta; then the
    case's own D/V 20 % (financial debt). The difference to the template's ex-lease peer median enters as the 'specific' premium (a lease-intensity
    adjustment, shown line by line in the report)."""
    bu_incl = statistics.median([(0.67 * pz[10] + 0.33) / (1 + 0.78 * (pz[11] + PEER_LEASE_E[pz[0]])) for pz in PEERS])
    le = (BS_Q3["leases"] + 5344.0 * SEKNOK) / (13.235 * (SHARES + 300.0))
    bu_ex = bu_incl * (1 + 0.78 * le)
    w = WACC_INPUTS
    dv = w["target_dv"]
    bl = bu_ex * (1 + 0.78 * dv / (1 - dv))
    _, ke0, bu0, bl0 = _wacc(dict(w, specific=0.0))
    ke = w["rf"] + bl * w["erp"]
    return dict(bu_incl=bu_incl, le=le, bu_ex=bu_ex, bl=bl, ke=ke, ke_template=ke0, bu_template=bu0, specific=ke - ke0)


LEASE_BETA = _lease_beta()
WACC_INPUTS["specific"] = round(LEASE_BETA["specific"], 5)
_W0 = _wacc()
TERMINAL = dict(tg=0.020, ronic=round(_W0[0], 4), tax=0.22, exit=5.0)
# g 2.0 % (PwC/NFF median; Norges Bank's target). RONIC = WACC: an airline earns no excess return on new capital in perpetuity – capacity is
# added by every carrier, slots are the only barrier and they protect today's routes, not new growth; through-cycle returns in the sector sit at or
# below the cost of capital (peer margins above). Exit 5.0x EV/EBITDAaL is a cross-check only.
COST_CAPITAL = dict(pers_fixsh=0.0, oth_fixsh=0.0, central=0.0, lev_t=1.5, bb_on=0, bb_g=0.05)
# Fixed shares 0: the unit build already holds the cost structure (costs per ASK and the fleet), the workbook takes each cost line as a share of revenue.
ENGINE = dict(rev_mode=1, ramp=(0.35, 0.75, 0.95), util_tol=0.15)


def _tax_loss_value(b=None, wacc=None):
    """EST: present value of the cash tax saved by the Norwegian loss carry-forwards (valued at realisable value: used against the airline's
    taxable profit in the base build). Tax effect of losses carried forward at YE2025: Norway 1 367, Ireland 128, Spain 84 (AR25 note 12 p139) –
    the Irish and Spanish losses are valued at nil (no taxable profit in those entities is visible). 2026 use: 22 % x 2026E PBT."""
    b = b or _build("base")
    w = wacc or _W0[0]
    pool = 1367.0 - 0.22 * max(0.0, FY26["pbt"])
    pv, used = 0.0, []
    for i in range(1, 8):
        pbt = b["a_ebit_adj"][i] - 0.0                                  # airline taxable profit proxy: EBIT adj. (net financial items ~0)
        u = min(pool, max(0.0, 0.22 * pbt))
        pool -= u
        used.append(u)
        pv += u / (1 + w) ** (STUB + i - 0.5)
    return dict(pv=pv, used=used, left=pool, start=1367.0 - 0.22 * max(0.0, FY26["pbt"]))


TAXLOSS = _tax_loss_value()


def _q4_bridge():
    """30 Sep 2026 -> 31 Dec 2026E net interest-bearing debt excl. leases (positive = net debt). Every item shown."""
    nibd_q3 = BS_Q3["ac_fin"] + BS_Q3["other_debt"] - BS_Q3["cash"] - BS_Q3["fin_inv"]     # -6 551 [Q3-26 p25, p30]
    q_lint = LEASE_INT_26 / 4
    ebit_adj = Q4E["ebit"] - q_lint                                     # Q4E EBIT (no special items) less lease interest
    da = OWN_DA_26 / 4
    fcff = ebit_adj + da - CAPEX_Q4 + NWC_Q4_OUT                          # no cash tax in the quarter (losses)
    netfin_x = Q4E["netfin"] + q_lint                                    # net financial items excl. lease interest
    fcfe = fcff + netfin_x + BUYBACK_Q4
    pre = nibd_q3 - fcfe
    return dict(nibd_q3=nibd_q3, ebit_adj=ebit_adj, da=da, capex=-CAPEX_Q4, nwc=NWC_Q4_OUT, fcff=fcff, netfin_x=netfin_x, buyback=BUYBACK_Q4,
                nibd_ye_pre=pre, deal=DEAL["nibd_add"], nibd_ye=pre + DEAL["nibd_add"])


Q4_BRIDGE = _q4_bridge()


# ================================================================================================================
# From the build to the workbook drivers (segment mode). The workbook's formulas, replicated in _wb_forecast():
#   revenue_s = last year x (1 + volume growth_s) x (1 + price/mix_s); segment C (NLTG) enters in 2027E at Inputs seg_entry_c
#   cogs = fuel; personnel and other opex in % of revenue (no fixed part: the unit build holds the cost structure); lease payments,
#   owned D&A and maintenance capex in % of revenue; growth capex = incremental revenue / sales-to-capital (set to 1 000 = ~nil)
# ================================================================================================================
S2C = 1000.0
PERS26 = -(G9["pers"]) + 2292.0 * 1.02          # 2026E personnel: 9M 6 813 + Q4E (Q4 2025 2 292 + 2 %) – the split of opex only
NWC25 = 566.0 + 3129.0 + 758.0 - 5520.0 - HIST["ocl"][-1]
# Review 30 Nov (F5): two items the first edition left out of 2027E+ EPS, carried on the special-items line (P&L and net debt, not in FCFF):
BOND = dict(sek=2500.0, coupon=0.065, deposit=0.035)   # planned ~SEK 2.5bn bond [Q3-26P p11]; coupon NOT known (EST 6.5 %: aircraft loans 5.9 % + a
                                                       # senior-unsecured spread); deposit yield EST 3.5 % (NOK money market)
BOND_CARRY = BOND["sek"] * SEKNOK * (BOND["coupon"] - BOND["deposit"]) + DEAL["nibd_add"] * (BOND["deposit"] - 0.005)
# = the bond's coupon above the deposit yield on the cash it raises (SEK 2.5bn x 3pp) + the deposit interest the NOK 2.2bn net cash leg no longer earns
#   beyond the 0.5 % the workbook already removes (net-cash rate below) – ~NOK 137m a year before tax (EST)
NLTG_IFRS16_EXCESS = 200.0      # SEK m: under IFRS 16 NLTG's lease charge exceeds cash rent by ~SEK 200m a year [NLTG-P p29] – non-cash, EPS only
SPECIAL_FC = [round(SPECIAL_9M26, 1)] + [round(-(BOND_CARRY + NLTG_IFRS16_EXCESS * SEKNOK), 1)] * 7
SPECIAL_SA = [round(SPECIAL_9M26, 1)] + [0.0] * 7          # stand-alone: no bond, no NLTG
# NB the workbook's net-debt roll treats special items as cash: the IFRS 16 part (NOK ~190m a year) is not – YE net debt is overstated by that much a
# year (no effect on the DCF, which uses FCFF; small effect on interest).
RCASH = 0.005                    # EST: net interest on net cash ex leases (cash ~4 % vs aircraft loans 5.9 % and the bond: gross yields offset)
RDEBT = 0.060
PAYOUT = 0.30                    # EST: no formal policy; NOK 0.80 for 2025 was 31 % of net profit [Q4-25 p11]
TAX26 = -FY26["tax"] / FY26["pbt"]
RCASH26 = (FY26["netfin"] + LEASE_INT_26) / -(HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1])


def _mk(deal=True):
    """The EV bridge and share inputs for the with-deal / stand-alone fork (Inputs cells)."""
    return dict(deal=deal, dilutive=DEAL["shares"] if deal else 0.0, acq=DEAL["acq"] if deal else 0.0, eq=DEAL["share_value"] if deal else 0.0,
                issue_ye1=DEAL["shares"] if deal else 0.0)


def _drivers(b, deal=True):
    mk = _mk(deal)
    out = {k: [] for k in ("volA", "priceA", "volB", "priceB", "volC", "priceC", "cogs", "pers_var", "oth_var", "lease", "da", "mcapex", "nwc", "tax",
                           "lease_int", "rate_cash", "rate_debt")}
    revA_prev, revB_prev, revC_prev = SEG_REV["A"][-1], SEG_REV["B"][-1], 0.0
    askA_prev, askB_prev = SEG_VOL["A"][-1], SEG_VOL["B"][-1]
    R_prev = sum(SEG_REV[k][-1] for k in "ABC")
    pers = PERS26
    na_prev = None
    # NWC path: 2026E solved so the workbook's year-end NIBD equals the 30 Sep balance + the Q4 bridge (+ the deal); then the airline at -15 % of
    # its revenue change and NLTG's prepayments on its revenue change
    nibd_target = Q4_BRIDGE["nibd_ye"] if deal else Q4_BRIDGE["nibd_ye_pre"]
    nibd25 = HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1]
    netfin26 = -nibd25 * RCASH26
    div26 = HIST["dps"][-1] * HIST["shares"][-1]                       # the workbook pays last year's DPS on last year's share count
    fcff26 = nibd25 - nibd_target - (netfin26 + SPECIAL_FC[0]) * (1 - TAX26) + div26 - mk["eq"] + mk["acq"]
    nwc26 = NWC25 + (b["ebit_adj"][0] * (1 - TAX26) + b["da"][0] - b["capex"][0] - fcff26)
    nwc = [nwc26]
    for i in range(1, 8):
        nwc.append(nwc[-1] + b["a_nwc_pct"] * (b["a_rev"][i] - b["a_rev"][i - 1]) + b["c"]["nwc_chg"][i])
    for i in range(8):
        R = b["rev"][i]
        askA, askB = b["n"]["ask"][i], b["w"]["ask"][i]
        revA, revB, revC = b["n"]["rev"][i], b["w"]["rev"][i] + b["elim"][i], b["c"]["rev"][i]
        out["volA"].append(askA / askA_prev - 1)
        out["priceA"].append(revA / revA_prev / (askA / askA_prev) - 1)
        out["volB"].append(askB / askB_prev - 1)
        out["priceB"].append(revB / revB_prev / (askB / askB_prev) - 1)
        out["volC"].append(0.0)
        out["priceC"].append(0.0 if (revC_prev == 0) else revC / revC_prev - 1)
        revA_prev, revB_prev, revC_prev, askA_prev, askB_prev = revA, revB, revC, askA, askB
        out["cogs"].append(b["fuel"][i] / R)
        opex = R - b["fuel"][i] - b["ebitda"][i]                       # personnel + other opex (pre-IFRS 16 EBITDA definition)
        na = b["n"]["na"][i] + b["w"]["cost_xf"][i]
        if i:
            pers *= na / na_prev
        na_prev = na
        out["pers_var"].append(pers / R)
        out["oth_var"].append((opex - pers) / R)
        out["lease"].append(b["lease"][i] / R)
        out["da"].append(b["da"][i] / R)
        out["mcapex"].append((b["capex"][i] - max(0.0, R - R_prev) / S2C) / R)
        out["nwc"].append(nwc[i] / R)
        out["tax"].append(TAX26 if i == 0 else b["tax"][i])
        out["lease_int"].append(b["lint"][i] / b["lease"][i])
        out["rate_cash"].append(RCASH26 if i == 0 else RCASH)
        out["rate_debt"].append(RDEBT)
        R_prev = R
    out["nwc_abs"] = nwc
    out["fcff26_target"] = fcff26
    return out


_B = _build("base")
_D = _drivers(_B)


def _r(v, n=6):
    return [round(x, n) for x in v]


BASE = dict(
    volA=_r(_D["volA"]), priceA=_r(_D["priceA"]),          # Norwegian: ASK growth (2026E 9M + Q4E: +2.5 %; 2027E guided ~+5 %) and revenue per ASK
    volB=_r(_D["volB"]), priceB=_r(_D["priceB"]),          # Widerøe: ASK (2027E guided ~-3 %) and revenue per ASK incl. PSO (net of the intersegment elimination)
    volC=[0.0] * 8, priceC=_r(_D["priceC"]),               # NLTG: enters in 2027E at Inputs seg_entry_c; growth after in price/mix
    lflA=[0.0] * 8, lflB=[0.0] * 8, lflC=[0.0] * 8, netA=[0] * 8, netB=[0] * 8, netC=[0] * 8,   # location mode only (not used)
    cogs=_r(_D["cogs"]),                                    # = fuel: consumption per ASK x (hedged + unhedged jet price) x USD/NOK + add-on per tonne (_build)
    pers_var=_r(_D["pers_var"]), oth_var=_r(_D["oth_var"]),  # solved from the unit build (costs per ASK, the fleet, NLTG); fixed shares 0
    cpi=[0.0] * 8, fix_real=[0.0] * 8,
    lease=_r(_D["lease"]),                                  # lease payments (airline: the book less redelivered 737-800s + SLB MAX; NLTG SEK 1.65bn)
    s2c=[S2C] * 8,
    da=_r(_D["da"]),                                        # owned D&A: base +2 %, owned MAX over 20 years
    mcapex=_r(_D["mcapex"]),                                # 50 % of the aircraft commitments (owned share) + base capex; NLTG capex = D&A
    capex_loc=[0.0] * 8,
    nwc=_r(_D["nwc"]),                                      # 2026E solved to the 30 Sep balance + Q4 bridge; then -15 % of airline revenue change
    tax=_r(_D["tax"]),                                      # P&L rate: 2026E 9M + Q4E; 22 % (airline) / 20.6 % (NLTG); cash tax: TAXLOSS in the EV bridge
    payout=[PAYOUT] * 8,
    rate_debt=_r(_D["rate_debt"]), rate_cash=_r(_D["rate_cash"]),
    lease_int=_r(_D["lease_int"]),
    min_share=[0.0] * 8,
    special=SPECIAL_FC,                                     # 2026E: 9M other losses (ETS -733, FX +490, asset sale +43) + the 95 aircraft-purchase gain
)
ENGINE["adj_from"] = 1           # scenario adjustments start in 2027E: 2026E stays 9M reported + Q4E in every scenario


def _wb_forecast(drv, mk=None, adj=None, entry=None):
    """The workbook's Model sheet in Python (segment mode): revenue, EBIT adj., FCFF, net debt and EPS from a driver set.
    `adj` = scenario adjustments (price, vol, cogs, pers, oth, capex in pp) applied from 2027E (ENGINE adj_from = 1)."""
    mk = mk or _mk(True)
    a = dict(price=0.0, vol=0.0, cogs=0.0, pers=0.0, oth=0.0, capex=0.0)
    a.update(adj or {})
    ent = MARKET["seg_entry"]["c"][1] if entry is None else entry
    if not mk["deal"]:
        ent = 0.0
    rev = {k: SEG_REV[k][-1] for k in "ABC"}
    R_prev = sum(rev.values())
    nwc_prev = NWC25
    nibd = HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1]
    dps_prev, sh_prev = HIST["dps"][-1], HIST["shares"][-1]
    o = {k: [] for k in ("rev", "ebit_adj", "fcff", "ebitdaal", "ebit", "pbt", "np", "eps", "dps", "nibd", "da", "capex", "lease", "netfin")}
    for i in range(8):
        f = 1.0 if i >= ENGINE["adj_from"] else 0.0
        for s in "ABC":
            if s == "C" and i == 1:
                rev[s] = ent
                continue
            rev[s] = rev[s] * (1 + drv["vol" + s][i] + f * a["vol"]) * (1 + drv["price" + s][i] + f * a["price"])
        R = rev["A"] + rev["B"] + rev["C"]
        costs = R * (drv["cogs"][i] + f * a["cogs"] + drv["pers_var"][i] + f * a["pers"] + drv["oth_var"][i] + f * a["oth"])
        ebitda = R - costs
        lease = R * drv["lease"][i]
        da = R * drv["da"][i]
        ebit_adj = ebitda - lease - da
        nwc = R * drv["nwc"][i]
        capex = R * (drv["mcapex"][i] + f * a["capex"]) + max(0.0, R - R_prev) / drv["s2c"][i]
        tax = drv["tax"][i]
        fcff = ebit_adj * (1 - tax) + da - capex - (nwc - nwc_prev)
        sp = drv.get("special", [0.0] * 8)[i]
        netfin = -nibd * (drv["rate_debt"][i] if nibd > 0 else drv["rate_cash"][i])
        lint = lease * drv["lease_int"][i]
        ebit = ebit_adj + lint + sp
        pbt = ebit + netfin - lint
        np_ = pbt * (1 - tax)
        sh = (SHARES + mk["dilutive"] - mk["issue_ye1"]) if i == 0 else (SHARES + mk["dilutive"])
        eps = np_ / sh
        dps = max(0.0, eps * drv["payout"][i])
        nibd = nibd - (fcff + (netfin + sp) * (1 - tax)) + dps_prev * sh_prev - (mk["eq"] if i == 0 else 0.0) + (mk["acq"] if i == 0 else 0.0)
        for k, v in (("rev", R), ("ebit_adj", ebit_adj), ("fcff", fcff), ("ebitdaal", ebitda - lease), ("ebit", ebit), ("pbt", pbt), ("np", np_),
                     ("eps", eps), ("dps", dps), ("nibd", nibd), ("da", da), ("capex", capex), ("lease", lease), ("netfin", netfin)):
            o[k].append(v)
        nwc_prev, R_prev, dps_prev, sh_prev = nwc, R, dps, sh
    return o


def _pv(cf, m_last, rev_last, wacc, g=None, ronic=None):
    g = TERMINAL["tg"] if g is None else g
    ronic = ronic or TERMINAL["ronic"]
    per = [STUB / 2] + [STUB + n - 1.5 for n in range(2, 9)]
    pv = sum(cf[i] * (STUB if i == 0 else 1) / (1 + wacc) ** per[i] for i in range(8))
    nop_ty = rev_last * (1 + g) * m_last * (1 - TERMINAL["tax"])
    tv = nop_ty * (1 - g / ronic) / (wacc - g)
    return pv, tv / (1 + wacc) ** per[-1]


def _other_adj(fcff26, deal=True, taxloss=None):
    """EV bridge 'other adjustments': the Q4 2026E cash flow the stub misses, the tax losses, and the deal's cash leg net of NLTG's cash."""
    q4 = Q4_BRIDGE["fcff"] - STUB * fcff26
    tl = TAXLOSS["pv"] if taxloss is None else taxloss
    return q4 + tl - (DEAL["nibd_add"] if deal else 0.0), q4, tl


def _wb_value(drv, mk=None, adj=None, wacc=None, g=None, ronic=None, other_adj=None, entry=None):
    mk = mk or _mk(True)
    o = _wb_forecast(drv, mk, adj, entry)
    w = wacc or _W0[0]
    pv, pvtv = _pv(o["fcff"], o["ebit_adj"][-1] / o["rev"][-1], o["rev"][-1], w, g, ronic)
    oa = _other_adj(o["fcff"][0], mk["deal"])[0] if other_adj is None else other_adj
    eq = pv + pvtv - (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["minority_q"] + MARKET["associates_q"] - MARKET["pension_q"] + oa
    return eq / (SHARES + mk["dilutive"]), dict(o=o, pv=pv, pvtv=pvtv, ev=pv + pvtv, eq=eq, oa=oa)


def _drv_full(name="base", deal=True, **kw):
    """A complete workbook driver set (the BASE keys) for a build – what the what-if story runs write into Drivers."""
    d = _drivers(_build(name, deal=deal, **kw), deal)
    out = {k: list(v) for k, v in BASE.items()}
    for k in ("volA", "priceA", "volB", "priceB", "priceC", "cogs", "pers_var", "oth_var", "lease", "da", "mcapex", "nwc", "tax", "lease_int"):
        out[k] = _r(d[k])
    out["entry"] = _build(name, deal=deal, **kw)["c"]["rev"][1]
    out["special"] = list(SPECIAL_FC if deal else SPECIAL_SA)
    return out


MARKET = dict(
    company="Norwegian Air Shuttle ASA", ticker="NAS", exchange="Oslo Børs",
    sector="Airlines – Nordic short-haul and regional (+ tour operator NLTG from 2027E)",
    currency="NOK", unit="NOKm", team="[Case team name]",
    model_date=(2026, 11, 29), val_date=(2026, 11, 27), price_date=(2026, 11, 27), bs_date=(2026, 9, 30),
    share_price=13.235,               # close Friday 27 Nov 2026 [YF]
    shares=SHARES,                    # m, excl. 1 509 242 treasury shares [Q3-26 note 11; 687354]
    dilutive=DEAL["shares"],          # 300m NLTG consideration shares issued at closing (end-Q4 2026, EGM-approved 8 Jul 2026); the 30m additional shares are
                                      # out of the money below a VWAP of NOK 17 (16 Nov-11 Dec 2026); executive options (10.9m, avg strike ~20.5) are antidilutive
    high52=17.975, low52=10.79,       # closing prices 27 Nov 2025-27 Nov 2026 (16 Dec 2025 cum-dividend / 23 Oct 2026) [YF]
    consensus_tp=14.25,               # mean of 6 analysts (11.00-17.50), Yahoo Finance 27 Nov 2026
    debt_q=BS_Q3["ac_fin"] + BS_Q3["other_debt"], cash_q=BS_Q3["cash"] + BS_Q3["fin_inv"], leases_q=BS_Q3["leases"],   # 30 Sep 2026 [Q3-26 note 9, p30]
    minority_q=0.0,
    associates_q=51.0,                # Spenn Group AS (32.4 %, joint venture) at book value YE2025 [AR25 note 5]; its economics are not disclosed
    pension_q=418.0,                  # net pension liability YE2025 [AR25 p122] – debt-like
    other_adj=0.0,                    # set below: Q4 2026E cash flow less the stub + tax losses - the deal's net cash leg
    equity_issue_fc1=round(DEAL["share_value"], 1),   # consideration shares (equity) at closing, 31 Dec 2026E
    acq_fc1=round(DEAL["acq"], 1),                    # NLTG: cash leg + shares - NLTG's net cash = enterprise value paid excl. leases (into goodwill)
    shares_issue_ye1=DEAL["shares"],                  # the 300m shares count from 2027E (2026E EPS on today's shares)
    seg_entry={"c": (1, round(_B["c"]["rev"][1], 1))},  # NLTG revenue in its first consolidated year (2027E)
    seg_a="Norwegian", seg_b="Widerøe", seg_c="NLTG (tour operator)", vol_unit="ASK, million",
    loc_label="aircraft", rpu_label="revenue per ASK (NOK)",
    peer_lease=1,
    peer_year=2,                      # 2027E: the first year on the post-deal perimeter – the diluted share count holds the 300m NLTG shares, so 2026E earnings
                                      # (no NLTG) on 1 354m shares would understate the peer value (what-if 'Peer value on 2026E' shows it)
    fictional=False,
    data_note="Norwegian reports and NewsWeb; NLTG presentation; Yahoo Finance; Norges Bank; EIA – line by line in KILDER.md and norwegian_data.py",
    yahoo="NAS.OL", index_yahoo="OSEBX.OL", free_float="~84 % (Yahoo float 800m of 1 054m shares)",
    beta_note="Adjusted beta = 0.67 x raw + 0.33 x 1.0. Raw betas: weekly log returns 6 Dec 2021-23 Nov 2026 (n = 260) regressed on each peer's home index "
              "(ISEQ, FTSE 100 / FTSE 250, DAX, CAC 40, OMX Helsinki 25) [YF]. D/E = financial debt EXCLUDING lease liabilities over market cap.",
    cons_note="Source: Yahoo Finance, 27 Nov 2026 (EUR/NOK 10.702, GBP/NOK 12.770). EV incl. leases = market cap + total debt (incl. leases) - cash; "
              "EV/EBIT = EV / trailing IFRS 16 operating profit, shown only between 2x and 25x (easyJet seasonal, Jet2 customer cash, Wizz loss); "
              "P/E between 0x and 50x. 2026E column = trailing twelve months, 2027E = forward P/E.",
)
_O = _wb_forecast(BASE, _mk(True))
OTHER_ADJ, Q4_CASH_ADJ, _TL = _other_adj(_O["fcff"][0], True)
MARKET["other_adj"] = round(OTHER_ADJ, 1)
FCFF_2026_MODEL = _O["fcff"][0]
STORY = {k: _drv_full(k) for k in ("base", "bear", "bull")}
STORY_VALUE = {k: _wb_value(STORY[k], entry=STORY[k]["entry"])[0] for k in STORY}
STANDALONE = _drv_full("base", deal=False)
_SA_OA = _other_adj(_wb_forecast(STANDALONE, _mk(False))["fcff"][0], False)[0]
VALUE = dict(with_deal=_wb_value(BASE)[0], standalone=_wb_value(STANDALONE, _mk(False), other_adj=_SA_OA)[0], standalone_oa=_SA_OA)
VALUE["deal_ps"] = VALUE["with_deal"] - VALUE["standalone"]


def _solve_price(target, extra, lo=-0.30, hi=0.30):
    """The uniform unit-revenue adjustment (pp a year from 2027E, all segments) that – with `extra` – gives the workbook the story's value."""
    for _ in range(70):
        mid = (lo + hi) / 2
        v = _wb_value(BASE, adj=dict(extra, price=mid))[0]
        lo, hi = (mid, hi) if v < target else (lo, mid)
    return round((lo + hi) / 2, 5)


def _solve_cogs(target, lo=-0.10, hi=0.10):
    """The uniform cost adjustment (pp of revenue a year from 2027E) that gives the workbook the story's value. (A uniform unit-revenue adjustment
    cannot do it here: the workbook holds every cost line as a share of revenue, so a price change scales costs with it.)"""
    for _ in range(70):
        mid = (lo + hi) / 2
        v = _wb_value(BASE, adj=dict(cogs=mid))[0]
        lo, hi = (lo, mid) if v < target else (mid, hi)
    return round((lo + hi) / 2, 5)


_CG_BEAR = _solve_cogs(STORY_VALUE["bear"])
_CG_BULL = _solve_cogs(STORY_VALUE["bull"])
SCENARIO_ADJ = [  # key, label, bear, base, bull, comment
    # The scenarios are stories (SCN, _build): fuel, unit revenue, capacity and the terminal margin. The switch applies uniform adjustments from 2027E;
    # the unit-revenue adjustment below is solved so that the switch gives the same DCF as the story run (what-if 'Bear story' / 'Bull story').
    ("vol", "Capacity (ASK) growth, all segments (pp p.a.)", 0.0, 0.0, 0.0, "0 on the switch; the bear story grows capacity ~5 % for three years"),
    ("price", "Unit revenue growth, all segments (pp p.a.)", 0.0, 0.0, 0.0, "0 on the switch: costs are shares of revenue in this workbook, so a price change scales them"),
    ("open", "Not used (segment mode)", 0, 0, 0, ""),
    ("cogs", "Fuel and other costs in % of revenue (pp) – SOLVED to the story value", _CG_BEAR, 0.0, _CG_BULL,
     "A plug, labelled as such: the uniform cost share that gives the switch the DCF of the story run (what-if 'Bear story' / 'Bull story')"),
    ("pers", "Personnel expenses (pp of revenue)", 0.0, 0.0, 0.0, "Wages are in the unit build in every scenario"),
    ("oth", "Other opex (pp of revenue)", 0.0, 0.0, 0.0, ""),
    ("capex", "Capex in % of revenue (pp)", 0.0, 0.0, 0.0, "The Boeing order is committed in every scenario"),
    ("tg", "Terminal growth (pp)", 0.0, 0.0, 0.0, "2 % in every scenario – the difference is in fuel, fares and the terminal margin"),
    ("exit", "Exit multiple, EV/EBITDAaL (x)", -1.0, 0.0, 1.0, "Cross-check only"),
    ("prob", "Scenario probability (for weighted value)", PROB["bear"], PROB["base"], PROB["bull"], "Must sum to 100%"),
]

# ================================================================================================================
# Consensus, variant view, scenarios, kill criteria
# ================================================================================================================
CONSENSUS = dict(
    # Norwegian publishes no consensus (IR pages return HTTP 403 to scripts). Yahoo Finance, 27 Nov 2026: revenue 6/5 analysts, EPS 4/4, targets 6.
    # WHETHER YAHOO'S 2027E INCLUDES NLTG IS NOT KNOWN (revenue 41.5bn vs our 57.7bn with NLTG / 41.0bn without suggests not). EBITDA, EBIT, DPS: n.a.
    source="Yahoo Finance (27 Nov 2026): revenue (6/5 analysts) and EPS (4/4); EBITDA, EBIT and DPS not available; NLTG inclusion unknown",
    date=(2026, 11, 27), n=6, buy=2, hold=4, sell=0,
    rev=[38886.6, 41495.7, None], ebitda=[None, None, None], ebit=[None, None, None], eps=[0.732, 1.425, None], dps=[None, None, None],
)
CONSENSUS_Q = dict(source="Yahoo Finance (27 Nov 2026): revenue 4 analysts, EPS 2 analysts; EBIT and net profit not available", date="27 Nov 2026",
                   rev=8777.9, eps=-0.448, ebitda=None, ebitdaal=None, ebit_adj=None, ebit=None, np=None)
_SA_O = _wb_forecast(STANDALONE, _mk(False))
PNL = _wb_forecast(BASE)
VARIANT = [  # topic, our view, consensus view, why we differ (evidence), what proves it – and when, metric key, year (1-3)
    ("Q4 2026 and the 2026 base",
     f"Q4 2026E revenue NOK {Q4E['rev']:,.0f}m and EBIT NOK {Q4E['ebit']:,.0f}m; 2026E EPS NOK {FY26['eps']:.2f} on today's shares".replace(",", " "),
     "2026E EPS NOK 0.73 (4 analysts, 0.50-1.14); Q4 EPS -0.45 (2 analysts) – the two Yahoo series are inconsistent (0.73 less 9M 0.88 = -0.15)",
     "Q4 fuel hedged 55 % at USD 759/t against a market of ~USD 1 300/t; capacity +2 %; October RASK +2.4 % [TR 2026-10; Q3-26 p11]",
     "Q4 2026 report, 11 Feb 2027", "eps", 1),
    ("2027 earnings: fuel against fares",
     f"2027E EPS NOK {PNL['eps'][1]:.2f} with NLTG on 1 354m shares, after the bond's carry and NLTG's IFRS 16 charge (stand-alone "
     f"{_SA_O['eps'][1]:.2f} on 1 054m): fuel per ASK +2 % because most of 2027 is unhedged at the curve (USD {JET_BASE[2027]:,.0f}/t)".replace(",", " "),
     "2027E EPS NOK 1.42 (0.92-2.08; down from 1.95 90 days ago) – basis (with or without NLTG) unknown",
     "Hedges: ~21 % of 2027 at USD 660/t; RASK flat in Q3 with 'some fare pressure' in winter; capacity +5 % [Q3-26 p11; TR 2026-10]",
     "Monthly traffic 4 Dec 2026-6 Apr 2027; Q4 report 11 Feb 2027 (2027 guidance, hedge ratio)", "eps", 2),
    ("What the price pays for",
     "The price needs a long-run airline margin of ~7-8 % (IFRS 16), above Norwegian's clean 5.3-5.5 % and the peers' IFRS 16 median of ~5.7 %",
     "Mean target NOK 14.25 (11.00-17.50): close to the price",
     "Rent and the Boeing order valued at a cost of capital that reflects Norwegian's lease intensity; NLTG at its LTM margin; the margin earned, not set",
     "The 2027 guidance (11 Feb 2027) and NLTG's first quarters as part of the group (30 Apr 2027)", "rev", 2),
]
SCENARIO_STORIES = {  # story, what has to happen, signpost to watch
    "bear": ("Jet fuel stays near today's USD 1 127/t, fares pass on 30 % in the year and 80 % in the end, fall 1 % a year in real terms in 2027-28 as "
             "capacity grows 5 % for three years and SAS/Air France-KLM compete for corporate contracts; unit costs +2.5 % for three years; NLTG at 3.5 %",
             "RASK negative y/y in Q4 2026 and Q1 2027 while jet stays above USD 1 000/t",
             "Monthly unit revenue and load factor; jet USGC; the hedge ratio on 11 Feb 2027"),
    "base": ("Fuel follows the futures curve (crack normalising to ~USD 20/bbl by 2031), fares pass the fuel change on in full with a one-year lag and "
             "are otherwise flat in real terms, capacity +5 % in 2027, NLTG at its LTM 4.5 % margin; the airline earns ~5.5 % EBIT in the long run",
             "2027 guidance: CASK ex fuel ≤ +2 %, capacity ~+5 %; NLTG closes by year-end",
             "Q4 report 11 Feb 2027; EU decision"),
    "bull": ("Fuel falls along the curve faster than fares (a quarter of the fall kept), Program X keeps unit costs below inflation and NLTG delivers the "
             "company's +2pp (6.5 %)",
             "RASK positive y/y in Q4 2026 and Q1 2027 with jet below USD 1 000/t",
             "Jet USGC; RASK; NLTG margin in the 2027 quarters"),
}
KILL = [  # KPI label, Model row key, kill if ('below'/'above'), threshold, watch buffer, format ('pct'/'mult')
    ("EBIT adj. margin (pre-IFRS 16)", "ebit_adj_m", "below", 0.015, 0.010, "pct"),
    ("Revenue per ASK growth, Norwegian (y/y)", "px_a", "below", -0.010, 0.010, "pct"),
]
KILL_TEXT = [
    "Norwegian's RASK negative y/y in BOTH Q4 2026 and Q1 2027 (reports 11 Feb and 30 Apr 2027; Q3 2026: 0 %, October 2026: +2.7 %)",
    "Guided underlying CASK ex fuel for 2027 above +3 % (Q4 report, 11 Feb 2027; 2026: unchanged; our 2027E: about +1 % on the company's definition)",
    "Jet USGC averages above USD 1 250/t in January 2027 (EIA) AND the hedge cover for the rest of 2027 is still below 35 % in the Q4 report (11 Feb 2027) – today USD 1 127/t and ~21 % covered, so neither leg is met at publication",
    "Norwegian's load factor below the prior year in three of the five winter months Nov 2026-Mar 2027 (traffic reports 4 Dec 2026-6 Apr 2027; Oct 2026: +2.0pp)",
    "Q4 2026 EBIT below NOK -600m (11 Feb 2027; our Q4E about NOK -110m, Q4 2025: +21m)",
    "NLTG not closed by 31 Mar 2027, or EU remedies that take out Sunclass Airlines (EU decision pending; closing targeted by 31 Dec 2026)",
    "Net debt incl. leases / EBITDA (IFRS 16, LTM, pro forma NLTG) above 2.0x at Q1 2027 (30 Apr 2027; 30 Sep 2026: ~0.9x)",
]

# ---- audit inputs (model_builder/audit.py) ----
META = dict(
    sector="airlines", cyclical=True, commodity="jet", reporting_currency="NOK",
    commodity_deck=dict(model=round(JET_BASE[2027]), forward=round(JET_FWD_2027), date="27 Nov 2026",
                        note="Model: 2027E jet USD/t = NYMEX Brent futures 2027 average + a jet crack moved with the NY Harbor ULSD futures crack from today's "
                             "USD 50.9/bbl (EIA, 24 Nov 2026). Forward: the same Brent strip + today's crack held (no normalisation). Settlements of 27 Nov 2026 [YF]."),
    binary_event="EU competition clearance of the NLTG acquisition (signed 16 Jun 2026, EGM 8 Jul 2026; closing targeted by 31 Dec 2026)",
    last_share_issue="2025-06-05",   # perpetual-bond conversion (8.28m shares); NLTG consideration shares on completion are in 'dilutive'
    guidance=dict(ebit_margin=None),  # capacity and CASK ex fuel guidance only (no revenue or margin guidance since 2024)
    conflicts=None,
    disclosures=dict(
        author="Case author (private student case study)",
        price_datetime="27 Nov 2026, close (Oslo Børs, Yahoo Finance) – the last close before the model date 29 Nov 2026",
        rating_definitions="BUY: 12-month expected total return above the cost of equity + 5pp; SELL: below Ke − 5pp; HOLD in between",
        valuation_summary="70% DCF (FCFF after lease payments, value-driver terminal value with RONIC = WACC) + 30% peer multiples, rolled forward 12 months",
        update_frequency="After each quarterly report",
        history_12m="First edition (29 Nov 2026) – no earlier calls",
        status="Private student case study; not investment research or advice",
    ),
    reasons=dict(
        B17="2026E working capital is solved so that the workbook's year-end net debt equals the reported 30 Sep 2026 balance plus the explicit Q4 bridge "
            "(and the NLTG cash leg); the apparent release absorbs what the annual roll cannot split – customer prepayments (air traffic settlement "
            "liabilities 4 396 -> 5 878 at 30 Sep), cash vs book tax, the non-cash part of the ETS charge and FX on USD liabilities. From 2027E NWC moves "
            "with revenue (-15 % of the airline's change, NLTG's prepayments on its own).",
        B18="Capex is above D&A in every year (the Boeing order); the flag is for years where the ratio falls as the order ends (2032-33 replacement level).",
        A2="The range is wide: bear far below base (fuel stays at today's level with 30 % pass-through and a 4 % terminal margin), bull above (7.5 %). "
           "Revenue growth differs little on the switch because the scenarios are fuel-and-fare stories, not volume stories.",
        B20="The WACC uses a target D/(D+E) of 20 % excluding leases (gross aircraft financing plus the planned SEK bond against a pro forma market cap); "
            "the forecast moves from net cash to modest net debt as the owned share of the order is paid – the stress test shows the modelled structure.",
        B27="Leverage excl. leases peaks at ~0.8x EBITDAaL (interest cover >11x); dividends exceed FCFE in 2027E-2031E because the owned half of the Boeing "
            "order is capex – the aircraft are financed with aircraft loans (ECA/bank, inside net debt), which is how the company funds owned deliveries. "
            "Incl. leases the company's NIBD/EBITDA was ~0.9x at 30 Sep 2026. A 30 % payout is an assumption (no policy); the kill list carries leverage incl. leases.",
        A13="Not applicable unless the expected return exceeds Ke + 15pp.",
        A8="Terminal airline EBIT margin 5.5 % (IFRS 16), earned by the build (one long-run unit-revenue drift set on the base and held fixed): Norwegian's "
           "underlying 2024 / 2025 / LTM less the upper bound on the undisclosed compensation is 5.5 % / 5.3 % / 5.5 %; the peers' IFRS 16-year median is ~5.7 %.",
        B21="'specific' (+1.3pp of Ke) is not a risk premium: it is the lease-intensity adjustment to beta (peers unlevered incl. leases, relevered for "
            "Norwegian's lease liabilities of ~0.99x equity; arithmetic in the report). Size premium 0 % by the house table.",
    ),
)

ONE_OFFS = [  # year, item, NOKm (+ = gain), line, source – reported → underlying
    (2024, "Other losses: FX on operating items -297, asset sale +2, other +4", -291.0, "Other losses (gains)", "AR25 note 10 p137"),
    (2024, "Delay compensation from Boeing/lessors (amount not disclosed; DERIVED upper bound ~207)", None, "Aircraft lease, depreciation", "AR25 note 16"),
    (2025, "Gains on buying 13 leased 737-800s (Q1 589, Q3 269)", 858.0, "Aircraft lease, depreciation", "AR25 note 15 p143"),
    (2025, "Other gains: FX on operating items +388, asset sales +21", 409.0, "Other losses (gains)", "AR25 note 10 p137"),
    (2025, "Delay compensation (Q3 2025; amount not disclosed; DERIVED upper bound ~485)", None, "Aircraft lease, depreciation", "Q4-25 note 7; AR25 note 16"),
    (2026, "EU ETS 2020 case: penalty and 372 818 allowances (Q2)", -733.0, "Other losses (gains)", "Q3-26 note 4 p20, note 14 p28"),
    (2026, "FX gains on USD operating liabilities (9M; Q3 292)", 490.0, "Other losses (gains)", "Q3-26 note 4 p20"),
    (2026, "Gain on sale of tangible assets (Q3) and other", 46.0, "Other losses (gains)", "Q3-26 note 4 p20"),
    (2026, "Gain on buying one leased 737-800 (Q2)", 95.0, "Aircraft lease, depreciation", "Q3-26 note 8 p25"),
]

# ---- research report blocks (deck_builder/build_report.py) --------------------------------------------------------
# Quarters [Q4-25 note 11 p26; Q3-26 note 7 p24; segment notes]. ebit = reported EBIT; ebitda = the company's EBITDAR (before aircraft lease and
# depreciation); EPS = net profit / shares outstanding in the quarter (DERIVED: 963.9m to Q1 2025, ~1 010m Q2 2025, 1 053-1 055m after the conversion).
# Lease interest and owned D&A by quarter are not disclosed: EBIT adj. and EBITDAaL per quarter are EST (the year's figure / 4, special items out).
_QY = {"2024": (749.0, 579.0), "2025": (844.0, 941.0), "2026": (LEASE_INT_26, OWN_DA_26)}   # lease interest, owned D&A per year (2026 EST)


def _q(rev, ebitdar, ebit, np_, sh, n, w, ops, special=0.0, yr="2026"):
    """EBIT adj. and EBITDAaL per quarter are EST: the year's lease interest and owned D&A spread evenly (not disclosed by quarter)."""
    li, da = _QY[yr]
    ebit_adj = ebit - special - li / 4
    return dict(rev=rev, ebitda=ebitdar, ebitdaal=ebit_adj + da / 4, ebit=ebit, ebit_adj=ebit_adj, np=np_, eps=np_ / sh,
                ask=ops[0], rask=ops[1], cask_xf=ops[2], lf=ops[3],
                seg={"Norwegian": dict(rev=n[0], cebitda=n[1], ebit=n[2]), "Widerøe": dict(rev=w[0], cebitda=w[1], ebit=w[2])})


QUARTERS = dict(
    source="Norwegian quarterly reports Q4 2025-Q3 2026 (comparative columns for 2024-2025)", date="28 Oct 2026", unit="NOKm",
    seg_ebitda_label="segment EBITDAR (company definition)", seg_volume_label="ASK",
    kpis=[("Norwegian ASK (million)", "ask", "n"), ("Norwegian RASK (NOK)", "rask", "n2"), ("Norwegian CASK ex fuel (NOK, reported)", "cask_xf", "n2"),
          ("Norwegian load factor", "lf", "p")],
    q4_residual=True, report_date="2027-02-11",
    preview_lines=[("Revenue", "rev", "n"), ("EBIT reported (IFRS 16)", "ebit", "n"), ("Net profit", "np", "n"), ("EPS (NOK, shares before NLTG)", "eps", "n2")],
    rows={
        "Q4 2024": _q(8232, 1179, -93, -223, 963.88, (6431, 856, -222), (1888, 323, 128), (8484, 0.74, 0.53, 0.842), -197, "2024"),
        "Q1 2025": _q(6582, 61, -611, -757, 963.88, (4834, -69, -568), (1841, 130, -43), (7235, 0.65, 0.54, 0.825), 227 + 589, "2025"),
        "Q2 2025": _q(10289, 2609, 1250, 932, 1010.0, (8362, 2208, 1021), (2001, 401, 229), (10452, 0.79, 0.50, 0.852), 194, "2025"),
        "Q3 2025": _q(12252, 3986, 3071, 2549, 1055.24, (10247, 3539, 2797), (2090, 447, 274), (11710, 0.86, 0.42, 0.883), 80 + 269, "2025"),
        "Q4 2025": _q(8522, 1230, 21, -16, 1053.0, (6648, 907, -91), (1971, 335, 124), (8242, 0.78, 0.58, 0.860), -92, "2025"),
        "Q1 2026": _q(6904, 904, -220, -362, 1053.2, (5113, 672, -259), (1875, 232, 38), (6820, 0.74, 0.63, 0.876), 284, "2026"),
        "Q2 2026": _q(10408, 553, -603, -555, 1053.2, (8406, 157, -797), (2083, 395, 193), (11019, 0.75, 0.48, 0.825), -817 + 95, "2026"),
        "Q3 2026": _q(12739, 4115, 2728, 1838, 1053.7, (10700, 3661, 2487), (2118, 454, 242), (12335, 0.86, 0.46, 0.885), 336, "2026"),
    },
)
EVENTS = [  # date, event, source
    ("2026-12-04", "Traffic report November 2026", "Q3-26 p32 (financial calendar)"),
    ("2026-12-11", "End of the VWAP window for the 30m additional NLTG shares (strike NOK 17)", "NLTG-P p8"),
    ("2026-12-31", "NLTG closing targeted (EU competition clearance pending)", "Q3-26 p2"),
    ("2027-01-07", "Traffic report December 2026", "Q3-26 p32"),
    ("2027-02-11", "Q4 2026 report: 2027 guidance, hedge ratio, dividend proposal", "Q3-26 p32; NewsWeb 684726"),
    ("2027-03-19", "Annual report 2026", "NewsWeb 684726"),
    ("2027-04-30", "Q1 2027 report (first quarter with NLTG)", "NewsWeb 684726"),
    ("2027-05-05", "Annual general meeting", "NewsWeb 684726"),
    ("2027-07-14", "Q2 2027 report", "NewsWeb 684726"),
    ("2027-10-27", "Q3 2027 report", "NewsWeb 684726"),
]
HISTORY = []  # first edition – no earlier calls
SOTP = None

# ---- what-if story runs (model_builder/whatif_norwegian.py writes these driver paths into Drivers, one run at a time)
WHATIF_STORY = {k: STORY[k] for k in ("bear", "bull")}
WHATIF_STORY["standalone"] = STANDALONE
WHATIF_STORY["all_owned"] = _drv_full("base", owned_share=1.0, fix_rev=_B["n"]["rev"])     # same fares as the base case
WHATIF_STORY["all_slb"] = _drv_full("base", owned_share=0.0, fix_rev=_B["n"]["rev"])
WHATIF_STORY["nltg_m_up"] = _drv_full("base", over=dict(nltg_m=[x + 0.01 for x in SCN["base"]["nltg_m"]]))
WHATIF_STORY["nltg_m_dn"] = _drv_full("base", over=dict(nltg_m=[x - 0.01 for x in SCN["base"]["nltg_m"]]))
DRIFT_65, DRIFT_50 = _solve_drift(0.065), _solve_drift(0.050)
WHATIF_STORY["term_up"] = _drv_full("base", over=dict(drift=DRIFT_65))      # long-run unit revenue set for a 6.5 % terminal airline margin
WHATIF_STORY["term_dn"] = _drv_full("base", over=dict(drift=DRIFT_50))      # ... for 5.0 %
WHATIF_STORY["pass_full"] = _drv_full("base", over=dict(passthru=1.0, lag=0.0))   # all of the change in the same year
WHATIF_STORY["pass_none"] = _drv_full("base", over=dict(passthru=0.5, lag=0.0))   # half in the year, the other half never
WHATIF_STORY["nltg_integr"] = _drv_full("base", over=dict(nltg_m=[0.045 - 170.0 / (NLTG["rev_ltm"] * 1.025)] + [0.045] * 6))   # SEK 170m (EST) in 2027
WHATIF_STORY["nltg_2027dn"] = _drv_full("base", over=dict(nltg_m=[0.035] + [0.045] * 6))       # 2027 margin 1pp lower (Middle East / fuel lingers)
WHATIF_STORY["jet10_2730"] = _drv_full("base", over=dict(jet={y: JET_BASE[y] * (1.10 if y <= 2030 else 1.0) for y in JET_BASE}))
WHATIF_STORY["jet10_perm"] = _drv_full("base", over=dict(jet={y: JET_BASE[y] * 1.10 for y in JET_BASE}))
WHATIF_STORY["jet_eu27"] = _drv_full("base", over=dict(jet={y: JET_BASE[y] + (90.0 if y == 2027 else 0.0) for y in JET_BASE}))
WHATIF_EXPECT = {}
for _k, _v in WHATIF_STORY.items():
    _mk_ = _mk(_k != "standalone")
    _oa = _other_adj(_wb_forecast(_v, _mk_, entry=_v["entry"])["fcff"][0], _mk_["deal"])[0]
    WHATIF_EXPECT[_k] = round(_wb_value(_v, _mk_, other_adj=_oa, entry=_v["entry"])[0], 2)





def _annuity(r, n):
    return (1 - (1 + r) ** -n) / r if n > 0 else 0.0


IBR = 0.069                       # incremental borrowing rate on 2025's new leases [AR25 note 16 p148]


def _capitalised(drv=None, deal=True, owned_share=OWNED_SHARE, b=None):
    """Leases as debt, done consistently (review 30 Nov, F3; replaces the first edition's _ifrs16_check, which booked NLTG's acquired lease book as
    2027 reinvestment AND deducted it in the bridge, and scaled new liabilities with rent).
      FCF_cap = FCFF after rent + lease interest x (1 - t) - the change in lease liabilities (new leases are investment, repayments are financing)
      Liabilities, cohort by cohort: the airline's existing book (12 612 at 30 Sep) runs off with its own rent; each sale-and-leaseback MAX adds
      PV(12 years of its rent at the 6.9 % IBR) at delivery and amortises as an annuity; NLTG's book (SEK 5 344m, the company's estimate) is
      ACQUIRED at closing – deducted in the bridge once, not invested – and then grows with NLTG's rent.
      WACC: the peers' asset beta unlevered INCLUDING leases (median), relevered at Norwegian's D/V including leases; lease debt at the IBR.
    Python only (EST); the workbook is on the operating basis."""
    b = b or _build("base", deal=deal, owned_share=owned_share)
    drv = drv or _drv_full("base", deal=deal, owned_share=owned_share)
    mk = _mk(deal)
    o = _wb_forecast(drv, mk, entry=drv["entry"])
    fl = b["fleet"]
    t = 0.22
    rate = LEASE_RATE_MAX
    # SLB cohorts (deliveries x (1 - owned share)); one of the two Q4 2026 deliveries is SLB
    coh = {2026: 1.0}
    for y in range(2027, 2032):
        coh[y] = DELIV[y] * (1 - owned_share)
    pv0 = rate * _annuity(IBR, 12)
    yrs = list(range(2026, 2034))
    slb_liab, slb_rent = [], []
    for y in yrs:
        liab = sum(n * rate * _annuity(IBR, 12 - (y - c) - 0.5) for c, n in coh.items() if c <= y and 12 - (y - c) - 0.5 > 0)
        rent = sum(n * rate * (0.5 if c == y else 1.0) for c, n in coh.items() if c <= y)
        slb_liab.append(liab)
        slb_rent.append(rent)
    a_rent = b["a_lease"]
    base_rent = [max(1.0, a - r) for a, r in zip(a_rent, slb_rent)]
    base_liab = [BS_Q3["leases"] * r / base_rent[0] for r in base_rent]           # the existing book runs off with its rent
    n_book = 5344.0 * SEKNOK if deal else 0.0
    n_liab = [0.0] + ([n_book * b["c"]["lease"][i] / b["c"]["lease"][1] for i in range(1, 8)] if deal else [0.0] * 7)
    L = [x + y + z for x, y, z in zip(base_liab, slb_liab, n_liab)]
    L_prev = [BS_Q3["leases"]] + [L[0]] + [L[i - 1] for i in range(2, 8)]
    if deal:
        L_prev[1] = L[0] + n_book                                                  # NLTG's book arrives at closing (bridge), not as investment
    li = [l * s_ for l, s_ in zip(o["lease"], drv["lease_int"])]
    fcf = [f + i_ * (1 - t) - (l - lp) for f, i_, l, lp in zip(o["fcff"], li, L, L_prev)]
    # WACC on the capitalised basis
    bu = LEASE_BETA["bu_incl"]
    e = MARKET["share_price"] * (SHARES + mk["dilutive"])
    d_fin = MARKET["debt_q"] + (BOND["sek"] * SEKNOK if deal else 0.0)
    d = d_fin + BS_Q3["leases"] + n_book
    dv = d / (d + e)
    ke = WACC_INPUTS["rf"] + bu * (1 + (1 - t) * d / e) * WACC_INPUTS["erp"]
    kd = (d_fin * (WACC_INPUTS["rf"] + WACC_INPUTS["spread"]) + (BS_Q3["leases"] + n_book) * IBR) / d
    wacc = (1 - dv) * ke + dv * kd * (1 - t)
    m_last = (o["ebit_adj"][-1] + li[-1]) / o["rev"][-1]
    pv, pvtv = _pv(fcf, m_last, o["rev"][-1], wacc, ronic=wacc)
    oa = _other_adj(o["fcff"][0], deal)[0]
    eq = pv + pvtv - (MARKET["debt_q"] - MARKET["cash_q"]) - BS_Q3["leases"] - n_book - MARKET["pension_q"] + MARKET["associates_q"] + oa
    return dict(ps=eq / (SHARES + mk["dilutive"]), wacc=wacc, dv=dv, ke=ke, liab=L, slb_pv=pv0, pv=pv, pvtv=pvtv, fcf=fcf, note="EST cross-check")


CAP = dict(base=_capitalised(), standalone=_capitalised(drv=STANDALONE, deal=False, b=_build("base", deal=False)),
           owned=_capitalised(owned_share=1.0, drv=_drv_full("base", owned_share=1.0, fix_rev=_B["n"]["rev"]),
                              b=_build("base", owned_share=1.0, fix_rev=_B["n"]["rev"])),
           slb=_capitalised(owned_share=0.0, drv=_drv_full("base", owned_share=0.0, fix_rev=_B["n"]["rev"]),
                            b=_build("base", owned_share=0.0, fix_rev=_B["n"]["rev"])))


# ---- reverse DCF on the drivers: what the price implies for the airline's terminal margin and for unit revenue
def _implied_term(price=13.235):
    """The terminal airline EBIT margin the price implies: the long-run drift that values the share at the price, read as the 2033E margin."""
    lo, hi = -0.03, 0.03
    for _ in range(50):
        mid = (lo + hi) / 2
        v = _wb_value(_drv_full("base", over=dict(drift=mid)), entry=_B["c"]["rev"][1])[0]
        lo, hi = (mid, hi) if v < price else (lo, mid)
    b = _build("base", over=dict(drift=(lo + hi) / 2))
    return b["a_ebit"][7] / b["a_rev"][7]


IMPLIED = dict(term_m=_implied_term())
FX_SENS = dict(fuel_10=677.0, usd_5=647.0, date="30 Sep 2026", src="Q3-26 note 2 p18 (next 12 months, after hedges)")
PASS_EVIDENCE = dict(  # DERIVED from the data pack: what unit revenue did when fuel per ASK moved (Norwegian segment, NOK per ASK)
    d9m26=dict(fuel_ask=(7361 / 30174) - (6705 / 29397), rev_ask=(24219 / 30174) - (23443 / 29397)),   # 9M 2026 vs 9M 2025: +0.016 vs +0.005 -> ~30 %
    d2022=dict(fuel_ask=(7371.4 / 27382) - (1413.8 / 9437), rask_ticket=0.56 - 0.41, note="2021 -> 2022: Covid recovery dominates – not usable"),
)
PASS_EVIDENCE["share_9m26"] = PASS_EVIDENCE["d9m26"]["rev_ask"] / PASS_EVIDENCE["d9m26"]["fuel_ask"]

if __name__ == "__main__":
    d = simulate()
    print("history EBIT", [round(x) for x in [d['rev'][i] + d['cogs'][i] + d['pers'][i] + d['oth'][i] + d['da'][i] + d['rou_dep'][i] + d['special'][i] for i in range(3, 7)]])
    print("Q4E", {k: round(v, 1) for k, v in Q4E.items()})
    print("VALUE", {k: round(v, 2) for k, v in VALUE.items()}, "STORY", {k: round(v, 2) for k, v in STORY_VALUE.items()})
    print("switch px", _PX_BEAR, _PX_BULL, "implied", IMPLIED, "whatif", WHATIF_EXPECT)
    print("EPS", [round(x, 2) for x in PNL["eps"]], "NIBD", [round(x) for x in PNL["nibd"]], "other_adj", MARKET["other_adj"])


# ---- the deal, side by side (review 30 Nov, F1; advisor's decision 1): what the model puts on NLTG, what was paid, what tour operators trade at
def _deal_table():
    w = _wb_value(BASE)
    sa = _wb_value(STANDALONE, _mk(False), other_adj=VALUE["standalone_oa"])
    ev_nltg = w[1]["ev"] - sa[1]["ev"]                      # NLTG's value in the model (EV excl. leases, incl. the cross effects on tax and NWC)
    ltm_ebita = NLTG["ebita"] * SEKNOK
    e27 = _B["c"]["ebita"][1]
    eq_sa = VALUE["standalone"] * SHARES
    neutral = (eq_sa + DEAL["acq"] - DEAL["nibd_add"]) / (SHARES + DEAL["shares"])     # NLTG worth exactly the EV paid
    np27 = e27 * (1 - NLTG["tax"])
    tour = dict(TUI=dict(pe_fwd=5.1, pe_ttm=6.2, ev_ebitda=6.1), Jet2=dict(pe_fwd=7.8, pe_ttm=7.1, ev_ebitda=None),
                OnTheBeach=dict(pe_fwd=9.0, pe_ttm=12.6, ev_ebitda=None))   # Yahoo Finance, 27 Nov 2026 close (TUI1.DE 6.84 EUR, JET2.L 1 260p, OTB.L 151p)
    pe_med = statistics.median([v["pe_fwd"] for v in tour.values()])
    at_peers_eq = pe_med * np27                             # NLTG equity at the tour operators' forward P/E (incl. its own net cash)
    at_peers_ev = at_peers_eq - DEAL["net_cash_acq"]
    at_peers_ps = (eq_sa + at_peers_ev - DEAL["nibd_add"]) / (SHARES + DEAL["shares"])
    return dict(ev_model=ev_nltg, x_ltm_model=ev_nltg / ltm_ebita, x_27_model=ev_nltg / e27, ev_paid=DEAL["acq"], x_ltm_paid=DEAL["acq"] / ltm_ebita,
                x_27_paid=DEAL["acq"] / e27, neutral_ps=neutral, with_ps=VALUE["with_deal"], sa_ps=VALUE["standalone"], tour=tour, pe_med=pe_med,
                np27=np27, peers_ev=at_peers_ev, peers_ps=at_peers_ps, x_ltm_peers=at_peers_ev / ltm_ebita,
                transfer_ps=neutral - VALUE["standalone"], nltg_excess_ps=VALUE["with_deal"] - neutral)


DEAL_TABLE = _deal_table()
NLTG_DTA = dict(sek=578.0, note="NLTG's deferred tax asset (SGAAP, Dec 2025) reduces cash tax [NLTG-P p24]; not in the base (SGAAP figure, utilisation "
                                 "unknown, prospectus unread) – a what-if adds its PV")
NLTG_DTA["pv"] = sum(min(NLTG_DTA["sek"] * SEKNOK - 0.206 * sum(_B["c"]["ebita"][1:i]), 0.206 * _B["c"]["ebita"][i]) / (1 + _W0[0]) ** (STUB + i - 0.5)
                     for i in range(1, 4) if NLTG_DTA["sek"] * SEKNOK - 0.206 * sum(_B["c"]["ebita"][1:i]) > 0)
