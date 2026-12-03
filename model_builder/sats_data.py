"""SATS ASA – real case data for the Equity Research DCF toolkit (third edition, 3 December 2026).

Same interface as example_data.py. All figures in NOKm unless stated. History 2019A-2025A, forecast 2026E-2033E,
valuation date 2 December 2026 (last close before the model date 3 December 2026; balance sheet of 30 September 2026).
First edition 6 October 2026 (price 39.75, balance sheet 30 June 2026); second edition 2 November 2026 after the Q3 2026
report (price 43.95, DCF 54.4, target 58, BUY); third edition 3 December 2026: 2026E = nine months reported + an explicit
Q4 2026E, the forecast balance sheet rolled from 30 Sep 2026, the cost of capital rebuilt (home-index peer betas, the
10-year yield on the valuation date, the size premium as ANALYSE.md's table gives it), the share count after the
buybacks to 1 Dec 2026 (DECISIONS.md 2026-12-03).

Sources (all public; the quarterly reports are at satsgroup.com/reports-presentations; examples/SATS/data/KILDER.md)
  [Q4-19] ... [Q4-25]  SATS ASA fourth-quarter interim reports 2019-2025: full-year P&L, balance sheet and cash flow,
                       note 2 (segments), note 4 (shares), notes 6-8 (intangibles, PP&E, right-of-use assets) and the
                       country pages (clubs, members, ARPM). Each year is taken from the latest report that shows it.
  [Q2-26]  SATS ASA Q2 2026 interim report and presentation (Aug 2026): H1 2026, balance sheet 30 June 2026
  [Q3-26]  SATS ASA Q3 2026 interim report (27 Oct 2026; storage.mfn.se/355c2041-386d-46a0-a9b3-97d7629599e8/
           sats-asa-q3-2026-report.pdf): income statement p11, balance sheet p13, equity p14, cash flow p15, segments p18-19,
           shares note 4 p20, borrowings note 5 p21, country pages p6-9, outlook p3/p10
  [Q4-25]  SATS ASA Q4 2025 interim report (10 Feb 2026): the Q4 2025 quarter (revenue, cost lines, lease cash payments,
           cash flow) that the Q4 2026E build starts from
  [NW]     Oslo Børs NewsWeb (newsweb.oslobors.no/message/<id>): buyback status 23 Nov (687182), buyback programme completed
           1 Dec (687923: 2 235 077 shares for NOK 99 998 806; 6 283 655 treasury shares), new programme of up to NOK 300m /
           10m shares to the 2027 AGM (687949, 1 Dec 2026), primary-insider sales 5 and 11 Nov (685734, 685830, 686231)
  [CONS]   Consensus published by SATS (satsgroup.com/share-information/analyst-coverage-and-consensus, Modular Finance,
           7 contributors, last estimate updated 19 Nov 2026; read 3 Dec 2026): revenue, EBITDA, EBITDA before IFRS 16, net
           profit and members for Q4 2026E, 2026E and 2027E; mean target price. EPS: Yahoo Finance (5 analysts, 3 Dec 2026).
  [CMD-25] SATS ASA Capital Markets Day 2025: mid-term ambitions (EBITDA before IFRS 16 ~NOK 1.1bn, 8-12 openings a year,
           expansion capex NOK 7-8m per club, payback ~3 years, maintenance capex ~5% of revenue)
  [YF]     Yahoo Finance via yfinance (3 Dec 2026): SATS closes to 2 Dec 2026, peer and index closes for the betas (5y monthly
           to 30 Nov 2026), FX (SEK/NOK, EUR/NOK, DKK/NOK) for the Q4 2026E translation, peer balance sheets
  [ERE]    equity-research-engine comps run of 3 Dec 2026 (Yahoo Finance, lease-adjusted / pre-IFRS 16 multiples)
  [NB]     Norges Bank, Norwegian 10-year government bond (GOVT_GENERIC_RATES B.10Y.GBON): 4.217% on 2 Dec 2026; mean of the
           65 fixings 3 Sep-2 Dec 2026 4.443%
  [MACRO]  Norges Bank MPR 3/26 (Sep 2026), Riksbank MPR Sep 2026, Konjunkturinstitutet Sep 2026, PwC/NFF Risikopremien 2025
           (market risk premium, size premium table, long-term growth)
Rounding: the reports round every line to NOK 1m, so a few balance sheet lines carry a +/-1 difference to make the
balance sheet balance and the cash flow tie. EST marks a case team estimate; DERIVED a figure computed from reported ones;
everything else is reported. No broker research or paid databases are used, so the file can be published.
"""

YEARS = list(range(2019, 2026))

# ---- segments: A = Norway, B = Sweden, C = Finland + Denmark -----------------------------------------------------
# Revenue per country from the segment notes (note 2) of the Q4 reports. "Group functions and other"
# revenue (NOK 1-2m a year) is added to Norway so that the segments sum to reported group revenue.
SEG_REV = {
    "A": [1832, 1446, 1366, 1941, 2155, 2266, 2472],
    "B": [1308, 1354, 1256, 1377, 1597, 1708, 1898],
    "C": [847, 734, 625, 764, 982, 1090, 1139],          # Finland 343/326/292/361/466/501/516 + Denmark 504/408/333/403/516/589/623
}
# Members ('000) at year end per country [Q4 reports 2019-2025; Q4-20/Q4-21 for 2020].
SEG_VOL = {
    "A": [299, 280, 302, 325, 326, 332, 345],
    "B": [230, 216, 229, 244, 249, 248, 256],
    "C": [159, 132, 137, 152, 156, 153, 154],           # Finland 62/60/64/70/71/71/71 + Denmark 97/72/73/82/85/82/83
}
# Clubs at year end per country [Q4 reports]; group totals 248/253/262/275/276/272/273.
SEG_LOC = {
    "A": [103, 109, 112, 122, 119, 117, 120],
    "B": [79, 84, 88, 92, 95, 95, 93],
    "C": [66, 60, 62, 61, 62, 60, 60],                  # Finland 28/30/32/32/33/31/32 + Denmark 38/30/30/29/29/29/28
}
LOCATIONS = [sum(SEG_LOC[k][i] for k in "ABC") for i in range(7)]

HIST = dict(
    # ---- income statement (costs negative) ----
    revA=SEG_REV["A"], revB=SEG_REV["B"], revC=SEG_REV["C"],
    cogs=[-115, -122, -106, -162, -137, -143, -146],                # income statements; 2022 as restated in the Q4 2023 report
    pers=[-1463, -1352, -1399, -1572, -1677, -1861, -2055],         # personnel expenses; 2022 restated (15m moved to COGS)
    oth=[-925, -925, -924, -1208, -1136, -1119, -1199],             # other operating expenses (2021: -925 reported, -924 so EBITDA = 818)
    da=[-211, -239, -237, -260, -238, -212, -219],                  # D&A of owned assets = total D&A less right-of-use depreciation
    rou_dep=[-761, -806, -805, -860, -940, -985, -998],             # depreciation of right-of-use assets (note 8, "depreciation charge")
    special=[0, -78, 0, 0, 0, 0, 0],                                # 2020 impairment of assets held for sale [Q4-20]
    netfin=[-78, -71, -111, -92, -69, -64, -25],                    # net financial items less interest on lease liabilities
    lease_int=[-187, -196, -187, -189, -224, -246, -251],           # interest on lease liabilities (cash flow statements)
    tax=[-60, -70, 70, 15, -89, -108, -141],
    minority_pl=[0] * 7,
    lease_pay=[-937, -999, -987, -1041, -1171, -1208, -1243],       # instalments + interest [cash flow statements]
    # ---- balance sheet ----
    gw=[2351, 2458, 2425, 2478, 2535, 2570, 2587],                  # goodwill (note 6)
    intang=[113, 120, 144, 110, 93, 91, 80],                        # intangible assets less goodwill (software, trademarks, customer lists)
    ppe=[739, 758, 691, 723, 705, 792, 916],
    rou=[3912, 4568, 4077, 4161, 4570, 4657, 4769],
    other_nca=[239, 204, 247, 335, 278, 223, 215],                  # deferred tax assets, derivatives, other receivables
    inv=[41, 48, 57, 57, 55, 54, 61],
    rec=[136, 120, 117, 126, 136, 159, 161],
    oca=[292, 359, 297, 340, 329, 367, 338],                        # other receivables, prepayments, contract assets, derivatives
    cash=[165, 456, 281, 345, 282, 371, 512],
    equity=[1223, 885, 483, 860, 1020, 1345, 1454],
    minority_bs=[0] * 7,
    debt_nc=[1293, 1938, 2090, 1970, 1721, 1440, 1480],
    debt_c=[8, 11, 12, 19, 17, 12, 9],
    lease_nc=[3521, 4167, 3632, 3666, 4009, 4090, 4189],
    lease_c=[767, 795, 820, 869, 929, 959, 987],
    deftax=[77, 126, 76, 71, 78, 56, 57],                           # deferred tax liability, non-current derivatives and other liabilities
    pay=[122, 119, 138, 116, 130, 178, 100],
    ocl=[977, 1050, 1085, 1104, 1079, 1204, 1363],                  # contract liabilities (prepaid memberships), public fees, tax, other
    # ---- cash flow (condensed) ----
    cfo=[1278, 1035, 811, 962, 1635, 1903, 2054],                   # reported CFO less interest paid on borrowings (+ interest received)
    capex=[-263, -229, -231, -255, -166, -285, -306],               # purchases less proceeds
    acq=[-58, -102, -9, -49, 0, 0, 0],                              # acquisitions net of cash (2019 fitness dk / FitnessXpress / Viscus; 2020 incl. sale of subsidiary -42; 2022 bolt-ons)
    div_paid=[-1032, 0, 0, 0, 0, 0, -127],                          # 2019 = pre-IPO distribution; 2025 = NOK 0.63 for FY2024
    fin_other=[820, 586, 241, 447, -361, -321, -237],               # debt, share issues (IPO 2019, rights issue 2022), buybacks, FX
    # ---- KPIs and per-share data ----
    volA=SEG_VOL["A"], volB=SEG_VOL["B"], volC=SEG_VOL["C"],
    locA=SEG_LOC["A"], locB=SEG_LOC["B"], locC=SEG_LOC["C"],
    locations=LOCATIONS,
    ftes=[None] * 7,                                                # FTEs not disclosed in the interim reports (close to 10 000 employees, mostly part-time)
    shares=[123.198, 170.664, 170.851, 196.915, 203.103, 204.426, 201.975],  # m, basic weighted-average shares as reported (note 4 "Earnings per share" of
                                                                    # the Q4 reports 2019-2025; EPS 1.52/-1.90/-2.65/-1.25/1.10/1.59/2.35) – review 3 Dec 2026 (F1).
                                                                    # The year-end counts (issued less treasury) are SHARES_YE below, used for market caps
    dps=[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.30],                        # for the fiscal year: 2025 = 0.63 (H1, paid 4 Sep 2025) + 0.67 (H2, paid Mar 2026) [Q2-26 presentation]
    price=[22.67, 23.10, 21.10, 8.84, 15.16, 26.50, 40.60],          # year-end close, Oslo Børs [YF]
)
SHARES_YE = [170.0, 170.8, 171.3, 202.7, 204.1, 204.5, 199.0]      # m, issued less treasury shares at the year end (note 4) – market caps in the report


