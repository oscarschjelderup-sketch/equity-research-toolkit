"""Elkem ASA – real case data for the Equity Research DCF toolkit (second edition, 27 November 2026; first edition 3 Nov 2026).

Same interface as example_data.py / sats_data.py. All figures in NOKm unless stated. The company changed in 2026: the
Silicones division was transferred to Bluestar on 30 April 2026 against the redemption of Bluestar's 52.9 % stake (a NOK 11 826m
capital decrease), Elkem Iceland and the retained silicones assets are held for sale, and the group reports three divisions –
Silicon, Foundry Alloys and Carbon – from the third quarter of 2026. Only 2025 exists on this perimeter (restated in the Q3 2026
report), so the workbook history is one year (HIST_START = 6); the division history 2021-2025 from the Capital Markets Update is
kept in DIVISION_HISTORY. Valuation date 27 November 2026 (last close before the model date 29 November 2026), balance sheet
30 September 2026.

Second edition (after three reviews of 27 Nov 2026; examples/ELKEM/LÆRDOM.md, DECISIONS.md 2026-11-27):
  * 2026E = nine months reported + one forecast quarter (YTD block; Inputs 7 first-year items for FX gains and other items);
  * the forecast balance sheet starts from the reported 30 Sep 2026 one (capital decrease, held-for-sale reclassification,
    discontinued operations' cash drain – Inputs 7);
  * raw materials and energy per tonne (COGS basis 2) with the CO2 compensation as its own driver row (grant);
  * scenarios as division price/volume/cost paths (SCENARIO_PATHS) with the rational bear response (curtailment, fixed-cost cuts);
  * non-operating items haircut (held for sale), after tax (allowances), at capitalised earnings (minorities); the equity-accounted
    243 removed (its profit is in EBITDA); beta from the cyclical metal producers; 100 % DCF, peers as a cross-check.

Sources (all public; every document is listed with URL and date in examples/ELKEM/data/KILDER.md)
  [Q3-26]  Elkem ASA third quarter results 2026, 29 Oct 2026: p3-13 (key figures, P&L, OCI, balance sheet, cash flow, equity),
           note 2 (segments), note 4 (other items), note 5 (finance), note 6 (debt, covenants), note 8 (shares), note 9 (held for sale)
  [Q2-26]  Second quarter and half year report 2026, 10 Jul 2026
  [CMU-26] Capital Markets Update, 29 Oct 2026: targets, division history 2021-2025, plants and capacities, power
  [AR-25]  Integrated annual report 2025, 19 Mar 2026: note 9 (grants: CO2 compensation 730 in raw materials and energy, p203),
           note 16 (tax losses carried forward, p218)
  [NW]     Oslo Børs NewsWeb, issuer ELK, to 27 Nov 2026: 686097 (10 Nov 2026, ferrosilicon price increase), 687192, 687503 (coupons)
  [YF]     Yahoo Finance via yfinance, read 27 Nov 2026: Elkem closes, consensus (annual and Q4 2026), peers, betas, FX
  [NB]     Norges Bank: 10-year government bond 26 Nov 2026 (4.165 %); EUR/NOK 10.718, USD/NOK 9.7658, CNY/NOK 1.4663 (26 Nov 2026)
  [NP]     Nord Pool day-ahead prices via hvakosterstrommen.no (open API), Oct and 1-26 Nov 2026 averages (derived)
  [FM]     Fastmarkets open article, 22 Sep 2026: EU silicon 5-5-3 EUR 1 700-1 770/t on 18 Sep 2026
  [MD]     Miljødirektoratet, 1 Oct 2026: CO2-compensation regulation amended
EST marks a case team estimate; everything else is reported or derived (arithmetic shown). No broker research or paid databases.
"""

YEARS = list(range(2019, 2026))
HIST_START = 6                       # index of the first year with data on the current perimeter (2025); 2019-2024 blank in the workbook
_B = [None] * HIST_START

# ---- segments: A = Silicon, B = Foundry Alloys, C = Carbon --------------------------------------------------------
# Revenue = total operating income from EXTERNAL customers per division (note 2) so that the segments sum to group total operating
# income. "Other" (group functions: power sales, services; 403 external in 2025) is added to Silicon, whose plants the power function serves.
SEG_REV = {"A": _B + [8945 + 403], "B": _B + [2642], "C": _B + [2976]}
# Sales volume, thousand tonnes [Q3-26 p7-8]: Silicon excl. microsilica and quartz.
SEG_VOL = {"A": _B + [207], "B": _B + [131], "C": _B + [262]}
# "Locations" = division production sites on the continuing perimeter [CMU-26 slides 23-24, 35, 45]: Silicon 6 (Thamshavn, Salten, Rana,
# Bremanger, and the Tana and Erimsa quartz mines; Iceland and Roussillon are held for sale), Foundry Alloys 7 (Bremanger, Bjølvefossen,
# Chicoutimi, Limpio, Shizuishan, Nagpur, Dronfield), Carbon 6 (Fiskaa, Zvolen, Shizuishan, eMalahleni, Vitória x2) = 19 division sites at
# 17 distinct locations (Bremanger and Shizuishan host two divisions). 2024 filled so the Python verification can form an average.
SEG_LOC = {"A": [None] * 5 + [6, 6], "B": [None] * 5 + [7, 7], "C": [None] * 5 + [6, 6]}
LOCATIONS = _B + [19]

HIST = dict(
    # ---- income statement 2025, continuing operations as restated in Q3-26 (p9, p16, p26); costs negative ----
    revA=SEG_REV["A"], revB=SEG_REV["B"], revC=SEG_REV["C"],
    cogs=_B + [-6469],                   # raw materials and energy, net of the CO2 compensation of 730 credited to it [AR-25 note 9 p203]
    grant=_B + [730],                    # memo: CO2 compensation inside raw materials and energy (old group; all of it EST on the current perimeter:
                                         # the scheme pays Norwegian plants, all of which are continuing; Iceland is outside it)
    pers=_B + [-2604],                   # employee benefit expenses
    oth=_B + [-3327],                    # other operating expenses 3 592 less the derivative adjustments (265) that the company's EBITDA includes
    da=_B + [-798],                      # amortisation and depreciation 873 less right-of-use depreciation 75 (note 3)
    rou_dep=_B + [-75],
    special=_B + [-11],                  # impairment 7 and other items (262) net of the derivative adjustments (266): EBIT = operating profit 1 682
    netfin=_B + [-748],                  # finance income 58, FX (285), finance expenses (542) = (769), less lease interest (21)
    lease_int=_B + [-21],
    tax=_B + [-239],
    minority_pl=_B + [-84],              # non-controlling interests' share as reported
    lease_pay=_B + [-96],                # E1 (review 2): continuing lease cost = ROU depreciation 75 + lease interest 21 (notes 3, 5); the cash flow's
                                         # 151 + 21 = 172 of the first edition was consolidated incl. Silicones. Q3 2026 continuing cash 22 + 1 = 23 a quarter
    # ---- balance sheet 31 Dec 2025 (Q3-26 p11); assets held for sale (22 878) in other non-current assets, their liabilities (7 447) in "deferred tax and other" ----
    gw=_B + [305], intang=_B + [164], ppe=_B + [8568], rou=_B + [402],
    other_nca=_B + [26020],              # deferred tax assets 942 + equity-accounted 210 + derivatives 981 + other 1 011 + held for sale 22 878 (−2 rounding)
    inv=_B + [5959], rec=_B + [1852],
    oca=_B + [1517],                     # current derivatives 285 + other current assets 1 231 + restricted deposits 1
    cash=_B + [2694],                    # continuing operations (a further 1 112 sat in the held-for-sale group)
    equity=_B + [23922], minority_bs=_B + [104],
    debt_nc=_B + [9306], debt_c=_B + [2251],   # interest-bearing liabilities 9 648 / 2 322 less lease liabilities 342 / 71
    lease_nc=_B + [342], lease_c=_B + [71],
    deftax=_B + [8439],                  # deferred tax 129 + employee benefit obligations 238 + derivatives 350 + provisions 275 + liabilities held for sale 7 447
    pay=_B + [1818],
    ocl=_B + [1228],                     # income tax 43 + current employee benefit obligations 482 + derivatives 115 + provisions and other 588
    # ---- cash flow 2025 as reported (consolidated, incl. discontinued; Q3-26 p12) – one year, so no tie to the change in cash is tested ----
    cfo=_B + [1176], capex=_B + [-2247], acq=_B + [0], div_paid=_B + [-275], fin_other=_B + [-475],
    # ---- KPIs and per-share data ----
    volA=SEG_VOL["A"], volB=SEG_VOL["B"], volC=SEG_VOL["C"],
    locA=SEG_LOC["A"], locB=SEG_LOC["B"], locC=SEG_LOC["C"], locations=LOCATIONS,
    ftes=_B + [None],                    # about 2 275 in the three divisions (CMU-26: 1 050 + 800 + 425) plus group functions; group total not published
    shares=_B + [362.5],                 # m, PRO FORMA: today's 362.5m (after the redemption of 338.3m and the 2026 issue). The year-end 2025 count was
                                         # 634.2m (639 441 378 issued less 5 221 900 treasury), which divided the restated 2025 profit by a share count
                                         # that still owned Silicones (E2): EPS 2025A on 634m = 0.93, pro forma 1.63
    dps=_B + [0.0],                      # no dividend for 2025 (AGM 30 Apr 2026)
    price=_B + [None],                   # E2 (review 2): the year-end 2025 price (30.48) valued the old group incl. Silicones on 634m shares; a 2025A
                                         # P/E or EV/EBITDA on the current perimeter is not meaningful, so it is left blank
)