def simulate():
    """Return the historical data dict (the name is kept for interface compatibility with example_data)."""
    out = {k: list(v) for k, v in HIST.items()}
    n = len(YEARS)
    for i in range(n):
        rev = out["revA"][i] + out["revB"][i] + out["revC"][i]
        ta = sum(out[k][i] for k in ["gw", "intang", "ppe", "rou", "other_nca", "inv", "rec", "oca", "cash"])
        tel = sum(out[k][i] for k in ["equity", "minority_bs", "debt_nc", "debt_c", "lease_nc", "lease_c", "deftax", "pay", "ocl"])
        assert abs(ta - tel) < 0.5, (YEARS[i], ta, tel)
        if i:
            d_cash = out["cash"][i] - out["cash"][i - 1]
            cf = sum(out[k][i] for k in ["cfo", "capex", "acq", "lease_pay", "div_paid", "fin_other"])
            assert abs(cf - d_cash) < 0.5, (YEARS[i], cf, d_cash)
        out.setdefault("rev", []).append(rev)
    return out


# ---- 2026 so far: nine months reported + one explicit fourth quarter (one Q4 number in model, preview and text) --------
# [Q3-26 p11, p13-15]. Read by audit.py C1/C2 and by the report's quarter preview (FY − YTD). All of the profit is to owners.
YTD = dict(period="9M 2026", months=9, rev=4249, ebitda=1674, np=435, np_sh=435,
           source="SATS ASA Q3 2026 interim report (27 Oct 2026) p11", date="27 Oct 2026")
NINE_M = dict(  # 9M 2026 lines used in the 2026E build [Q3-26 p11, p15, notes 6-8]
    rev={"A": 1984, "B": 1440, "C": 385 + 440}, cogs=109, pers=1550, oth=916,
    # Lease cost and owned D&A on the company's own APM basis, so that the model's 9M equals the sum of the reported quarters in QUARTERS
    # (one Q4 number in model, preview and text): EBITDA 1 674 less EBITDA before IFRS 16 of the three quarters (217 + 313 + 235 = 765) = 909
    # (DERIVED; IFRS 16 impact 910 in note 2, cash lease payments 728 + 185 = 913); owned D&A = 765 less EBIT before IFRS 16 (162 + 260 + 182 = 604)
    # = 161 (DERIVED; notes 6-7: 125 + 35 = 160).
    lease=1674 - (217 + 313 + 235),
    da=(217 + 313 + 235) - (162 + 260 + 182),
    capex=145, pbt=556, tax=121)
# Q4 2026E (EST) = the Q4 2025 quarter [Q4-25 p4, p11, p15, p18] moved by what Q3 2026 showed, in reported NOK:
#   revenue per country = Q4 2025 x Q3 2026 growth in local currency x the change in the NOK translation rate. Local growth = Q3 reported
#   growth / the Q3 FX ratio (Q3 2026 vs Q3 2025 average); the Q4 FX ratio = Oct 1-Dec 2 2026 average vs Q4 2025 average, held for December
#   [YF]: SEK 0.9291 -> 0.8877, EUR 0.9275 -> 0.9030, DKK 0.9261 -> 0.9022 – the krone kept strengthening, so Q4 reported growth is lower
#   than Q3's. Cost lines = Q4 2025 x their Q3 2026 y/y change x the same extra translation effect on the revenue-weighted foreign share.
_Q4_25 = dict(rev={"Norway": 630, "Sweden": 501, "Finland": 135, "Denmark": 162}, cogs=37, pers=565, oth=291, lease=310, ebitda=534,   # lease = IFRS 16 impact (cash 249 + 62)
              cfo=656, capex=97)
_Q3_GROWTH = {"Norway": 625 / 582, "Sweden": 442 / 444, "Finland": 120 / 120, "Denmark": 138 / 146}     # Q3 2026 / Q3 2025 reported [Q3-26 p6-9]
_FX_Q3 = {"Norway": 1.0, "Sweden": 0.9291, "Finland": 0.9275, "Denmark": 0.9261}                    # Q3 2026 avg / Q3 2025 avg [YF]
_FX_Q4 = {"Norway": 1.0, "Sweden": 0.8877, "Finland": 0.9030, "Denmark": 0.9022}                    # Oct 1-Dec 2 2026 avg / Q4 2025 avg [YF]
_rq4 = {c: _Q4_25["rev"][c] * _Q3_GROWTH[c] / _FX_Q3[c] * _FX_Q4[c] for c in _Q4_25["rev"]}
_fx_extra = sum(_Q4_25["rev"][c] * _FX_Q4[c] / _FX_Q3[c] for c in _rq4) / sum(_Q4_25["rev"].values())  # 0.979
Q4E = dict(rev_country=_rq4, rev=sum(_rq4.values()),
           cogs=_Q4_25["cogs"] * 34 / 35 * _fx_extra, pers=_Q4_25["pers"] * 465 / 461 * _fx_extra,
           oth=_Q4_25["oth"] * 293 / 295 * _fx_extra, lease=_Q4_25["lease"] * 299 / 310 * _fx_extra,   # IFRS 16 impact Q3 2026 299 vs 310 [Q3-26 note 2]
           da=NINE_M["da"] / 3,                                              # the nine-month run-rate of owned D&A
           capex=_Q4_25["capex"],                                            # Q4 2025 level (maintenance capex catches up in Q4; 9M 145)
           netfin=-70.0,                                                     # Q3 2026 net financial items incl. lease interest [Q3-26 p11]
           rou_dep=735 / 3, tax_rate=0.22)
Q4E["ebitda"] = Q4E["rev"] - Q4E["cogs"] - Q4E["pers"] - Q4E["oth"]
Q4E["ebitdaal"] = Q4E["ebitda"] - Q4E["lease"]
Q4E["np"] = (Q4E["ebitda"] - Q4E["da"] - Q4E["rou_dep"] + Q4E["netfin"]) * (1 - Q4E["tax_rate"])
# Q4 cash (EST): Q4 2025 cash flow from operations 656 [Q4-25 p15] + the change in EBITDA (same seasonal working-capital and tax pattern),
# less lease payments, capex and net bank interest (Q3 2026: -8 + 3 [Q3-26 p15]) – the cash generated after the 30 Sep balance sheet.
Q4E["fcf"] = _Q4_25["cfo"] + (Q4E["ebitda"] - _Q4_25["ebitda"]) - Q4E["lease"] - Q4E["capex"] - 5.0
# Buybacks after 30 Sep 2026: the 14 Aug programme was completed on 1 Dec (2 235 077 shares, NOK 99 998 806 [NW 687923]) of which 1 069 757
# shares / NOK 47m were in the 30 Sep accounts [Q3-26 note 4] -> NOK 53m in Oct-Nov (DERIVED). December: the new NOK 300m programme from
# 2 Dec to the AGM on 13 Apr 2027 [NW 687949], pro rata by Oslo Børs trading days (19 of ~87) -> NOK 65m (EST).
BB_OCT_NOV = round(99.998806 - 47.0, 1)
BB_DEC = 65.0
FY26 = dict(  # 2026E = 9M + Q4E – the targets the 2026 drivers below are solved to
    revA=NINE_M["rev"]["A"] + _rq4["Norway"], revB=NINE_M["rev"]["B"] + _rq4["Sweden"], revC=NINE_M["rev"]["C"] + _rq4["Finland"] + _rq4["Denmark"],
    cogs=NINE_M["cogs"] + Q4E["cogs"], pers=NINE_M["pers"] + Q4E["pers"], oth=NINE_M["oth"] + Q4E["oth"], lease=NINE_M["lease"] + Q4E["lease"],
    da=NINE_M["da"] + Q4E["da"], capex=NINE_M["capex"] + Q4E["capex"], np=YTD["np"] + Q4E["np"],
    members={"A": 345, "B": 257, "C": 72 + 78},     # year end = 30 Sep 2026 (Q4 2025 members were flat on Q3 2025: 755 vs 756) EST
    clubs={"A": 117, "B": 91, "C": 32 + 28})        # year end = 30 Sep 2026: no opening or closure announced for Q4 (ELIXIA Pirkkala opens 9 Jan 2027) EST
FY26["rev"] = FY26["revA"] + FY26["revB"] + FY26["revC"]


def _fit_2026():
    """The first forecast year of the workbook's location engine solved to FY26 (9M reported + Q4E): like-for-like members per club from the
    year-end members, price/mix from revenue, fixed-cost inflation from the lease payments (rent is the only fixed line the engine indexes alone),
    the variable cost shares from personnel and other opex, the COGS, D&A and capex shares from those lines. Python copy of Model!L (no openings)."""
    h = HIST
    out = {}
    for s in "ABC":
        loc0, vol0, rev0 = h["loc" + s][-1], h["vol" + s][-1], h["rev" + s][-1]
        net = FY26["clubs"][s] - loc0
        meq = loc0 + min(0, net)
        out["net" + s] = net
        out["lfl" + s] = FY26["members"][s] / (meq * vol0 / loc0) - 1
        out["price" + s] = FY26["rev" + s] / (rev0 * FY26["members"][s] / vol0) - 1
    L0, Lm1 = h["locations"][-1], h["locations"][-2]
    L1 = sum(FY26["clubs"].values())
    loc_g = ((L0 + L1) / 2) / ((L0 + Lm1) / 2) - 1
    cpi = FY26["lease"] / (-h["lease_pay"][-1]) / (1 + loc_g) - 1
    fix_real = (1 - COST_CAPITAL["central"]) * loc_g
    pers_fix = -h["pers"][-1] * COST_CAPITAL["pers_fixsh"] * (1 + cpi) * (1 + fix_real)
    oth_fix = -h["oth"][-1] * COST_CAPITAL["oth_fixsh"] * (1 + cpi) * (1 + fix_real)
    R = FY26["rev"]
    out.update(cpi=cpi, pers_var=(FY26["pers"] - pers_fix) / R, oth_var=(FY26["oth"] - oth_fix) / R, cogs=FY26["cogs"] / R,
               da=FY26["da"] / R, mcapex=FY26["capex"] / R, loc_g=loc_g, pers_fix=pers_fix, oth_fix=oth_fix)
    return out


# ---- latest quarter / market data (Inputs sheet) ----------------------------------------------------------------
MARKET = dict(
    company="SATS ASA", ticker="SATS", exchange="Oslo Børs", sector="Fitness clubs",
    currency="NOK", unit="NOKm", team="[Case team name]",
    model_date=(2026, 12, 3), val_date=(2026, 12, 2), price_date=(2026, 12, 2), bs_date=(2026, 9, 30),
    share_price=46.45,                # close Wed 2 Dec 2026, the last close before the model date [YF]; second edition 43.95 (30 Oct), first 39.75 (6 Oct)
    shares=190.911,                   # m, 197 194 588 issued (registered 2 Sep 2026, NewsWeb 681486) less 6 283 655 treasury shares on 1 Dec 2026 [NW 687923];
                                      # Yahoo sharesOutstanding 190 910 933 (3 Dec 2026). 30 Sep 2026: 192.1m [Q3-26 note 4]
    dilutive=1.1,                     # matching shares 2027-29: 124 072 + 703 411 + 281 633 = 1.1m [Q3-26 note 4]
    high52=46.95, low52=38.60,        # actual (unadjusted) closes, 12 months to 2 Dec 2026: 21 Aug 2026 / 4 Dec 2025 [YF] (review F9: 37.41 was the adjusted close)
    consensus_tp=51.86,               # mean of 7 contributors, Modular Finance consensus published by SATS, last update 19 Nov 2026 [CONS]; Yahoo mean 51.8 (5)
    cons_tp_source="MF via SATS",   # Modular Finance consensus on satsgroup.com; the report's front-page label for the consensus target
    debt_q=1340.0, cash_q=275.0, leases_q=4961.0,    # 30 Sep 2026 [Q3-26 p13, note 5]: borrowings 1 331 + 9 accrued interest; lease liabilities 4 023 + 938;
                                                     # the company's own net debt figure is 1 056 (nominal borrowings less cash)
    minority_q=0.0, associates_q=0.0, pension_q=0.0,
    other_adj=0.0,                    # set below (first-forecast-year bridge): Q4 2026E cash after the balance sheet less the stub, less Oct-Nov buybacks
    equity_q=1355.0,                  # equity to owners 30 Sep 2026 [Q3-26 p13]; no non-controlling interests
    # first forecast year partly reported (Inputs 7) – set below from the nine months and Q4E: dividends and buybacks paid in 2026, other equity
    # movements and the cash outside the model's FCFF, so that 2026E equity and net debt roll from the 30 Sep 2026 balance sheet
    div_fc1=271.0,                    # dividends paid in 2026: NOK 0.67 (Mar) + NOK 0.72 (Aug) = 271 [Q3-26 p15]; no dividend in Q4
    dps_paid_fc1=0.72,                # FY2026 DPS already paid (H1 2026, Aug 2026): the target's 12-month dividend is the rest of FY2026 + half of FY2027 (F12)
    shares_avg_fc1=195.43,            # m, weighted-average diluted shares 2026E (EST): 9M 196.466 [Q3-26 note 4] x 9 + Q4 ~192.3 x 3 (192.0 to 16 Nov,
                                      # buybacks 17 Nov-1 Dec, 190.9 + 1.1 matching shares less ~1.3m December buybacks) / 12 – EPS as reported (F1)
    peer_scen_derate=True,            # the peer leg moves with the scenario's exit-multiple de-/re-rating (bear -1.0x on 9.0x) – review F4
    rpu_fmt="n2",                     # revenue per member in NOK '000 a year with two decimals (layout fault 6)
    seg_a="Norway", seg_b="Sweden", seg_c="Finland & Denmark", vol_unit="Members ('000)",
    loc_label="clubs", rpu_label="revenue per member (NOK '000 a year)",   # report labels (segment history table)
    peer_lease=0,                     # peer multiples on a pre-IFRS 16 / lease-adjusted basis (engine comps)
    peer_year=2,                      # 2027E column = peers' NTM consensus multiples; 2026E column = LTM
    fictional=False,
    data_note="Company data: SATS ASA interim reports Q4 2019-Q3 2026, the 2025 Capital Markets Day and NewsWeb (to 1 Dec 2026); prices, "
              "betas and EPS consensus: Yahoo Finance (3 Dec 2026); revenue/EBITDA consensus and target price: Modular Finance via satsgroup.com "
              "(19 Nov 2026); risk-free rate: Norges Bank (2 Dec 2026). Sources line by line in sats_data.py and examples/SATS/data/KILDER.md.",
    yahoo="SATS.OL", index_yahoo="OSEBX.OL", free_float="n.a. (not published by the company)",
    own_beta="SATS raw beta vs OSEBX: 0.69 (standard error 0.34, n = 61, R² 6%) on 5y monthly returns to 30 Nov 2026; 0.43 (0.19, n = 104, R² 5%) "
             "on 2y weekly returns (Yahoo adjusted closes; case calculation). Shown, not used: the standard error is half the estimate",
    beta_note="Raw betas: OLS of 5y monthly returns (Dec 2021-Nov 2026, n = 61) on each peer's home index – Basic-Fit vs AEX, Planet Fitness and Life "
              "Time vs S&P 500, The Gym Group vs FTSE All-Share (Yahoo adjusted closes, case calculation; standard errors in the report). Blume "
              "(0.67 x raw + 0.33), unlevered with D/E = financial debt excl. leases / market cap [ERE, 3 Dec 2026]. The WACC uses the median of "
              "the four fitness operators; the Nordic retailers (betas from the Europris case, 26 Nov 2026) are shown and excluded.",
    beta_blume_column=True,
    cons_note="Source: equity-research-engine comps run on Yahoo Finance data, 3 Dec 2026 (intraday prices of the day; FX of the day). Pre-IFRS 16 "
              "multiples (rent above EBITDA, leases not in EV). LTM = last twelve months (Basic-Fit and The Gym Group: FY2025, the latest full "
              "year Yahoo holds); NTM = next-twelve-months consensus; EV/EBITDA NTM = NTM revenue at the LTM margin; EV/EBIT NTM DERIVED = EV / "
              "(NTM EBITDA less LTM D&A).",
)

# ---- cost structure and capital allocation (Drivers, section E) ----
COST_CAPITAL = dict(pers_fixsh=0.70, oth_fixsh=0.60, central=0.30, lev_t=1.10, bb_on=1, bb_g=0.06)
# Club staff, rent-related services and IT are fixed per club; total overhead costs NOK 646m in 2025 = 30% of the fixed base.
# Leverage: the target range was widened to 1.0-2.0x NIBD/EBITDA before IFRS 16 in the Q3 2026 report and leverage has been 1.1x
# for four quarters in a row [Q3-26 p3, p10]; distribution >= 50% of net profit through semi-annual dividends and buybacks. The
# second edition's 1.25x was "midway between 1.1x and the old 1.5x lower end"; with the lower end now 1.0x the model holds the
# observed 1.1x (third edition). The DCF value per share does not depend on it; EPS and the dividend path do.

FIT26 = _fit_2026()      # the 2026 drivers that make 2026E = 9M reported + Q4E (see the YTD block)