def simulate():
    """Return the historical data dict; assert the balance sheet balances in every year with data."""
    out = {k: list(v) for k, v in HIST.items()}
    for i in range(len(YEARS)):
        if out["revA"][i] is None:
            out.setdefault("rev", []).append(None)
            continue
        rev = out["revA"][i] + out["revB"][i] + out["revC"][i]
        ta = sum(out[k][i] for k in ["gw", "intang", "ppe", "rou", "other_nca", "inv", "rec", "oca", "cash"])
        tel = sum(out[k][i] for k in ["equity", "minority_bs", "debt_nc", "debt_c", "lease_nc", "lease_c", "deftax", "pay", "ocl"])
        assert abs(ta - tel) < 0.5, (YEARS[i], ta, tel)
        out.setdefault("rev", []).append(rev)
    return out


# ---- 2026 so far: nine months reported + the fourth-quarter forecast (one number everywhere) -------------------------
# [Q3-26 p5, p9, note 2]. np = profit from continuing operations before minorities; np_sh = to owners (645 − NCI 52; the discontinued loss
# of 1 015 is all owners'). Read by audit.py C1/C2 and by the report's quarter preview (FY − YTD).
YTD = dict(period="9M 2026", months=9, rev=10956, ebitda=1393, np=645, np_sh=593,
           source="Elkem ASA Q3 2026 report (29 Oct 2026) p5, p9, note 2", date="29 Oct 2026")
# Q4 2026E (EST), built from the company's guidance – "Expectations for the fourth-quarter result remains stable" against Q3 EBITDA 554, Silicon
# prices "continued to rise in the fourth quarter", Foundry Alloys seasonally lower, Carbon a "modest improvement" [Q3-26 p4, p8] – plus the
# ≥10 % EU ferrosilicon price increase "effective immediately or as contracts allow" (NewsWeb 686097, 10 Nov 2026) and the November power
# price jump (NO3 133 øre/kWh 1-26 Nov against 94 in Q3; ~15 % of the Norwegian volume is unhedged). Division EBITDA: Silicon 127 → 150,
# Foundry Alloys 235 → 215, Carbon 183 → 190, Other ~0 => 555. Revenue (external): Silicon incl. Other 2 215, Foundry Alloys 670, Carbon 715.
Q4E = dict(rev=3600, revA=2215, revB=670, revC=715, ebitda=555, cogs=-1620, pers=-600, oth=-825, da=-215, lease=-23,
           netfin=-87, tax_rate=0.24, np=180, np_sh=163, vol=dict(A=55, B=32, C=64), capex=-280, d_nwc=150, disc_result=-100, disc_cash=-100)
# FY2026E = 9M + Q4E: total operating income 14 557 (A 6 896 + 2 215 = 9 111; B 2 015 + 670 = 2 685; C 2 046 + 715 = 2 761); raw materials and energy
# 5 361 + 1 620 = 6 981; employee 1 872 + 600 = 2 472; other opex ex derivative adjustments (2 559 − 228) + 825 = 3 156; EBITDA 1 393 + 555 = 1 948;
# volumes A 178 + 55 = 233, B 103 + 32 = 135, C 201 + 64 = 265 kt; profit from continuing operations 645 + 180 = 825; to owners 593 + 163 = 756.