def _wb_forecast(base, scen=None):
    """Python copy of the workbook's location engine (verify_dcf.forecast, mode 2, COGS share of revenue): revenue, EBIT adj. margin and the
    fixed personnel base per forecast year for a driver set – used to solve the margin path below and the what-if paths."""
    scen = scen or {}
    h = HIST
    r1, r2, r3 = ENGINE["ramp"] if "ENGINE" in globals() else (0.35, 0.75, 0.95)
    rev = {s_: h["rev" + s_][-1] for s_ in "ABC"}
    vol = {s_: h["vol" + s_][-1] for s_ in "ABC"}
    loc = {s_: h["loc" + s_][-1] for s_ in "ABC"}
    meq, mpl = dict(loc), {s_: vol[s_] / loc[s_] for s_ in "ABC"}
    opens = {s_: [0.0, 0.0, 0.0] for s_ in "ABC"}
    L_prev = float(sum(loc.values()))
    avg_prev = (L_prev + h["locations"][-2]) / 2
    pers_fix = -h["pers"][-1] * COST_CAPITAL["pers_fixsh"]
    oth_fix = -h["oth"][-1] * COST_CAPITAL["oth_fixsh"]
    lease = -h["lease_pay"][-1]
    out = dict(rev=[], m=[], pers_fix=[])
    for i in range(8):
        L_tot = 0.0
        for s_ in "ABC":
            net = base["net" + s_][i]
            op = max(0.0, net)
            loc[s_] += net
            o3, o2, o1 = opens[s_]
            meq[s_] = meq[s_] + min(0.0, net) + op * r1 + o1 * (r2 - r1) + o2 * (r3 - r2) + o3 * (1 - r3)
            opens[s_] = [o2, o1, op]
            mpl[s_] *= 1 + base["lfl" + s_][i]
            v = meq[s_] * mpl[s_]
            rev[s_] = rev[s_] * v / vol[s_] * (1 + base["price" + s_][i])
            vol[s_] = v
            L_tot += loc[s_]
        R = sum(rev.values())
        avg = (L_prev + L_tot) / 2
        loc_g = avg / avg_prev - 1
        fix_real = (1 - COST_CAPITAL["central"]) * loc_g
        pers_fix *= (1 + base["cpi"][i]) * (1 + fix_real)
        oth_fix *= (1 + base["cpi"][i]) * (1 + fix_real)
        lease = lease * (1 + base["cpi"][i]) * (1 + loc_g)
        costs = R * base["cogs"][i] + pers_fix + R * base["pers_var"][i] + oth_fix + R * base["oth_var"][i] + lease
        out["rev"].append(R)
        out["m"].append((R - costs - R * base["da"][i]) / R)
        out["pers_fix"].append(pers_fix)
        L_prev, avg_prev = L_tot, avg
    return out


# ---- base case forecast drivers, 2026E-2033E ---------------------------------------------------------------------
# 2026 (first column) is solved by _fit_2026() to nine months reported + Q4E: price/mix and like-for-like per segment, the year-end
# clubs, the fixed-cost inflation from the lease payments, the cost shares. 2027-2033 are the second edition's drivers except the
# variable personnel and other-opex shares, which are re-based to the 2026 run-rate for every year (third edition; DECISIONS.md).
_f = lambda key, tail: [FIT26[key]] + list(tail)       # noqa: E731
BASE = dict(
    # segment mode (revenue build 1) – kept for the switch, not used in the base case
    volA=[0.020, 0.018, 0.016, 0.014, 0.012, 0.010, 0.010, 0.010],
    priceA=_f("priceA", [0.035, 0.030, 0.028, 0.025, 0.025, 0.025, 0.025]),   # 2026 solved: ~+7.6% revenue per year-end member (9M ARPM +6% [Q3-26 p6])
    volB=[0.020, 0.018, 0.016, 0.014, 0.012, 0.010, 0.010, 0.010],
    priceB=_f("priceB", [0.030, 0.030, 0.025, 0.025, 0.025, 0.025, 0.025]),   # 2026 solved (reported NOK: ARPM +1% 9M, the SEK down ~7%);
                                                                           # Swedish KPIF ~1.5-2% and Nordic Wellness/Fitness24Seven capacity leave less room than in Norway
    volC=[0.010, 0.012, 0.012, 0.010, 0.010, 0.008, 0.008, 0.008],
    priceC=_f("priceC", [0.025, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025]),   # 2026 solved: Denmark VAT on group training/PT from 1 Jan 2026, EUR/DKK translation
    # location mode (revenue build 2): like-for-like growth in members per mature club and net new clubs
    lflA=_f("lflA", [0.008, 0.006, 0.005, 0.004, 0.003, 0.003, 0.003]),       # 2026 solved to 345k members on 117 clubs (+2.6% per club)
    lflB=_f("lflB", [0.012, 0.010, 0.008, 0.006, 0.005, 0.004, 0.003]),       # 2026 solved to 257k members on 91 clubs
    lflC=_f("lflC", [0.008, 0.008, 0.006, 0.005, 0.004, 0.003, 0.003]),       # 2026 solved to 150k members on 60 clubs (Denmark -4% y/y)
    netA=_f("netA", [5, 5, 4, 4, 3, 3, 3]),          # 2026: year end = 30 Sep 2026 (273 -> 268 clubs, net -5 in 9M: Norway -3, Sweden -2) [Q3-26 p4, p6-7]; 18 clubs committed
    netB=_f("netB", [1, 2, 2, 2, 2, 1, 1]),          # through 2028 and 8-12 openings a year planned from 2027 [Q3-26 p3, p10] – we model 7-8 net
    netC=_f("netC", [1, 1, 2, 2, 1, 1, 1]),          # (the lower end less closures), 5 from 2031; ELIXIA Pirkkala opens 9 Jan 2027 (company release 24 Nov 2026)
    cogs=_f("cogs", [0.0265] * 7),                   # 2026 solved (9M 2.6%); 2.65% of revenue in 2025 (retail and PT cost of sales)
    pers_var=[FIT26["pers_var"]] * 8,                # re-based: 2026E personnel 37.1% of revenue on a fixed base that fell with the krone and six fewer clubs –
                                                     # the variable part is 12.6% of revenue (second edition 11.2% = 30% x the 2025 ratio 37.3%)
    oth_var=[FIT26["oth_var"]] * 8,                  # re-based to 2026E (second edition 8.7%); from 2028 raised by the margin path below
    cpi=_f("cpi", [0.0325, 0.030, 0.030, 0.030, 0.030, 0.030, 0.030]),       # fixed-cost inflation. 2026 solved from the lease payments (9M -2%, Q4E with the
                                                     # stronger krone): -2.6% in reported NOK. 2027: 3.25% = Norwegian wages 4.0% / Swedish 3.4% (Norges Bank
                                                     # MPR 3/26, KI Sep 2026) on ~60% of the fixed base and CPI-indexed rent (NO 2.6%, SE ~2%) on the rest; 3.0% thereafter
    fix_real=[0.010] * 8,           # segment mode only
    lease=[0.226] * 8,              # segment mode only: lease payments 22.6% of revenue in 2025
    da=_f("da", [0.040] * 7),       # 2026 solved (9M PP&E depreciation + amortisation 160, Q4 at the run-rate); 4.0% of revenue after (2025: 219 / 5 509)
    mcapex=_f("mcapex", [0.050] * 7),               # 2026 solved (9M 145 + Q4E 97); ~5% of revenue after (CMD 2025)
    s2c=[2.0] * 8,                  # segment mode only
    capex_loc=[9.0, 9.3, 9.6, 9.8, 10.1, 10.3, 10.6, 10.8],            # NOKm per new club, case team estimate; 2019: total capex 325 less maintenance 229 = 96 for 9 openings [Q4-19]
    nwc=[-0.160] * 8,               # prepaid memberships keep NWC at about -16% of revenue at the year end (2025: -16.4%); 30 Sep 2026 -640 is the seasonal low
    tax=[0.22] * 8,                 # Norwegian rate; effective 21.8% in 9M 2026 [Q3-26 p11]
    payout=[0.50, 0.50, 0.55, 0.55, 0.60, 0.60, 0.60, 0.60],           # semi-annual dividends (NOK 0.72 for H1 2026) ~ 50% of 2026E net profit
    rate_debt=[0.050, 0.048, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045],  # multi-currency RCF (NOK 2.5bn, to Jul 2029 [Q3-26 note 5]); NIBOR ~4.6% + ~175bp on the NOK
                                                                       # part, SEK/EUR tranches lower; the NOK 694m swap at 1.751% matured 28 Oct 2026 [Q3-26 p26]
    rate_cash=[0.030] * 8,
    lease_int=[0.20] * 8,           # 251 / 1 243 in 2025; 185 / 913 in 9M 2026
    min_share=[0.0] * 8,
)

# ---- the margin path (review of 3 Dec 2026, F3; advisor's decision): the base EBIT adj. margin (before IFRS 16) ends at 15.0 % in 2033, not the
# 16.5 % the drivers above give. 16.5 % is above every listed company-operated fitness peer on a lease-adjusted basis (Life Time 13.5 %, Basic-Fit
# 4.8 %, The Gym Group 5.2 %; fitness median 9.4 % – PEERS, engine comps 3 Dec 2026; Planet Fitness 29.8 % is a franchisor). 2026E and 2027E stay as
# the drivers give them (14.3 % / 14.85 %); from 2028 the margin glides in a straight line to 15.0 % in 2033. The mechanism is the variable
# other-opex share (Drivers b_oth_var): what the drivers would add above the glide is spent on holding the price premium (marketing, product,
# staffing of group training) – a margin judgement (a ceiling from the peers), not a forecast of a cost line. The uncapped path is a what-if.
OTH_VAR_UNCAPPED = list(BASE["oth_var"])
MARGIN_2033 = 0.150
_m0 = _wb_forecast(BASE)["m"]
MARGIN_PATH = _m0[:2] + [_m0[1] + (MARGIN_2033 - _m0[1]) * k / 6 for k in range(1, 7)]
BASE["oth_var"] = [v + (m_ - t) for v, m_, t in zip(OTH_VAR_UNCAPPED, _m0, MARGIN_PATH)]


def _oth_for_margin(path):
    """The b_oth_var row that gives the EBIT adj. margin `path` (8 years; None = keep the base) – the margin moves 1:1 with the variable share."""
    m_ = _wb_forecast(BASE)["m"]
    return [v + (a - t) if t is not None else v for v, a, t in zip(BASE["oth_var"], m_, path)]


def _glide(target):
    return [None, None] + [MARGIN_PATH[1] + (target - MARGIN_PATH[1]) * k / 6 for k in range(1, 7)]


_FC = _wb_forecast(BASE)

SCENARIO_ADJ = [  # key, label, bear, base, bull, comment
    # Bear = one story: low-cost chains (Nordic Wellness 450+ clubs, Fitness24Seven, EVO) cap price increases at about 2% while
    # Nordic wages keep growing ~3.5-4% – operating leverage runs in reverse and the EBIT adj. margin falls to ~9.5% by 2033
    # Bull = the CMD 2025 ambition delivered: ~10 openings a year, ARPM growth of 3-4% and Sweden's margin closing in on Norway's.
    # Both start in 2027E (ENGINE scen_from); the values are read from the workbook (report: scenario table). Probability-weighted ~ base.
    ("vol", "Volume / like-for-like growth, all segments (pp p.a.)", -0.0025, 0.0, 0.0025,
     "Churn rises as low-cost chains add capacity in the big cities / stronger member intake and utilisation"),
    ("price", "Price/mix growth, all segments (pp p.a.)", -0.0075, 0.0, 0.005,
     "ARPM growth falls to ~2% (Swedish price competition, Danish VAT) / premium mix and group training lift ARPM"),
    ("open", "Net new locations per segment per year (count, location mode)", -1, 0, 1,
     "Roll-out stays at the committed pipeline / reaches the upper half of the 8-12 target"),
    ("cogs", "COGS in % of revenue (pp)", 0.0, 0.0, 0.0, "Retail and PT cost of sales"),
    ("pers", "Personnel expenses, variable part (pp of revenue)", 0.002, 0.0, -0.002, "Wage inflation above ARPM growth vs. productivity"),
    ("oth", "Other opex, variable part (pp of revenue)", 0.001, 0.0, -0.001, "Marketing to defend the member base vs. scale"),
    ("capex", "Maintenance capex in % of revenue (pp)", 0.000, 0.0, 0.000, "Unchanged – the clubs are kept up in every scenario"),
    ("tg", "Terminal growth (pp)", 0.0, 0.0, 0.0025, "Long-term growth (Bear keeps 2.0% – the damage is in the margin)"),
    ("exit", "Exit multiple, EV/EBITDAaL (x)", -1.0, 0.0, 1.0, "Multiple de-/re-rating"),
    ("prob", "Scenario probability (for weighted value)", 0.25, 0.50, 0.25, "Must sum to 100%"),
]

TERMINAL = dict(tg=0.020, ronic=0.25, tax=0.22, exit=9.0)
# RONIC 25% (case team estimate): a new club costs NOK 7-8m [CMD-25] (we use NOK 9m) and pays back in about three years,
# i.e. ~30% a year before tax; the group ROIC on goodwill-laden invested capital is ~19% (2025). 25% assumes competition
# erodes the marginal return in perpetuity. Terminal growth 2.0% = the PwC/NFF 2025 survey median. Exit 9.0x EV/EBITDAaL
# (cross-check only) vs. SATS at ~10x LTM Q3 2026 (EV ~10.0bn / EBITDA before IFRS 16 988m) at NOK 46.45.
# NOTE check 21 on the Checks sheet (return on new capital in the explicit period vs. the terminal RONIC) flags a WARNING for
# SATS: most of the growth comes from price increases and utilisation of existing clubs, which need no capital, and prepaid
# memberships make NWC a source of funds – be ready to explain this rather than tuning it away.

# ---- cost of capital (third edition: DECISIONS.md 2026-12-03) -------------------------------------------------------
# Beta: the four listed fitness-club operators regressed on their home indices, 5y monthly to 30 Nov 2026 (Yahoo adjusted closes; case
# calculation, reproducible from the closes): raw beta, standard error, n, R². Blume (0.67 x raw + 0.33), unlevered at D/E ex leases [ERE].
HOME_BETAS = {  # peer: (index, window, raw beta, standard error, n, R²)
    "Basic-Fit": ("AEX", "5y monthly", 0.815, 0.270, 61, 0.134), "Planet Fitness": ("S&P 500", "5y monthly", 0.979, 0.315, 61, 0.140),
    "Life Time Group": ("S&P 500", "5y monthly", 1.429, 0.379, 61, 0.194), "The Gym Group": ("FTSE All-Share", "5y monthly", 1.372, 0.393, 61, 0.171)}
HOME_BETAS_2Y = {"Basic-Fit": (1.196, 0.228, 104), "Planet Fitness": (0.028, 0.243, 104), "Life Time Group": (0.749, 0.201, 104),
                 "The Gym Group": (0.604, 0.198, 104)}       # 2y weekly to 27 Nov 2026 – shown only: Planet Fitness' 0.03 (R² 0 %) shows how unstable short windows are
OWN_BETA = {"5y monthly": (0.688, 0.342, 61, 0.064), "2y weekly": (0.428, 0.185, 104, 0.050)}   # SATS vs OSEBX: raw, standard error, n, R²
RF_SPOT, RF_3M = 0.04217, 0.04443   # Norwegian 10-year government bond 2 Dec 2026; mean of the 65 fixings 3 Sep-2 Dec 2026 [NB]
WACC_INPUTS = dict(rf=RF_SPOT, erp=0.050, size=0.0, specific=0.0, spread=0.0175, target_dv=0.15, blume=1,
                   beta_peers=["Basic-Fit", "Planet Fitness", "Life Time Group", "The Gym Group"],
                   rf_label="Risk-free rate (10-year Norwegian government bond, 2 Dec 2026)",
                   rf_note="Norges Bank 4.217% on 2 Dec 2026; 3-month mean 4.443% (sensitivity, what-if runs)")
# rf = Norway's 10-year yield on the valuation date (ANALYSE.md 1.2); the 3-month average is a what-if, not the base. ERP 5.0% = PwC/NFF
# Risikopremien 2025 median. Size premium 0%: ANALYSE.md 1.2 gives 0% for equity above NOK 5bn (SATS NOK 8.9bn at 46.45). The first and
# second editions used 1.0% ("about the survey average above NOK 5bn") – that is not the table; 1.0% is kept as a what-if and the
# inconsistency is listed for the author. Spread 175bp over NIBOR on the bank facility. Target D/(D+E) 15% (unchanged). SATS's own
# regression beta (OWN_BETA) is shown beside the peer median and not used: R² 6%, standard error half the estimate.

# ---- revenue build (Inputs) and location engine (Drivers, section F) ----
ENGINE = dict(rev_mode=2, ramp=(0.35, 0.75, 0.95), util_tol=0.15,   # new clubs reach ~3-year payback / mature volume in year three
              scen_from=1)    # 2026E = 9M reported + Q4E in every scenario; the bear/bull adjustments start in 2027E (DECISIONS.md 2026-11-30)


# ---- first forecast year: equity and net debt roll from the 30 Sep 2026 balance sheet (Inputs 7; DECISIONS.md 2026-12-03) --------------
# The workbook rolls 2026E from 31 Dec 2025 with full-year flows. The items below make its 2026E land on the reported 30 Sep 2026 balance sheet
# plus Q4E, item by item; nothing is a free plug – the one derived line is the gap between the driver-based 2026E free cash flow and the cash
# actually reported for 9M plus Q4E, and it is shown.
_R26 = FY26["rev"]
_EAL26 = _R26 - FY26["cogs"] - FY26["pers"] - FY26["oth"] - FY26["lease"]          # EBITDA after leases 2026E = 9M 761 + Q4E
_NIBD25 = HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1]              # 977
_NETFIN_FORMULA = -_NIBD25 * BASE["rate_debt"][0]                                  # the workbook's interest on opening net debt
_PBT26 = FY26["np"] / (1 - BASE["tax"][0])
NETFIN_FC1 = round(_PBT26 - (_EAL26 - FY26["da"]) - _NETFIN_FORMULA, 1)            # so that 2026E net profit = 9M 435 + Q4E (DERIVED)
_NWC25 = HIST["inv"][-1] + HIST["rec"][-1] + HIST["oca"][-1] - HIST["pay"][-1] - HIST["ocl"][-1]
FCFF_2026_MODEL = ((_EAL26 - FY26["da"]) * (1 - BASE["tax"][0]) + FY26["da"] - FY26["capex"] - (BASE["nwc"][0] * _R26 - _NWC25))
STUB = 29 / 365                                                                    # 2 Dec -> 31 Dec 2026, as the workbook computes it (Inputs stub)
NIBD26_TARGET = (MARKET["debt_q"] - MARKET["cash_q"]) - Q4E["fcf"] + BB_OCT_NOV + BB_DEC   # 30 Sep 2026 reported, less Q4E cash, plus Q4 buybacks
BB_FC1 = 372.0 + BB_OCT_NOV + BB_DEC              # buybacks: 9M 372 [Q3-26 p15] + Oct-Nov 53 (DERIVED) + December 65 (EST)
EQ_OTHER_FC1 = 30.0 + 9.0 + 70.0                  # 9M: own shares sold to employees 30, share-based payments 9, translation differences (OCI) 70 [Q3-26 p14]
CF_NAMED = {  # cash and non-cash movements in net debt in 9M 2026 that the model's FCFF does not hold [Q3-26 p13, p15]
    "Borrowings down without repayment (FX translation of SEK/EUR debt: 1 489 -> 1 340)": 149.0,
    "Own shares sold to employees": 30.0, "FX effect on cash": 20.0, "Other financial items": 14.0,
    "Loans to related parties": -9.0, "Right-of-use assets purchased": -3.0, "Proceeds from sale of PP&E": 1.0}