# ---- latest quarter / market data (Inputs sheet) ----------------------------------------------------------------
MARKET = dict(
    company="Elkem ASA", ticker="ELK", exchange="Oslo Børs", sector="Industrial materials – silicon, ferrosilicon, foundry alloys, carbon",
    currency="NOK", unit="NOKm", team="[Case team name]",
    model_date=(2026, 11, 29), val_date=(2026, 11, 27), price_date=(2026, 11, 27), bs_date=(2026, 9, 30),
    share_price=31.32,                # close Fri 27 Nov 2026, the last close before the model date (Sun 29 Nov 2026) [YF]; 26 Nov close 30.20
    shares=362.5,                     # m, 367 769 508 issued less 5 221 900 treasury shares at 30 Sep 2026 [Q3-26 note 8]; Yahoo 362 547 608 (27 Nov)
    dilutive=0.0,                     # the share option programme was terminated for cash on 11 Aug 2026; diluted = basic in Q3 [Q3-26 p9, p21]
    high52=36.84, low52=25.00,        # closing prices, 12 months to 27 Nov 2026 (9 Sep 2026 / 13 Feb 2026) [YF]; intraday 37.66 / 24.40
    consensus_tp=38.2,                # mean target, Yahoo Finance 27 Nov 2026 (5 analysts; median 38.0, low 31, high 45) [YF]
    debt_q=11584.0, cash_q=5459.0, leases_q=333.0,   # 30 Sep 2026 [Q3-26 note 6]: interest-bearing liabilities 11 917 less lease liabilities 333;
                                                     # the company's own NIBD of 6 459 includes the leases
    minority_q=810.0,                 # M6/E6: non-controlling interests valued pro rata to their 8 % share of group profit (min_share; 52 of 645 in 9M 2026) at
                                      # the group's own DCF: 8 % x the equity value before minorities (~10.1bn in the base case) = ~810 (EST), not book (130).
                                      # The reviewers' 680-900 (10-12.8x the NCI's ~69 a year) bracket it
    associates_q=2150.0,              # held for sale at a haircut (EST), equity-accounted 243 removed (their profit, 16 in 9M 2026, is inside EBITDA – E7/m8):
                                      # Iceland 650 (half of book 1.3bn: the company's own fair value assumes an 11.4 % steady-state margin while "current FeSi
                                      # pricing is below the level required" and −5 % on price is −1.4bn) + Roussillon 1 275 (75 % of book 1.7bn: one natural
                                      # buyer, the take-or-pay counterparty Bluestar) + India 100 + the disposal group's working capital and cash at book 323
                                      # (3 423 − 1 300 − 1 700 − 100) − carrying cost to a sale 200 (two quarters at the Q3 run-rate, EST) [Q3-26 note 9; slide 10]
    pension_q=227.0,                  # non-current employee benefit obligations [Q3-26 p11]
    other_adj=936.0,                  # 1.3m surplus EU ETS allowances: the company's fair value 1 200 less 22 % tax (sales are IFRS 15 revenue) [Q3-26 note 1].
                                      # Not sheltered by the Norwegian tax losses: those (gross 5 722, recognised as a deferred tax asset of 1 259 [AR-25 note 16])
                                      # would otherwise shelter operating profit, which the model taxes in full
    equity_issue_fc1=1756.0,          # NOK 1 500m placed 6 May 2026 + NOK 300m subsequent offering 29 May 2026 (registered 8 Jun), net [Q3-26 p6, p13]
    # first forecast year partly reported (Inputs 7): the nine months as booked [Q3-26 p9, p13, note 9]
    netfin_fc1=664.0,                 # FX gains booked in 9M 2026 (incl. fair value of derivatives 256); Q4 FX = 0 EST
    special_fc1=-188.0,               # impairment +5 and other items 35 less the derivative adjustments 228 moved into EBITDA (9M 2026); Q4 = 0 EST
    eq_other_fc1=-13520.0,            # capital decrease (Bluestar's shares cancelled) −11 826, share options settled −35, discontinued operations −1 015 (9M)
                                      # and −100 (Q4E, EST: the Q3 run-rate was −114), other comprehensive income −544 (owners, 9M)
    other_cf_fc1=-782.0,              # cash outside the model's FCFF so that 2026E net debt ex leases = 30 Sep 2026 6 125 less Q4E net cash flow 137 = 5 988:
                                      # discontinued operations −1 340 (9M, note 9) and −100 (Q4E), of which the held-for-sale group's own cash +982 (1 112 → 130,
                                      # never in continuing net debt), NCI dividends −22, option settlement −35, remainder −267 (tax and interest paid vs accrued,
                                      # FX on EUR debt, consolidated items; derived)
    ncl_chg_fc1=-6950.0,              # deferred tax and other non-current liabilities 8 439 → 1 489 at 30 Sep 2026 (liabilities held for sale 7 447 → 790)
    equity_q=12852.0,                 # equity to owners 30 Sep 2026 [Q3-26 p13]; total 12 982 incl. NCI 130
    w_dcf=1.0,                        # E9/M11: the DCF is the target; peer multiples are trough artefacts and are shown as a cross-check only
    seg_a="Silicon", seg_b="Foundry Alloys", seg_c="Carbon", vol_unit="Sales volume (kt)",
    loc_label="production sites", rpu_label="revenue per tonne (NOK '000)",
    peer_lease=1,                     # Yahoo Finance enterprise values include lease liabilities (IFRS 16)
    peer_year=1,                      # peers' last-twelve-months multiples on our first forecast year; NTM EV multiples are not public
    fictional=False,
    data_note="Company data: Elkem ASA Q3 2026 report and presentation, Capital Markets Update 2026, Q2 2026 report and the 2025 annual "
              "report; prices, consensus and peers: Yahoo Finance (27 Nov 2026); risk-free rate and FX: Norges Bank (26 Nov 2026); power: Nord Pool "
              "via hvakosterstrommen.no. Sources line by line in elkem_data.py and examples/ELKEM/data/KILDER.md.",
    yahoo="ELK.OL", index_yahoo="OSEBX.OL",
    free_float="~98 % (EST)",       # no holder above 10 %, Bluestar 0 since 30 Apr 2026, treasury 1.42 %
    own_beta="ELK raw beta vs OSEBX: 1.15 on 60 monthly returns to Oct 2026, 0.68 on 36 (Yahoo adjusted closes; case calculation; before May 2026 the "
             "share included Silicones and a 52.9 % blocked holding); annualised daily volatility 35 % (6 months)",
    beta_note="Adjusted beta = 0.67 x raw + 0.33 x 1.0. Raw betas: Yahoo Finance, 5y monthly (27 Nov 2026). Median over the cyclical metal producers with a "
              "liquid listing and market D/E below 1x (Ferroglobe, Norsk Hydro, Boliden, SSAB); the others are shown but excluded.",
    cons_note="Source: Yahoo Finance, 27 Nov 2026. 2026E columns = last twelve months (EV/Sales, EV/EBITDA, P/E trailing); 2027E = forward P/E only. "
              "IFRS 16 basis. Commodity peers' trailing multiples are trough artefacts (Ferroglobe's Yahoo EBITDA includes energy-contract fair-value "
              "gains: its adjusted TTM EBITDA is ~USD 34m, ~18x). OM Holdings' multiples mix reporting and listing currencies and are left blank.",
)

# ---- base case forecast drivers, 2026E-2033E ---------------------------------------------------------------------
# 2026E = 9M + Q4E (above): volume and price/mix per division are the FY2026E figures against 2025 (Silicon (9 111/9 348)/(233/207) − 1 = −13.4 %).
# Silicon from 2027 (re-anchored on Elkem's realised prices and the EU evidence, not on the first edition's +10 %): price +6 % in 2027 – mostly
#   carry-over of the Q4 2026 exit rate (EU 5-5-3 EUR 1 700-1 770/t on 18 Sep against 1 475-1 600 in June [FM; Argus as quoted]; FeSi +10 % from
#   10 Nov) less a krone still stronger than the 2026 average (EUR/NOK 10.72 on 26 Nov). Volume −8 % in 2027 (no inventory left to sell – the 2026 volume of 233 kt included a stock sell-down – and one Rana
#   furnace out for 3-4 months from Q1 2027 [Q3-26 p4]; ~214 kt against 245 kt of capacity [CMU-26 slide 24]), +5 % in 2028, then +0.5-1 %.
#   Then +5 % (2028) and +4 % (2029) – a slow normalisation that brings the nominal price back to the 2025 level in 2029 (index 0.866 x 1.06 x 1.05
#   x 1.04 = 1.00, a real decline of ~8 %) – and 2.5 % a year after = unit-cost inflation (the real price held once normalised; the same long-run
#   rule in all three scenarios). The 2031 power step is Elkem-specific (its contracts are below market) and is not passed on in any scenario.
# Foundry Alloys: +2 % volume (India 7-8 %, mature markets 0-2 % [CMU-26 slide 37]), +2.5 % price = cost inflation (value-based pricing; margin ~22 %).
# Carbon: +3 %/+2 % volume and +3 %/+2.5 % price in 2027-28 (a "modest improvement" with furnace activity), then 1 %/2.5 %; no return to 31 %.
BASE = dict(
    volA=[0.1256, -0.08, 0.05, 0.01, 0.005, 0.005, 0.005, 0.005],
    priceA=[-0.1341, 0.06, 0.05, 0.04, 0.025, 0.025, 0.025, 0.025],
    volB=[0.0305, 0.02, 0.02, 0.02, 0.015, 0.015, 0.01, 0.01],
    priceB=[-0.0139, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025],
    volC=[0.0115, 0.03, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01],
    priceC=[-0.0828, 0.03, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025],
    # location mode (not used; mirrors the segment drivers so that the stress test's mode switch stays sensible)
    lflA=[0.1256, -0.08, 0.05, 0.01, 0.005, 0.005, 0.005, 0.005],
    lflB=[0.0305, 0.02, 0.02, 0.02, 0.015, 0.015, 0.01, 0.01],
    lflC=[0.0115, 0.03, 0.02, 0.01, 0.01, 0.01, 0.01, 0.01],
    netA=[0] * 8, netB=[0] * 8, netC=[0] * 8,
    cogs=[0.4796] * 8,              # COGS basis 1 only (not used: ENGINE cogs_mode = 2); 2026E 6 981 / 14 557
    # Raw materials and energy per tonne before the CO2 compensation (COGS basis 2), per division: the 2025 total of 7 199 (6 469 + 730) is split
    # 60.1 / 23.1 / 16.8 % in proportion to the divisions' operating expenses in 9M 2025 (Silicon 6 454, Foundry Alloys 2 487, Carbon 1 802 [Q3-26
    # note 2]; EST – the company does not split raw materials by division): NOK 20.9k/t, 12.7k/t and 4.6k/t. 2026E −1.2 % so that 9M + Q4E (6 981 + 730)
    # is met on 233/135/265 kt (derived). 2027 +3.0 % (EST): Elkem raised EU FeSi prices on "sustained increases in key industry cost drivers, including coal and
    # energy prices" (NewsWeb 686097); NO3 averaged 133 øre/kWh on 1-26 Nov 2026 against 94 in Q3 (the ~15 % unhedged share); Ferroglobe lost ~USD 19m
    # of Q3 EBITDA to the Middle East energy shock (6-K 3 Nov 2026). Then 2.5 % a year; 2031 +4 % (EST) when the '30-øringen' contract (to 31 Dec 2030)
    # and the short-term hedges roll into a market priced far above the contract.
    ucost=[-0.0123, 0.030, 0.025, 0.025, 0.025, 0.040, 0.025, 0.025],
    # CO2 compensation (own driver row, credited to raw materials and energy): 730 in 2025 [AR-25 note 9] = 28 % of EBITDA. Base: held flat in nominal
    # terms to 2030 – the scheme runs 2021-2030, the cap binds (2024 payout cut 43 %) and the 1 Oct 2026 amendment raises the aid intensity 0.75 → 0.80
    # but adds 20 sectors under an unchanged cap [MD] – and 50 % from 2031 and in the terminal year (EST: a "we do not know" prior; no legal basis after 2030
    # was found). What-ifs at 0 % and 100 % after 2030.
    grant=[730, 730, 730, 730, 730, 365, 365, 365],
    pers_var=[0.0174] * 8,          # 10 % of personnel expenses scale with revenue (2025: 2 604 / 14 966 = 17.4 % x 10 %)
    oth_var=[0.0889] * 8,           # 40 % of other opex scale with revenue (freight, sales commissions, consumables): 22.2 % x 40 %
    cpi=[0.030, 0.030, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025],          # wage and price inflation on the fixed base (Norges Bank MPR 3/26)
    fix_real=[-0.0871, -0.020, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],             # 2026E: fixed personnel and other costs (FY2026E 5 628 less the variable part 1 547) = 4 081
                                                                           # against 4 340 in 2025 at 3 % inflation (derived); 2027 −2 %: the rest of the NOK 600m programme
    lease=[0.0050, 0.0065, 0.0065, 0.0065, 0.0065, 0.0065, 0.0065, 0.0065],  # E1: continuing lease cost ~73 in 2026E (9M ROU depreciation 39 + interest 8, Q4E 23)
                                                                           # and ~95 a year after (Q3 2026 cash 23 a quarter)
    da=[0.0591, 0.058, 0.056, 0.055, 0.054, 0.053, 0.053, 0.053],          # D&A owned assets: 9M 2026 645 (684 less ROU 39) + Q4E 215 = 860
    mcapex=[0.0543, 0.075, 0.060, 0.058, 0.057, 0.056, 0.056, 0.056],      # 2026E 9M reinvestments 419 + strategic 91 + Q4E 280 = 790; 2027 ~90 % of D&A + Rana 260
                                                                           # + strategic ~100; from 2028 ~100 % of D&A plus ~0.5 % strategic (CMU-26 slide 56, 58)
    s2c=[50.0] * 8,                 # growth capex is NOT modelled through sales-to-capital: price-led revenue needs no capital
    capex_loc=[0.0] * 8,
    nwc=[0.3626, 0.35, 0.34, 0.34, 0.34, 0.34, 0.34, 0.34],                # case definition (incl. derivatives and grants receivable): 42.0 % (YE2025), 37.3 % (30 Sep
                                                                           # 2026: 5 428 / LTM 14 554), YE2026E 5 278 after a Q4 release of 150 (EST). On the company's
                                                                           # definition 27.7 % against a historic 23 %: ~0.7bn left; we take half (EST)
    tax=[0.267, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25, 0.25],                 # 2026E: 9M 244 + Q4E 57 on PBT 1 126; 24 % in Q3; Norway 22 % plus China/Brazil/India/Canada
    payout=[0.0, 0.35, 0.40, 0.40, 0.45, 0.45, 0.45, 0.45],               # dividend target 30-50 % of EPS (CMU-26); nothing for 2026 while leverage is above 2.5x
    rate_debt=[0.0412, 0.047, 0.045, 0.045, 0.045, 0.045, 0.045, 0.045],  # 2026E: interest and other on the opening net debt (9M −287 excl. FX and leases + Q4E −87) –
                                                                           # the FX gains sit on Inputs 7; NOK bonds ~5.9-6.2 % (NewsWeb 687192, 687503), EUR loan cheaper
    rate_cash=[0.030] * 8,
    lease_int=[0.22] * 8,           # 21 / 96 in 2025
    min_share=[0.084, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08, 0.08],          # non-controlling interests 52 of 645 in 9M 2026 (+17 in Q4E)
)

# ---- scenarios: division price, volume and cost paths (Drivers G), costs per tonne in every scenario --------------------
# The scalar adjustments (Drivers B) are zero; the paths below replace the base path in bear and bull. 2026 is reported (identical in all three).
# Bear (30 %) – the trough persists: no higher EU duty and Silicon held at today's realised level in real terms – the 2027 price +3 % (the Q4 2026 exit
#   level, no further recovery), then +2.5 % = unit-cost inflation: in a lasting trough high-cost Western capacity exits (Ferroglobe is closing five
#   plants, 6-K 3 Nov 2026) and the price settles at the marginal producer's cost, so Elkem keeps its trough margin rather than drifting to 0 %. The
#   rational response of Elkem itself: one more furnace curtailed in 2027 (Silicon volume −15 % instead of −8 %, ~198 kt) with the fixed base cut a further
#   4 % (2027) and 1 % (2028) – closure savings, EST. Foundry Alloys and Carbon held at about their LTM margins (22 % / 23 %): price = cost inflation,
#   volume +1 % (Carbon flat in 2027). The 2031 power step and the halving of the CO2 compensation apply as in the base case.
# Base (45 %) – slow normalisation (BASE above).
# Bull (25 %) – normalisation plus trade measures: the interim review raises the duty (conclusion 1 Sep-1 Dec 2027; retroactive registration from
#   27 Oct 2026) – Silicon price +12 % (2027) and +10 % (2028), volume back to capacity (−6 %, then +7 %). Foundry Alloys and Carbon as base: the duty
#   does not touch them, and no cost relief is credited (no double count).
# Probabilities: they hinge on the EU review – P(higher duty by Dec 2027) ~50 % (EST; no base rate found: registration signals that the Commission
#   sees grounds, interim reviews also end unchanged). Bull = duty AND demand recovery (25 %); bear = no duty AND no recovery (30 %); base the rest.
_S = lambda base, tail: [BASE[base][0]] + tail  # noqa: E731
SCENARIO_PATHS = {
    "priceA": dict(bear=_S("priceA", [0.03, 0.025, 0.025, 0.025, 0.025, 0.025, 0.025]), bull=_S("priceA", [0.12, 0.10, 0.025, 0.025, 0.025, 0.025, 0.025])),
    "volA": dict(bear=_S("volA", [-0.15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]), bull=_S("volA", [-0.06, 0.07, 0.01, 0.005, 0.005, 0.005, 0.005])),
    "priceB": dict(bear=_S("priceB", [0.025] * 7), bull=list(BASE["priceB"])),
    "volB": dict(bear=_S("volB", [0.01, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01]), bull=list(BASE["volB"])),
    "priceC": dict(bear=_S("priceC", [0.025] * 7), bull=list(BASE["priceC"])),
    "volC": dict(bear=_S("volC", [0.0, 0.01, 0.01, 0.01, 0.01, 0.01, 0.01]), bull=list(BASE["volC"])),
    "ucost": dict(bear=list(BASE["ucost"]), bull=list(BASE["ucost"])),
    "fix_real": dict(bear=_S("fix_real", [-0.06, -0.01, 0.0, 0.0, 0.0, 0.0, 0.0]), bull=list(BASE["fix_real"])),
}
SCENARIO_ADJ = [  # key, label, bear, base, bull, comment – scalars all zero: the scenarios are the paths in Drivers G
    ("vol", "Volume growth, all segments (pp p.a.)", 0.0, 0.0, 0.0, "Scenarios are division paths (Drivers G)"),
    ("price", "Price/mix growth, all segments (pp p.a.)", 0.0, 0.0, 0.0, "Scenarios are division paths (Drivers G)"),
    ("open", "Net new locations per segment per year (count, location mode)", 0, 0, 0, "Not used – the model runs in segment mode"),
    ("cogs", "COGS in % of revenue (pp; COGS basis 1 only)", 0.0, 0.0, 0.0, "Not used: costs are per tonne (unit-cost paths in Drivers G)"),
    ("pers", "Personnel expenses, variable part (pp of revenue)", 0.0, 0.0, 0.0, "The bear's closure savings sit in the fixed-cost path"),
    ("oth", "Other opex, variable part (pp of revenue)", 0.0, 0.0, 0.0, ""),
    ("capex", "Maintenance capex in % of revenue (pp)", 0.0, 0.0, 0.0, "Reinvestment ~100 % of D&A in every scenario"),
    ("tg", "Terminal growth (pp)", 0.0, 0.0, 0.0, ""),
    ("exit", "Exit multiple, EV/EBITDAaL (x)", 0.0, 0.0, 0.0, "Cross-check only (Gordon terminal value)"),
    ("prob", "Scenario probability (for weighted value)", 0.30, 0.45, 0.25, "They hinge on the EU review (1 Sep-1 Dec 2027)"),
]