_OTHER_CF = (_NIBD25 - (FCFF_2026_MODEL + (_NETFIN_FORMULA + NETFIN_FC1) * (1 - BASE["tax"][0])) + MARKET["div_fc1"] + BB_FC1 - NIBD26_TARGET)
CF_NAMED["Cash reported for 9M + Q4E above the driver-based 2026E free cash flow (DERIVED)"] = round(_OTHER_CF - sum(CF_NAMED.values()), 1)
Q4_CASH_ADJ = Q4E["fcf"] - STUB * FCFF_2026_MODEL   # Q4E cash after the balance sheet that the stub does not value (EST)
MARKET.update(
    netfin_fc1=NETFIN_FC1, eq_other_fc1=EQ_OTHER_FC1, other_cf_fc1=round(_OTHER_CF, 1),
    bb_fc1=round(BB_FC1, 1), bb_fc1_after=BB_DEC,
    other_adj=round(Q4_CASH_ADJ - BB_OCT_NOV, 1),   # EV bridge: + Q4E cash not in the stub (EST) - Oct-Nov buybacks (the share count is after them)
)

# ---- consensus (Consensus sheet; reported IFRS 16 basis) ----
CONSENSUS = dict(  # revenue and EBITDA (reported, IFRS 16): Modular Finance consensus published by SATS, 7 contributors, last estimate updated
    # 19 Nov 2026, read 3 Dec 2026 [CONS]; EPS: Yahoo Finance, 5 analysts, 3 Dec 2026 [YF] (the company page has net profit 577 / 687 but no EPS line).
    # EBIT and DPS: not published.
    source="Modular Finance consensus via satsgroup.com (revenue, EBITDA; 7 contributors, 19 Nov 2026) and Yahoo Finance (EPS; 5 analysts, 3 Dec 2026)",
    date=(2026, 11, 19), n=7, buy=3, hold=2, sell=0,     # Yahoo recommendation split 3 Dec 2026: 1 strong buy, 2 buy, 2 hold
    rev=[5668, 5950, None], ebitda=[2214, 2366, None], ebit=[None, None, None], eps=[2.97, 3.60, None], dps=[None, None, None],
)
CONSENSUS_Q = dict(  # Q4 2026E means [CONS]; EPS from Yahoo (4 analysts, 3 Dec 2026); the company page has no EBIT for the quarter
    source="Modular Finance consensus published by SATS (7 contributors, last update 19 Nov 2026); EPS Yahoo Finance (4 analysts, 3 Dec 2026)",
    date="19 Nov 2026", rev=1419, ebitda=540, ebitdaal=246, np=141, members=760, ebit_adj=None, eps=0.71,
)
VARIANT = [  # topic, our view, consensus view, why we differ (evidence), what proves it – and when, metric key, year (1-3)
    ("Operating leverage",
     "EBIT adj. margin from 11.7 % (2025) and 14.3 % (2026E, 9M + Q4E) to 15.0 % by 2033 – a peer ceiling; the drivers alone give 16.5 %",
     "Consensus is within ±1 % of us on 2026-27 revenue, EBITDA and EPS; the share price implies a 2033 margin below 2026E's (reverse DCF)",
     "~66-70 % of personnel and ~60 % of other opex are fixed per club. Q3 2026: revenue +7 % and opex excl. D&A +6 % currency adjusted (flat reported); "
     "rent −4 % on six fewer clubs; EBITDA before IFRS 16 +22 % to NOK 235m; 9M NOK 764m (+18 %) [Q3-26 p5, p11, p15]",
     "Q4 2026 report (9 Feb 2027): EBITDA before IFRS 16 for 2026 at or above NOK 1.0bn (ours 1 030, consensus 1 010); FY2027 margin ≥ 14 % (kill line)",
     "margin_gap", 2),
    ("Roll-out",
     "7-8 net openings a year in 2027-30 (the lower end of the 8-12 plan), each reaching mature volume in its third year",
     "Not published by line; the company page shows members of 784k for 2027E (+3 %) – consistent with a modest roll-out",
     "18 clubs committed through 2028 and 8-12 openings a year planned from 2027 [Q3-26 p3, p10]; ELIXIA Pirkkala opens 9 Jan 2027 (company release 24 Nov 2026)",
     "Q4 2026 report (9 Feb 2027): the 2027 opening list; kill line: fewer than 5 openings in 2027", "rev", 2),
    ("Capital returns",
     "Buybacks hold NIBD/EBITDA after leases at ~1.1x on top of a 50-60 % payout – the share count falls ~3-4 % a year (2027E buybacks need a renewed AGM mandate)",
     "The market values SATS on its ~3 % dividend yield and treats buybacks as one-offs (our reading)",
     "NOK 100m programme completed 1 Dec 2026 and a new one of up to NOK 300m / 10m shares to the 2027 AGM [NW 687923, 687949]; 9M 2026: NOK 372m of "
     "buybacks and NOK 271m of dividends against net profit of NOK 435m [Q3-26 p15]",
     "Q4 2026 report (9 Feb 2027): H2 dividend; AGM 13 Apr 2027: the renewed mandate", "eps", 2),
]
SCENARIO_STORIES = {  # story, what has to happen, signpost to watch (keep them short – they are printed on two slides)
    "bear": ("Low-cost chains cap price increases at ~1.5-2% while wages grow ~4%: operating leverage runs in reverse",
             "ARPM growth below +2% currency adjusted for two quarters and a falling member base",
             "ARPM and member growth per country; Swedish price points; the Danish member trend"),
    "base": ("Steady member growth, 7-8 net openings a year and ~3% price increases on a largely fixed cost base",
             "2026 EBITDA before IFRS 16 at or above NOK 1.0bn (9M: 764) and the 2027 openings delivered on schedule",
             "Country EBITDA margins (Norway >32%); clubs opened vs. the committed pipeline"),
    "bull": ("The CMD ambition delivered: ~10 openings a year, ARPM growth of 3-4% and Sweden's margin closing in on Norway's",
             "Sweden's country EBITDA margin above 25% for a full year and a higher opening target",
             "Sweden's country EBITDA margin; the opening target"),
}
# Kill criteria (review of 3 Dec 2026, F2): set where our own bear would trip them, on the measure the thesis is about. Kill lines: the FY2027
# EBIT adj. margin (bear 2027E ~14.0 %, base 14.85 %), members per club, cash conversion and – in KILL_TEXT – currency-adjusted ARPM for FY2027
# (base ~3.2 %, bear ~2.45 %). Reported-NOK price/mix and leverage are watch lines: the krone moves the first, the model holds the second at 1.1x.
# The 7th element is the latest observation (Q3 2026 report) that the Thesis sheet and audit C4 read instead of the last full year.
_LTM_REV = 5509 - 4081 + 4249                        # LTM Q3 2026 revenue 5 677 [Q3-26 p11]
KILL = [  # KPI label, Model row key, kill if ('below'/'above'), threshold, watch buffer, format ('pct'/'mult'), latest observation
    ("Kill: EBIT adj. margin (pre-IFRS 16), FY2027 (judged at the Q4 2027 report, Feb 2028)", "ebit_adj_m", "below", 0.140, 0.005, "pct",
     dict(latest=None, per="FY2027 not yet reported")),
    ("Kill: members per club, group, y/y (from Q4 2026, 9 Feb 2027)", "g_lflc", "below", -0.010, 0.010, "pct",
     dict(latest=round((752 / 268) / (756 / 274) - 1, 4), per="30 Sep 26 y/y")),        # 2 806 vs 2 759 members per club [Q3-26 p4]
    ("Kill: cash conversion, free cash flow / EBITDA bef. IFRS 16, LTM (from Q4 2026)", "cconv", "below", 0.350, 0.100, "pct",
     dict(latest=round(609 / (871 - 647 + 764), 4), per="LTM Q3 26")),                    # company FCF APM LTM 609 / 988 – a proxy for FCFF/EBITDAaL
    ("Watch line: price/mix in reported NOK, full year (FY2026, 9 Feb 2027)", "g_pxc", "below", 0.015, 0.010, "pct",
     dict(latest=round(626 / 609 - 1, 4), per="9M 26 ARPM y/y")),                        # ARPM 9M 626 vs 609, reported NOK [Q3-26 p4]
    ("Watch line: NIBD / EBITDA bef. IFRS 16 (any quarter)", "lev", "above", 2.00, 0.25, "mult",
     dict(latest=1.1, per="30 Sep 26")),                                                  # company leverage [Q3-26 p4]
]
# Criteria the workbook rows cannot carry (country and quarterly level), each with the latest observation for audit C4.
KILL_TEXT = [
    "Kill: group ARPM growth currency adjusted (the company's own figure) below +2.5 % for FY2027, judged at the Q4 2027 report (Feb 2028). Base "
    "~3.2 %, our bear ~2.45 % (EST); latest: +6-7 % in every country in Q3 2026. Reported NOK growth is not the test – the krone moves it.",
    "Watch line: EBIT adj. margin before IFRS 16, last twelve months, below 13.6 % (the LTM Q3 2026 level), from the Q4 2026 report (9 Feb 2027).",
    "Kill: Sweden country EBITDA margin before IFRS 16, last twelve months, back below the FY2025 level of 18.7 %, judged from Q4 2026 (LTM Q3 2026: 20.6 %).",
    "Kill: fewer than 5 club openings in 2027 against the plan of 8-12 (18 committed through 2028), judged at the Q4 2027 report (Feb 2028). The "
    "club count was 273 at 31 Dec 2025 and 268 at 30 Sep 2026 (net −5); the Q3 report does not split openings and closures.",
]
KILL_OBS = [  # label, observations (period, value), op, threshold, consecutive periods needed – for audit C4
    dict(label="Group ARPM growth, currency adjusted (company)", obs=[("Q3 26", 0.06)], op="below", threshold=0.025, n=1),
    dict(label="Sweden country EBITDA margin bef. IFRS 16, LTM", obs=[("FY 25", round(355 / 1898, 4)), ("LTM Q3 26", round((355 - 263 + 307) / (1898 - 1397 + 1440), 4))],
         op="below", threshold=0.187, n=1),
]