TERMINAL = dict(tg=0.020, ronic=0.10, tax=0.25, exit=6.5)
# RONIC 10 % (EST) is a Silicon-recovery assumption, stated as such (E18): the group earned ROIC 9.0 % in 2025 and 5.5 % over the last twelve months;
# only Foundry Alloys (ROCE 18-20 %) and Carbon (29-43 %) earn above 10 % today [CMU-26; review 2 exhibit 1.2]. RONIC = WACC is a what-if.
# Terminal growth 2.0 % = the PwC/NFF 2025 survey median.

WACC_INPUTS = dict(rf=0.04165, erp=0.050, size=0.0, specific=0.0, spread=0.0225, target_dv=0.30, blume=1,
                   beta_peers=["Ferroglobe", "Norsk Hydro", "Boliden", "SSAB"])
# rf = Norwegian 10-year government bond 26 Nov 2026 (Norges Bank, 4.165 %; the 27 Nov fixing was not yet published on 29 Nov). ERP 5.0 % = PwC/NFF 2025 median. Size premium 0 %: market cap NOK ~11bn
# (> NOK 5bn: PwC/NFF median 0 %) and average daily turnover ~NOK 30m (6 months to 26 Nov 2026, Yahoo) – the first edition's 0.75 % ("rebuilt
# shareholder base") is dropped. Beta: the template's method (Blume, Hamada at the target D/V) on the cyclical metal producers with a liquid listing
# and market D/E below 1x – Ferroglobe 0.80, Norsk Hydro 0.71, Boliden 0.98, SSAB 1.03 unlevered (median 0.89); Hoshine and OM Holdings (thin or
# domestic listings) and Eramet (D/E 4.6x during a rights issue) are excluded. Elkem's own regression beta is shown beside it (MARKET own_beta).
# Elkem itself discounts Iceland at a WACC of 8.1 % (pre-tax 9.8 %) [Q3-26 note 9] – a cross-check, not the answer. Spread 225bp: BBB− negative
# outlook (Scope, 19 Mar 2026); NOK bond coupons 5.9-6.2 % in Nov 2026. Target D/(D+E) 30 % ~ the <2.5x target on mid-cycle EBITDA.

COST_CAPITAL = dict(pers_fixsh=0.90, oth_fixsh=0.60, central=0.30, lev_t=2.0, bb_on=0, bb_g=0.05)
# Smelter staffing is fixed per furnace; 60 % of other opex (maintenance, insurance, IT, admin) is fixed. No buybacks are modelled.

ENGINE = dict(rev_mode=1, ramp=(0.35, 0.75, 0.95), util_tol=0.15, cogs_mode=2, cogs_split=(0.601, 0.231, 0.168))

# ---- consensus (Consensus sheet) ----
CONSENSUS = dict(
    # Elkem publishes no consensus. Yahoo Finance, read 27 Nov 2026: revenue (5 and 6 analysts), EPS (3 analysts). The 2026 figures are not on our basis:
    # 2026E revenue 14 898 implies a Q4 of ~3 940 against a run-rate of ~3 600, and the 2026 EPS of 0.94 is unexplained (our continuing-operations EPS is
    # ~2.1; the company's reported 9M EPS incl. discontinued is −0.88) – the 2026 comparison is shown but not used for the variant view (m13).
    source="Yahoo Finance (read 27 Nov 2026): revenue 5-6 analysts, EPS 3 analysts; EBITDA, EBIT and DPS not available – Elkem publishes no consensus",
    date=(2026, 11, 27), n=6, buy=4, hold=2, sell=0,     # recommendation split: 1 strong buy, 3 buy, 2 hold
    rev=[14898, 16516, None], ebitda=[None, None, None], ebit=[None, None, None], eps=[0.94, 3.63, None], dps=[None, None, None],
)
CONSENSUS_Q = dict(  # Q4 2026 means [YF]; the basis is not stated
    source="Yahoo Finance quarterly estimates, Q4 2026: revenue 2 analysts (3 518-3 707), EPS 2 analysts (0.40-0.48); read 27 Nov 2026", date="27 Nov 2026",
    rev=3613, eps=0.44, ebitda=None, ebitdaal=None, np=None, ebit_adj=None,
)
VARIANT = [  # topic, our view, consensus view, why we differ (evidence), what proves it – and when, metric key, year (1-3)
    ("Silicon price recovery",
     "2027 revenue below the market: Silicon price +6 % (mostly the Q4 2026 exit rate carried over) on 8 % less volume (no stock left, Rana furnace out)",
     "Revenue 2027E 16.5bn, +13 % on our 2026E (Yahoo, 6 analysts) – a faster normalisation",
     "The 2026 volume of 233 kt included a stock sell-down (inventories 5 959 → 4 433); the EU price rose ~12 % Jun-Sep [FM] but Elkem calls Q3 'modestly up'; "
     "the duty review ends Sep-Dec 2027 [Q3-26 p4]",
     "Q4 2026 report (11 Feb 2027): Silicon realised price and volume; Q1 2027: the Rana outage", "rev", 2),
    ("CO2 compensation after 2030",
     "Half of today's NOK 0.73bn a year from 2031 and in the terminal value (EST) – worth ~NOK 6 a share against 100 %",
     "Not discussed in public estimates; the share price is consistent with a margin path without much of it (reverse DCF)",
     "The scheme runs to 2030 under the EU ETS state-aid guidelines; the cap binds (2024 cut 43 %) and the Oct 2026 amendment adds claimants [MD]",
     "The state budget for 2028 and any ESA decision on a post-2030 scheme (not dated)", "eps", 2),
    ("What the balance sheet is worth",
     "NOK 2.9bn of non-operating value after haircuts and tax (held for sale 2.15bn, allowances 0.94bn) – not the company's 4.9bn",
     "The share trades at 0.9x book; brokers' treatment not available",
     "Iceland's own fair value equals book only at an 11.4 % steady-state margin and falls 1.4bn on −5 % price; Roussillon has one natural buyer [Q3-26 note 9; slide 10]",
     "Any sale announcement for Iceland or Roussillon; allowance sales booked as revenue in 2027", "eps", 2),
]
SCENARIO_STORIES = {  # story, what has to happen, signpost to watch
    "bear": ("The trough persists: no higher EU duty, Silicon prices stay at the 2026 level and energy costs stay high; Elkem curtails a furnace and cuts fixed costs",
             "EU review ends without a higher duty (Sep-Dec 2027) and Silicon EBITDA margin below 3 % for two quarters from Q4 2026",
             "Silicon division margin and volume; GFEX silicon futures; EU import registration volumes"),
    "base": ("Prices normalise slowly from the trough, the cost programme holds and Foundry Alloys and Carbon keep 20-30 % margins",
             "Silicon EBITDA margin back above 10 % during 2028 and group leverage below 3.0x by end-2027",
             "Division margins each quarter; NIBD/EBITDA against the <2.5x target"),
    "bull": ("The interim review raises the duty on Chinese silicon and the safeguard bites: EU prices return towards the 2023-24 level",
             "Commission proposal for a higher duty (by 1 Dec 2027) and Silicon EBITDA margin above 15 %",
             "Commission decisions; EU silicon and ferrosilicon reference prices; Elkem Silicon realised prices"),
}
# Kill criteria – measurable, dated and not breached at publication (M7). Workbook rows carry the latest observation (LTM to Q3 2026) as the 7th element.
_LTM_REV = 3598 + 10956                      # Q4 2025 + 9M 2026 = 14 554
KILL = [  # KPI label, Model row key, kill if ('below'/'above'), threshold, watch buffer, format ('pct'/'mult'), latest observation
    ("EBIT adj. margin, LTM (from Q4 2026, 11 Feb 2027)", "ebit_adj_m", "below", 0.030, 0.020, "pct",
     dict(latest=round((298 + 101 + 299 + 302) / _LTM_REV, 4), per="LTM Q3 26")),
    ("EBITDA margin (reported), LTM (from Q4 2026)", "ebitda_m", "below", 0.080, 0.030, "pct", dict(latest=round(1945 / _LTM_REV, 4), per="LTM Q3 26")),
    ("NIBD incl. leases / LTM EBITDA, covenant basis (from Q1 2027)", "lev", "above", 4.00, 0.50, "mult", dict(latest=3.3, per="30 Sep 26")),
]
# Division-level criteria the workbook rows cannot carry (quarterly report). KILL_OBS gives the latest observations so the audit (C4) can
# confirm that none is breached at publication; H1 2026 Silicon (0.8 %) is excluded: Salten and Rana were stopped (announced curtailment).
KILL_TEXT = [
    "Elkem Silicon EBITDA margin below 3 % in two consecutive quarters from Q4 2026 (11 Feb 2027), excluding quarters with an announced production stop (Q3 2026: 5.9 %)",
    "Elkem Silicon sales volume below 48 kt in a quarter without an announced stop (Q3 2026: 57 kt; Q4 2025: 50 kt)",
    "Elkem Foundry Alloys EBITDA margin below 18 % in any quarter from Q4 2026 (19.5-22.3 % in the four quarters on the new basis)",
    "EU interim review on Chinese silicon ends without a higher duty (conclusion due 1 Sep-1 Dec 2027)",
]
KILL_OBS = [  # label, observations (period, value), op, threshold, consecutive quarters needed
    dict(label="Silicon EBITDA margin", obs=[("Q3 25", 0.095), ("Q4 25", 0.071), ("Q3 26", 0.059)], op="below", threshold=0.03, n=2),
    dict(label="Silicon sales volume (kt)", obs=[("Q3 25", 56), ("Q4 25", 50), ("Q3 26", 57)], op="below", threshold=48, n=1),
    dict(label="Foundry Alloys EBITDA margin", obs=[("Q3 25", 0.218), ("Q4 25", 0.195), ("Q3 26", 0.223)], op="below", threshold=0.18, n=1),
]