# Peers [ERE: equity-research-engine comps on Yahoo Finance data, 3 Dec 2026]. Market cap and EV in NOKm at Yahoo FX of the day. Multiples on
# a lease-adjusted (pre-IFRS 16) basis: FY0 = LTM (Basic-Fit, The Gym Group: FY2025), FY1 = NTM consensus, FY2 not available (blank – the
# Comps statistics ignore blanks). EBIT margin = LTM; growth = NTM revenue growth; D/E = financial debt excl. leases / market cap.
# EV/EBIT FY1 is DERIVED (Yahoo has no EBIT consensus): 1 / (1/EV-EBITDA NTM - (1/EV-EBITDA LTM - 1/EV-EBIT LTM)).
# Raw beta: fitness operators = own 5y monthly regression on the home index (HOME_BETAS); Nordic retailers = the Europris case's home-index
# regressions of 26 Nov 2026 (Europris: its own 5y monthly vs OSEBX; Rusta 3y weekly, listed Oct 2023) – shown, not in the WACC median.
PEERS = [  # name, country, mcap, ev, evs(3), evebitda(3), evebit(3), pe(3), ebit margin, growth, raw beta, D/E, tax
    ("Basic-Fit", "NL", 22615, 33947, (2.24, 1.72, None), (10.5, 8.1, None), (46.2, 20.0, None), (46.7, 16.1, None), 0.048, 0.114, 0.815, 0.58, 0.258),
    ("Planet Fitness", "US", 42558, 64548, (4.55, 4.34, None), (11.1, 10.6, None), (15.3, 14.3, None), (19.7, 15.7, None), 0.298, 0.057, 0.979, 0.57, 0.21),
    ("Life Time Group", "US", 107342, 119222, (3.67, 3.22, None), (15.7, 13.7, None), (27.1, 21.8, None), (26.2, 23.8, None), 0.135, 0.119, 1.429, 0.14, 0.21),
    ("The Gym Group", "UK", 3930, 4677, (1.49, 1.24, None), (7.9, 6.6, None), (28.5, 16.4, None), (35.8, 30.8, None), 0.052, 0.107, 1.372, 0.20, 0.25),
    ("Europris", "NO", 13862, 15311, (1.02, 0.97, None), (11.1, 10.5, None), (12.5, 11.8, None), (16.5, 13.1, None), 0.081, 0.051, 0.619, 0.13, 0.22),
    ("Kid", "NO", 6202, 7166, (1.71, 1.60, None), (11.9, 11.1, None), (15.7, 14.4, None), (19.9, 14.7, None), 0.109, 0.053, 0.756, 0.12, 0.22),
    ("Clas Ohlson", "SE", 30692, 28600, (2.32, 2.02, None), (16.9, 14.7, None), (18.6, 16.0, None), (25.5, 21.2, None), 0.124, 0.064, 1.031, 0.00, 0.206),
    ("Rusta", "SE", 10991, 10433, (0.85, 0.74, None), (10.7, 9.3, None), (13.4, 11.3, None), (19.4, 15.6, None), 0.063, 0.091, 0.946, 0.00, 0.206),
]


# ---- audit inputs (model_builder/audit.py; docs/research/03 failure modes). Reasons are the case's documented rationale;
# review them before publishing. Conflicts: to be filled by the author.
META = dict(
    sector="consumer", cyclical=False, commodity=None, binary_event=None, reporting_currency="NOK",
    last_share_issue=None,            # no share issue since the balance sheet date; buybacks only (share count of 1 Dec 2026)
    guidance=dict(ebit_margin=None),  # the CMD 2025 ambitions are in EBITDA before IFRS 16 and openings (report: targets table)
    conflicts=None,                   # author's holdings and other conflicts – to be filled by the author (VPFF Standard 3)
    disclosures=dict(
        author="Case author (private student case study)",
        price_datetime="2 Dec 2026, close (Oslo Børs, Yahoo Finance) – the last close before the model date 3 Dec 2026",
        rating_definitions="BUY: 12-month expected total return above the cost of equity + 5pp; SELL: below Ke − 5pp; HOLD in between",
        valuation_summary="70% DCF (FCFF after lease payments, value-driver terminal value) + 30% peer multiples, rolled forward 12 months",
        update_frequency="After each quarterly report",
        history_12m="6 Oct 2026: BUY, NOK 54 at 39.75 (first edition); 2 Nov 2026: BUY, NOK 58 at 43.95 (second edition); 3 Dec 2026: this edition",
        status="Private student case study; not investment research or advice",
    ),
    reasons=dict(
        A2="The bear is a cost/price story at the committed club pipeline (low-cost chains cap price increases while wages grow), not a volume collapse, "
           "so the revenue spread is narrow and the value spread comes from the margin; both scenarios start in 2027E (2026E is nine months reported). "
           "The deep bear is stress #4 (margins at the 2023-25 mean, SELL), named on page 1 and not given a probability.",
        A3="2026E (9M reported + Q4E) is already 14.3 % against 11.7 % in 2025. After the review the base is capped at 15.0 % in 2033 (a straight glide "
           "from 2027E's 14.85 %), below the 16.5 % the drivers give; the margin table on the valuation page shows 14 / 15 / 16.5 % and flat at 2026E.",
        A4="Fitness-only peers, lease-adjusted LTM EBIT margins: Basic-Fit 4.8 %, The Gym Group 5.2 %, Life Time 13.5 % (owned real estate), Planet Fitness "
           "29.8 % (a franchisor) – median 9.4 %. SATS earns 14.3 % in 2026E already; the base adds 0.7pp by 2033, not the drivers' 2.2pp.",
        A5="RONIC 25 %: a new club costs NOK 7-8m and pays back in about three years (CMD 2025); RONIC = WACC is a what-if run.",
        B19="The return on new capital in the explicit period is high because most growth is price and fuller clubs (no capital) and prepaid "
            "memberships fund working capital; the terminal value does not carry it – RONIC 25 % (RONIC = WACC shown) and the margin capped at 15.0 %.",
        B21="No size premium: ANALYSE.md 1.2 gives 0 % above NOK 5bn of equity (SATS ~NOK 8.9bn; PwC/FFN 2025 fig. 4.3.2 median 0.0 %). The first two "
            "editions used 1.0 % (the survey mean); that run is in the what-if file and the choice is listed for the author.",
    ),
)

if __name__ == "__main__":
    d = simulate()
    for i, y in enumerate(YEARS):
        rev = d["rev"][i]
        ebitda = rev + d["cogs"][i] + d["pers"][i] + d["oth"][i]
        ebit = ebitda + d["da"][i] + d["rou_dep"][i] + d["special"][i]
        pbt = ebit + d["netfin"][i] + d["lease_int"][i]
        np_ = pbt + d["tax"][i]
        print(y, "rev", rev, "EBITDA", ebitda, "EBITDAaL", ebitda + d["lease_pay"][i], "EBIT", ebit, "PBT", pbt, "NP", np_,
              "EPS", round(np_ / d["shares"][i], 2))


# ---- research report blocks (deck_builder/build_report.py) --------------------------------------------------------
# Quarterly series from the interim reports: group lines and, per country, revenue, country EBITDA before IFRS 16 (before
# group overhead), clubs, members ('000) and ARPM (NOK/month). Q4 2024-Q2 2025 from the comparative columns of the Q4 2025,
# Q1 2026 and Q2 2026 reports; Q3 2025 from the Q3 2026 report. ebit_adj = EBIT before IFRS 16 (company APM).
def _q(rev, ebitda, ebitdaal, ebit, ebit_adj, np_, eps, clubs, members, arpm, seg):
    names = ("Norway", "Sweden", "Finland", "Denmark")
    return dict(rev=rev, ebitda=ebitda, ebitdaal=ebitdaal, ebit=ebit, ebit_adj=ebit_adj, np=np_, eps=eps, clubs=clubs, members=members, arpm=arpm,
                seg={n: dict(rev=r, cebitda=c, clubs=k, members=m, arpm=a) for n, (r, c, k, m, a) in zip(names, seg)})