# Peers [YF, read 27 Nov 2026; markets open on the day show intraday prices]. Market cap and EV in NOKm at Yahoo FX of the day (USD 9.765, EUR 10.693,
# SEK 0.953, JPY 0.0612, INR 0.1051, CNY 1.4696, AUD 6.503). Multiples: FY0 = trailing twelve months, FY1 = forward P/E only. EBIT margin and revenue
# growth = trailing; raw beta = 5y monthly; D/E = total debt / market cap.
PEERS = [  # name, country, mcap, ev, evs(3), evebitda(3), evebit(3), pe(3), ebit margin, growth, raw beta, D/E, tax
    ("Ferroglobe", "UK/US", 4416, 5980, (0.43, None, None), (5.5, None, None), (None, None, None), (15.1, 7.1, None), 0.029, 0.186, 1.2, 0.55, 0.25),
    ("Hoshine Silicon", "CN", 43053, 78953, (2.69, None, None), (10.6, None, None), (None, None, None), (None, 28.8, None), 0.051, -0.161, 0.36, 0.94, 0.25),
    ("Eramet", "FR", 7229, 36021, (1.12, None, None), (17.6, None, None), (None, None, None), (None, 11.4, None), -0.029, 0.157, 0.952, 4.61, 0.258),
    ("OM Holdings", "AU/SG", 1246, 2210, (None, None, None), (None, None, None), (None, None, None), (None, None, None), 0.015, -0.142, 0.211, 1.45, 0.3),
    ("Wacker Chemie", "DE", 40398, 44623, (0.74, None, None), (5.9, None, None), (None, None, None), (None, 29.4, None), 0.051, 0.094, 0.751, 0.61, 0.3),
    ("Tokai Carbon", "JP", 18465, 27757, (1.26, None, None), (7.8, None, None), (None, None, None), (15.5, 17.0, None), 0.091, 0.261, 0.551, 0.71, 0.306),
    ("HEG", "IN", 5042, 5210, (1.88, None, None), (8.6, None, None), (None, None, None), (13.3, 8.1, None), 0.148, 0.104, 0.688, 0.17, 0.252),
    ("Graphite India", "IN", 16270, 13358, (4.07, None, None), (37.3, None, None), (None, None, None), (66.6, 15.1, None), 0.079, 0.133, 0.894, 0.02, 0.252),
    ("Norsk Hydro", "NO", 131045, 151500, (0.73, None, None), (2.7, None, None), (None, None, None), (10.1, 9.1, None), 0.217, 0.031, 0.794, 0.27, 0.22),
    ("Borregaard", "NO", 15166, 17041, (2.17, None, None), (9.8, None, None), (None, None, None), (56.6, 15.0, None), 0.162, 0.053, 0.607, 0.15, 0.22),
    ("Boliden", "SE", 129263, 142191, (1.33, None, None), (5.2, None, None), (None, None, None), (9.5, 15.7, None), 0.17, 0.386, 1.177, 0.17, 0.206),
    ("SSAB", "SE", 83932, 73917, (0.77, None, None), (7.1, None, None), (None, None, None), (15.5, 14.9, None), 0.075, 0.116, 1.204, 0.12, 0.206),
]
PEER_GROUPS = {"Silicon, ferroalloys and manganese": ["Ferroglobe", "Hoshine Silicon", "Eramet", "OM Holdings", "Wacker Chemie"],
               "Carbon and graphite materials": ["Tokai Carbon", "HEG", "Graphite India"],
               "Nordic materials": ["Norsk Hydro", "Borregaard", "Boliden", "SSAB"]}

# ---- what-if runs (model_builder/whatif_runs.py reads this list; the report's flips cite these labels) -------------------
# Power: ±10 % on the November 2026 NO3 level (NOK 1 334/MWh, 1-26 Nov) is ±NOK 70m a year on the unhedged 15 % (0.525 TWh) and ±NOK 467m on the full
# 3.5 TWh (derived) – entered as a permanent unit-cost level shift from 2027 against 2027E gross raw materials and energy of ~NOK 7.8bn (0.9 % / 6.0 %, EST).
# NOK ±5 %: sales are priced in EUR/USD; ~60 % of raw materials and energy and ~45 % of the fixed base are foreign-currency costs (EST).
WHATIF_RUNS = [
    ("Ex non-operating items (held for sale and allowances at zero)", [("c", "Inputs", "associates", 0.0), ("c", "Inputs", "other_adj", 0.0)]),
    ("Held for sale at book (3 423)", [("c", "Inputs", "associates", 3423.0)]),
    ("Held for sale at zero", [("c", "Inputs", "associates", 0.0)]),
    ("Allowances pre-tax at the company's 1 200", [("c", "Inputs", "other_adj", 1200.0)]),
    ("Minorities at book (130)", [("c", "Inputs", "minority", 130.0)]),
    ("CO2 compensation 0 % after 2030", [("r", "Drivers", "b_grant", [730, 730, 730, 730, 730, 0, 0, 0])]),
    ("CO2 compensation 100 % after 2030", [("r", "Drivers", "b_grant", [730] * 8)]),
    ("Silicon price -10 % from 2027", [("rlevel", "Drivers", "b_px_a", 1, -0.10)]),
    ("Silicon price +10 % from 2027", [("rlevel", "Drivers", "b_px_a", 1, 0.10)]),
    ("Power +10 % on the unhedged share (NOK 70m a year)", [("rlevel", "Drivers", "b_ucost", 1, 0.009)]),
    ("Power +10 % on the full volume (NOK 467m a year)", [("rlevel", "Drivers", "b_ucost", 1, 0.060)]),
    ("NOK 5 % weaker from 2027", [("rlevel", "Drivers", "b_px_a", 1, 0.05), ("rlevel", "Drivers", "b_px_b", 1, 0.05), ("rlevel", "Drivers", "b_px_c", 1, 0.05),
                                  ("rlevel", "Drivers", "b_ucost", 1, 0.03), ("rlevel", "Drivers", "b_fix_real", 1, 0.0225)]),
    ("NOK 5 % stronger from 2027", [("rlevel", "Drivers", "b_px_a", 1, -0.05), ("rlevel", "Drivers", "b_px_b", 1, -0.05), ("rlevel", "Drivers", "b_px_c", 1, -0.05),
                                    ("rlevel", "Drivers", "b_ucost", 1, -0.03), ("rlevel", "Drivers", "b_fix_real", 1, -0.0225)]),
    ("WACC +1pp", [("cfrom", "WACC", "wacc_ovr", "WACC", "wacc", 0.01)]),
    ("WACC -1pp", [("cfrom", "WACC", "wacc_ovr", "WACC", "wacc", -0.01)]),
    ("Halve the recovery (Silicon price 2027-28 and Carbon 2027-28 at half)",
     [("radd", "Drivers", "b_px_a", [0, -0.03, -0.015, 0, 0, 0, 0, 0]), ("radd", "Drivers", "b_vol_c", [0, -0.015, -0.01, 0, 0, 0, 0, 0]),
      ("radd", "Drivers", "b_px_c", [0, -0.01, -0.01, 0, 0, 0, 0, 0])]),
    ("Silicon volume 2027 -2 % (the first edition) instead of -8 %", [("radd", "Drivers", "b_vol_a", [0, 0.06, 0, 0, 0, 0, 0, 0])]),
    ("Unit costs +1pp a year from 2027", [("radd", "Drivers", "b_ucost", [0] + [0.01] * 7)]),
    ("Working capital held at the 2026E level", [("r", "Drivers", "b_nwc", [0.3626] * 8)]),
    ("RONIC = WACC (growth creates no value in the TV)", [("cfrom", "Drivers", "ronic_in", "WACC", "wacc", 0.0)]),
    ("Terminal growth 1.0 %", [("c", "Drivers", "tg_in", 0.010)]),
]

# ---- audit inputs (model_builder/audit.py; docs/research/03 failure modes) ----
META = dict(
    sector="materials", cyclical=True, commodity="silicon", reporting_currency="NOK",
    commodity_deck=dict(model=9940, forward=8335, date="27 Nov 2026",
                        note="Model: the 2027E Silicon price driver (+6 % on the 2026 average) applied to the 2026 average of the dated East China 553# spot "
                             "points (~9 375 CNY/t: Jan 9 620, Mar 9 200, Jul 9 330, Oct 9 350; SunSirs/SMM/Mysteel). Forward: GFEX Si2707 8 335 CNY/t on "
                             "27 Nov 2026 (review 3, Sina/metal.com; not re-read by the case team – automated access refused). The gap is +19 %: the model "
                             "price is an EU price behind a 16.8 % duty under review with import registration; the futures curve is Chinese domestic."),
    binary_event="EU anti-dumping interim review on Chinese silicon (initiated 1 Sep 2026; conclusion within 12-15 months, i.e. 1 Sep-1 Dec 2027)",
    last_share_issue="2026-06-08",     # NOK 300m subsequent offering registered; NOK 1 500m placed 6 May 2026 – both before the balance sheet date
    guidance=dict(ebit_margin=None),   # the CMU targets are an EBITDA margin >20 % over the cycle, leverage <2.5x, reinvestment ~100 % of D&A, payout 30-50 %
    conflicts=None,                    # author's holdings and other conflicts – to be filled by the author (VPFF Standard 3)
    # stress #4 (margins at the last-3-year mean) with one accounting year: the CMU group EBITDA margins 2023-2025 (20 / 21 / 17 %, slide 57) less the
    # 2025 gap between EBITDA and EBIT adj. (17.1 % − 11.2 % = 5.9pp) – EST, and they include CO2 compensation
    margin_hist_ebit_adj=[0.141, 0.151, 0.112],
    disclosures=dict(
        author="Case author (private student case study)",
        price_datetime="27 Nov 2026, close (Oslo Børs, Yahoo Finance) – the last close before the model date 29 Nov 2026",
        rating_definitions="BUY: 12-month expected total return above the cost of equity + 5pp; SELL: below Ke − 5pp; HOLD in between",
        valuation_summary="100% DCF (FCFF after lease payments, value-driver terminal value) with the non-operating items shown as a sum of the parts; "
                          "peer multiples as a cross-check (no weight); rolled forward 12 months",
        update_frequency="After each quarterly report",
        history_12m="3 Nov 2026: BUY, target NOK 48 at NOK 30.92 (first edition); 29 Nov 2026: second edition (this report)",
        status="Private student case study; not investment research or advice",
    ),
    reasons=dict(
        A2="Bear, base and bull are division price, volume and per-tonne cost paths (Drivers G): the bear holds Silicon at the 2026 realised price with the "
           "rational response (a furnace curtailed, fixed costs cut), the bull adds a higher EU duty; costs per tonne make the price drop through.",
        A3="The margin rises from a 2026 trough because raw materials and energy are a cost per tonne while prices recover; the base case stays below the "
           "CMU through-cycle average (22 %, slide 57) and the company's >20 % target; from 2031 the CO2 compensation halves (EST) and power steps up.",
        A4="The peer set mixes trough-earnings commodity multiples with carbon-materials companies; peers carry no weight in the target (cross-check only).",
        A5="RONIC 10 % against a WACC of ~8.5 %: a Silicon-recovery assumption (2025 ROIC 9.0 %, LTM 5.5 %; only Foundry Alloys and Carbon earn above 10 % "
           "today); RONIC = WACC is a what-if run.",
        A8="One year of history on the current perimeter. Through-cycle test on the CMU series instead: group EBITDA margin 24/39/20/21/17 % in 2021-2025 "
           "(mean 24 %, ex 2022 20.5 %); the base case's terminal EBITDA margin is below both, and the series includes CO2 compensation (~5pp in 2025).",
        A9="The GFEX contract is Chinese domestic 553# silicon; Elkem sells into the EU behind a 16.8 % duty under review with registration since 27 Oct 2026. "
           "The EU price rose ~12 % Jun-Sep 2026 (Fastmarkets 5-5-3) while GFEX fell; our 2027 +6 % is mostly that exit rate carried over. If the gap "
           "closed, Silicon would follow the bear path (flat) – the bear case and the 'Silicon price −10 %' run show the value.",
        B17="Working capital falls from 42 % of revenue (YE2025, incl. derivatives) to 37 % at 30 Sep 2026 already and to 34 % by 2028 – half of the gap left "
            "to the company's historic 23 % on its own definition (~0.7bn): the NOK 1bn programme is mostly done.",
        B27="Leverage 3.3x at 30 Sep 2026 against covenants of 4.75x (to Mar 2027) and 4.25x: the covenant breaks below LTM EBITDA of ~1.36bn / ~1.52bn. "
            "NOK 5.5bn cash and ~4.5bn undrawn against 1.9bn of current interest-bearing debt; the bear case (trough persists with curtailment) is the "
            "distress case and the kill list carries the covenant-basis leverage from Q1 2027.",
    ),
)