QUARTERS = dict(
    source="SATS ASA interim reports Q4 2025, Q1 2026, Q2 2026 and Q3 2026 (key figures, note 2 and the country pages)", date="27 Oct 2026", unit="NOKm",
    report_date="2027-02-09",
    rows={
        "Q4 2024": _q(1311, 474, 175, 181, 125, 75, 0.37, 272, 733, 598, [(584, 165, 117, 332, 589), (445, 74, 95, 248, 600), (132, 17, 31, 71, 623), (149, 12, 29, 82, 604)]),
        "Q1 2025": _q(1395, 493, 186, 192, 133, 94, 0.46, 273, 757, 624, [(633, 180, 118, 346, 622), (469, 74, 95, 254, 623), (133, 11, 31, 71, 626), (159, 12, 29, 86, 632)]),
        "Q2 2025": _q(1393, 580, 269, 274, 215, 162, 0.80, 273, 739, 621, [(626, 222, 119, 339, 609), (484, 99, 95, 250, 641), (128, 19, 31, 69, 611), (155, 14, 28, 82, 618)]),
        "Q3 2025": _q(1293, 502, 192, 198, 137, 98, 0.48, 274, 756, 576, [(582, 172, 119, 347, 566), (444, 89, 95, 256, 585), (120, 12, 32, 71, 575), (146, 9, 28, 82, 595)]),
        "Q4 2025": _q(1428, 534, 224, 228, 168, 121, 0.61, 273, 755, 630, [(630, 184, 120, 345, 607), (501, 92, 93, 256, 651), (135, 16, 32, 71, 634), (162, 26, 28, 83, 654)]),
        "Q1 2026": _q(1483, 526, 217, 220, 162, 106, 0.53, 272, 769, 649, [(682, 198, 119, 351, 653), (508, 82, 93, 262, 654), (136, 11, 32, 72, 635), (157, 22, 28, 84, 625)]),
        "Q2 2026": _q(1442, 615, 313, 318, 260, 196, 1.00, 270, 744, 635, [(677, 248, 118, 341, 652), (490, 120, 92, 254, 634), (129, 19, 32, 70, 606), (145, 16, 28, 79, 594)]),
        "Q3 2026": _q(1324, 533, 235, 241, 182, 133, 0.69, 268, 752, 590, [(625, 187, 117, 345, 607), (442, 105, 91, 257, 575), (120, 15, 32, 72, 566), (138, 16, 28, 78, 585)]),
    },
)
PEER_GROUPS = {"International fitness operators": ["Basic-Fit", "Planet Fitness", "Life Time Group", "The Gym Group"],
               "Nordic retail": ["Europris", "Kid", "Clas Ohlson", "Rusta"]}
EVENTS = [  # date, event, source
    ("2027-02-09", "Q4 2026 report (year-end)", "SATS financial calendar, satsgroup.com (Datablocks widget), read 3 Dec 2026; NewsWeb 684827"),
    ("2027-03-18", "Annual report 2026", "SATS financial calendar, read 3 Dec 2026"),
    ("2027-04-13", "Annual general meeting (buyback mandate; the NOK 300m programme runs to the AGM)", "SATS financial calendar, read 3 Dec 2026; NewsWeb 687949"),
    ("2027-04-27", "Q1 2027 report", "SATS financial calendar, read 3 Dec 2026"),
    ("2027-08-17", "Q2 2027 report", "SATS financial calendar, read 3 Dec 2026"),
    ("2027-10-19", "Q3 2027 report", "SATS financial calendar, read 3 Dec 2026"),
]
HISTORY = [  # date, rating, target, price at the call, note
    ("2026-10-06", "BUY", 54, 39.75, "First edition of the case (price 6 Oct 2026, balance sheet 30 Jun 2026)"),
    ("2026-11-02", "BUY", 58, 43.95, "Second edition after the Q3 2026 report (price 30 Oct 2026)"),
]

# ---- what-if runs (model_builder/whatif_runs.py reads this list; the report's flips cite these labels – CT['report']['whatif_cited']) -------
# Scenario and growth adjustments start in 2027E (2026E is nine months reported + Q4E in every run). SATS's own beta: raw 0.688 (OWN_BETA) ->
# Blume 0.791 -> unlevered at D/E ex leases 0.151 (borrowings 1 340 / market cap 8 868 at 46.45) = 0.709.
_BU_OWN = round((0.67 * OWN_BETA["5y monthly"][0] + 0.33) / (1 + (1 - TERMINAL["tax"]) * 1340 / (MARKET["share_price"] * MARKET["shares"])), 3)
_PERS26 = FY26["pers"] / FY26["rev"]
_OTH26 = FY26["oth"] / FY26["rev"]
WHATIF_RUNS = [
    ("Size premium 1.0% (the first and second editions)", [("c", "WACC", "size", 0.010)]),
    ("Risk-free rate at the 3-month average (4.443%)", [("c", "WACC", "rf", RF_3M)]),
    ("Risk-free 3-month average and size premium 1.0%", [("c", "WACC", "rf", RF_3M), ("c", "WACC", "size", 0.010)]),
    ("SATS's own beta (5y monthly vs OSEBX, unlevered 0.71)", [("c", "WACC", "bu_ovr", _BU_OWN)]),
    ("WACC +1pp", [("cfrom", "WACC", "wacc_ovr", "WACC", "wacc", 0.01)]),
    ("WACC -1pp", [("cfrom", "WACC", "wacc_ovr", "WACC", "wacc", -0.01)]),
    ("WACC 10.0%", [("c", "WACC", "wacc_ovr", 0.100)]),
    ("WACC 10.5%", [("c", "WACC", "wacc_ovr", 0.105)]),
    ("WACC 11.0%", [("c", "WACC", "wacc_ovr", 0.110)]),
    ("No Q4 2026E cash in the EV bridge (Oct-Nov buybacks only)", [("c", "Inputs", "other_adj", -BB_OCT_NOV)]),
    ("Margin path uncapped (the drivers' 16.5% in 2033)", [("r", "Drivers", "b_oth_var", OTH_VAR_UNCAPPED)]),
    ("Margin glides to 16.0% in 2033", [("r", "Drivers", "b_oth_var", _oth_for_margin(_glide(0.160)))]),
    ("Margin glides to 14.0% in 2033", [("r", "Drivers", "b_oth_var", _oth_for_margin(_glide(0.140)))]),
    ("Margin flat at the 2026E level (14.35%) from 2027", [("r", "Drivers", "b_oth_var", _oth_for_margin([None] + [_FC["m"][0]] * 7))]),
    ("Margin flat at 13.0% from 2027", [("r", "Drivers", "b_oth_var", _oth_for_margin([None] + [0.130] * 7))]),
    ("Margin flat at 12.5% from 2027", [("r", "Drivers", "b_oth_var", _oth_for_margin([None] + [0.125] * 7))]),
    ("Fixed personnel costs at wage growth (+0.75pp a year from 2027)",
     [("radd", "Drivers", "b_pers_var", [0.0] + [_FC["pers_fix"][k] * (1.0075 ** k - 1) / _FC["rev"][k] for k in range(1, 8)])]),
    ("Uncapped margin path with fixed personnel costs at wage growth (+0.75pp a year from 2027)",
     [("r", "Drivers", "b_oth_var", OTH_VAR_UNCAPPED),
      ("radd", "Drivers", "b_pers_var", [0.0] + [_wb_forecast(dict(BASE, oth_var=OTH_VAR_UNCAPPED))["pers_fix"][k] * (1.0075 ** k - 1)
                                             / _wb_forecast(dict(BASE, oth_var=OTH_VAR_UNCAPPED))["rev"][k] for k in range(1, 8)])]),
    ("Variable cost shares at the second edition's from 2027 (personnel 11.2%, other 8.7%; no margin cap)",
     [("r", "Drivers", "b_pers_var", [BASE["pers_var"][0]] + [0.112] * 7), ("r", "Drivers", "b_oth_var", [BASE["oth_var"][0]] + [0.087] * 7)]),
    ("Price/mix -1pp a year from 2027", [("c", "Drivers", "adj_price_base", -0.01)]),
    ("Price/mix -0.5pp a year from 2027", [("c", "Drivers", "adj_price_base", -0.005)]),
    ("Price/mix +0.5pp a year from 2027", [("c", "Drivers", "adj_price_base", 0.005)]),
    ("Like-for-like volume -1pp a year from 2027", [("c", "Drivers", "adj_vol_base", -0.01)]),
    ("Cost inflation +0.5pp a year from 2027", [("radd", "Drivers", "b_cpi", [0.0] + [0.005] * 7)]),
    ("Cost inflation -0.5pp a year from 2027", [("radd", "Drivers", "b_cpi", [0.0] + [-0.005] * 7)]),
    ("Price/mix -0.5pp and cost inflation +0.5pp from 2027", [("c", "Drivers", "adj_price_base", -0.005), ("radd", "Drivers", "b_cpi", [0.0] + [0.005] * 7)]),
    ("Personnel ratio stays at the 2026E level (all personnel costs variable)", [("c", "Drivers", "pers_fixsh_in", 0.0), ("r", "Drivers", "b_pers_var", [_PERS26] * 8)]),
    ("All costs variable (no operating leverage)", [("c", "Drivers", "pers_fixsh_in", 0.0), ("c", "Drivers", "oth_fixsh_in", 0.0),
                                                    ("r", "Drivers", "b_pers_var", [_PERS26] * 8), ("r", "Drivers", "b_oth_var", [_OTH26] * 8)]),
    ("EBIT margin -1pp in every year", [("c", "Sensitivity", "ovr_margin", -0.01)]),
    ("Terminal growth 1.0%", [("c", "Drivers", "tg_in", 0.010)]),
    ("Terminal growth 3.0%", [("c", "Drivers", "tg_in", 0.030)]),
    ("RONIC = WACC (growth creates no value in the TV)", [("cfrom", "Drivers", "ronic_in", "WACC", "wacc", 0.0)]),
    ("RONIC 15%", [("c", "Drivers", "ronic_in", 0.15)]),
    ("No new clubs from 2027 (net openings = 0)", [("r", "Drivers", f"b_net_{k}", [BASE["net" + k.upper()][0]] + [0] * 7) for k in "abc"]),
    ("Half the openings from 2027", [("r", "Drivers", f"b_net_{k}", [BASE["net" + k.upper()][0]] + [round(x / 2) for x in BASE["net" + k.upper()][1:]]) for k in "abc"]),
    ("One more opening per country a year from 2027", [("radd", "Drivers", f"b_net_{k}", [0] + [1] * 7) for k in "abc"]),
    ("Capex per new club NOK 15m", [("r", "Drivers", "b_capex_loc", [15.0] * 8)]),
    ("Maintenance capex 6% of revenue from 2027", [("r", "Drivers", "b_mcapex", [BASE["mcapex"][0]] + [0.06] * 7)]),
]