if __name__ == "__main__":
    d = simulate()
    i = HIST_START
    rev = d["rev"][i]
    ebitda = rev + d["cogs"][i] + d["pers"][i] + d["oth"][i]
    print(YEARS[i], "rev", rev, "EBITDA", ebitda, "EBITDAaL", ebitda + d["lease_pay"][i])
    # the per-tonne build, for the record
    rv = {s: SEG_REV[s][-1] for s in "ABC"}
    vol = {s: SEG_VOL[s][-1] for s in "ABC"}
    unit = {s: (-HIST["cogs"][-1] + HIST["grant"][-1]) * sh / vol[s] for s, sh in zip("ABC", ENGINE["cogs_split"])}
    pers_fix, oth_fix = 2604 * COST_CAPITAL["pers_fixsh"], 3327 * COST_CAPITAL["oth_fixsh"]
    for j, y in enumerate(range(2026, 2034)):
        for s in "ABC":
            vol[s] *= 1 + BASE["vol" + s][j]
            rv[s] *= (1 + BASE["vol" + s][j]) * (1 + BASE["price" + s][j])
        R = sum(rv.values())
        unit = {s: u * (1 + BASE["ucost"][j]) for s, u in unit.items()}
        pers_fix *= (1 + BASE["cpi"][j]) * (1 + BASE["fix_real"][j])
        oth_fix *= (1 + BASE["cpi"][j]) * (1 + BASE["fix_real"][j])
        cogs = sum(unit[s] * vol[s] for s in "ABC") - BASE["grant"][j]
        costs = cogs + pers_fix + R * BASE["pers_var"][j] + oth_fix + R * BASE["oth_var"][j]
        print(y, "rev", round(R), "cogs", round(cogs), "EBITDA", round(R - costs), f"{(R - costs) / R:.1%}")


# ---- research report blocks (deck_builder/build_report.py) --------------------------------------------------------
# Quarterly series on the current perimeter (continuing operations excl. Silicones, Iceland, Roussillon, Yongdeng, India) from the Q3 2026
# and Q2 2026 reports. Q1 and Q4 are differences of reported half-year, nine-month and full-year figures (KILDER.md 3a). Second edition: the lease
# cost is the continuing one (E1) – 2025 96/4 = 24 a quarter, 2026 13 / 14 / 23 (ROU depreciation and interest, Q3 cash 22 + 1; EST split) –
# so ebitdaal = EBITDA − lease and ebit_adj = EBIT + ROU depreciation (19 a quarter in 2025, 13 in 2026) − lease. np = profit from continuing
# operations before minorities. EPS per quarter is not shown (three share counts: 634m, 301m, 363m).
def _q(rev, ebitda, ebitdaal, ebit, ebit_adj, np_, seg, vol_si=None, vol_fa=None, vol_c=None):
    return dict(rev=rev, ebitda=ebitda, ebitdaal=ebitdaal, ebit=ebit, ebit_adj=ebit_adj, np=np_, eps=None,
                vol_si=vol_si, vol_fa=vol_fa, vol_c=vol_c,
                seg={n: dict(rev=r, cebitda=c, volume=v) for n, (r, c, v) in seg.items()})


_SP = "Silicon + Foundry Alloys (old Silicon Products segment, ex Iceland)"
QUARTERS = dict(
    source="Elkem ASA Q3 2026 report (29 Oct 2026) and Q2 2026 report (10 Jul 2026), restated continuing operations; Q1/Q4 derived", date="29 Oct 2026", unit="NOKm",
    seg_ebitda_label="division EBITDA", seg_volume_label="sales volume (kt)",
    kpis=[("Sales volume – Silicon (kt)", "vol_si", "n"), ("Sales volume – Foundry Alloys (kt)", "vol_fa", "n"), ("Sales volume – Carbon (kt)", "vol_c", "n")],
    rows={
        "Q1 2025": _q(3829, 724, 700, 512, 507, 207, {"Carbon": (861, 261, 65), _SP: (2988, 510, 79)}, vol_c=65),
        "Q2 2025": _q(3864, 645, 621, 435, 430, 20, {"Carbon": (854, 242, 68), _SP: (3066, 443, 88)}, vol_c=68),
        "Q3 2025": _q(3675, 646, 622, 435, 430, 318, {"Silicon": (2351, 224, 56), "Foundry Alloys": (1009, 220, 34), "Carbon": (822, 231, 69)}, vol_si=56, vol_fa=34, vol_c=69),
        "Q4 2025": _q(3598, 552, 528, 303, 298, 129, {"Silicon": (2287, 162, 50), "Foundry Alloys": (1034, 202, 32), "Carbon": (735, 174, 60)}, vol_si=50, vol_fa=32, vol_c=60),
        "Q1 2026": _q(3661, 316, 303, 101, 101, 263, {"Carbon": (722, 164, 65), _SP: (2918, 187, 95)}, vol_c=65),
        "Q2 2026": _q(3708, 523, 509, 300, 299, -69, {"Carbon": (741, 172, 65), _SP: (2946, 319, 96)}, vol_c=65),
        "Q3 2026": _q(3587, 554, 531, 312, 302, 451, {"Silicon": (2142, 127, 57), "Foundry Alloys": (1056, 235, 35), "Carbon": (782, 183, 69)}, vol_si=57, vol_fa=35, vol_c=69),
    },
)
# Division history on the current perimeter, NOK bn and EBITDA margin [CMU-26 slides 29, 39, 49, 57; values read from the chart labels]
DIVISION_HISTORY = dict(
    source="Elkem Capital Markets Update 2026, slides 29, 39, 49 and 57", date="29 Oct 2026",
    years=["2021", "2022", "2023", "2024", "2025", "LTM Q3 2026"],
    Silicon=dict(rev=[10.3, 17.6, 11.8, 10.7, 9.5, 9.1], margin=[0.23, 0.38, 0.13, 0.16, 0.09, 0.04], roce=[0.52, 1.18, 0.17, 0.19, 0.06, -0.02]),
    FoundryAlloys=dict(rev=[3.5, 6.0, 5.6, 4.4, 4.2, 4.2], margin=[0.18, 0.38, 0.26, 0.22, 0.21, 0.22], roce=[0.19, 0.65, 0.37, 0.23, 0.18, 0.20]),
    Carbon=dict(rev=[2.2, 3.8, 4.2, 3.6, 3.3, 3.0], margin=[0.23, 0.31, 0.31, 0.31, 0.28, 0.23], roce=[0.37, 0.82, 0.70, 0.58, 0.43, 0.29]),
    group_margin=[0.24, 0.39, 0.20, 0.21, 0.17, 0.13],
)
EVENTS = [  # date, event, source
    ("2027-02-11", "Q4 2026 report", "Elkem financial calendar (NewsWeb 679951, 17 Aug 2026); Yahoo calendar 27 Nov 2026"),
    ("2027-02-25", "NOK 500m bond ELK05 matures (coupon 5.91 % to maturity, NewsWeb 687192)", "elkem.com financing page; NewsWeb 687192 (23 Nov 2026)"),
    ("2027-03-19", "Annual report 2026", "Elkem financial calendar (17 Aug 2026)"),
    ("2027-03-31", "Rana furnace renewal – installation during Q1 2027, three to four months", "Q3 2026 report p4"),
    ("2027-04-22", "Annual general meeting and Q1 2027 report", "Elkem financial calendar (17 Aug 2026)"),
    ("2027-06-30", "Covenant leverage limit steps down from 4.75x to 4.25x (tested from Q2 2027)", "Q3 2026 report note 6"),
    ("2027-07-13", "Half-year report 2027", "Elkem financial calendar (17 Aug 2026)"),
    ("2027-09-01", "EU anti-dumping interim review on Chinese silicon – earliest conclusion (12 months from 1 Sep 2026; at most 15, i.e. 1 Dec 2027)", "Q3 2026 report p4; Commission notice 1 Sep 2026"),
    ("2027-09-17", "NOK 400m bond matures", "elkem.com financing page"),
    ("2027-10-21", "Q3 2027 report", "Elkem financial calendar (17 Aug 2026)"),
]
HISTORY = [  # date, rating, target, price at the call, note
    ("2026-11-03", "BUY", 48, 30.92, "First edition (price 2 Nov 2026, balance sheet 30 Sep 2026); reviewed 27 Nov 2026"),
]
