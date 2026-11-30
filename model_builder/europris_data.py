"""Europris ASA – real case data for the Equity Research DCF toolkit (first edition, 27 November 2026).

Same interface as example_data.py / sats_data.py / elkem_data.py. All figures in NOKm unless stated. History 2019A-2025A,
forecast 2026E-2033E, valuation date 26 November 2026 (last close before the model date 27 November 2026), balance sheet
30 September 2026.

Two segments, as the company reports them – Norway and Sweden (ÖoB) – with Norway's pure-play web shops shown on their own line:
A = Norway, Europris chain (directly operated and franchise stores, wholesale to franchisees), B = Sweden (ÖoB, 92 directly operated
stores), C = Norway, pure play (Lekekassen, Strikkemekka; Lunehjem until 1 Jan 2025). A + C = the company's segment Norway. THE PERIMETER BREAKS IN 2024: ÖoB was a 20 % associate from June 2018 and is consolidated from 2 May
2024, so 2019-2023 "group" = Norway only, 2024 holds eight months of Sweden and 2025 is the first full year. Norway is the
same perimeter in every year (pure plays: Lekekassen from 1 Aug 2021, Strikkemekka from 1 Jul 2022, Lunehjem Mar 2021-Dec 2024).

The forecast is a segment build in Python (_build below: Norway and ÖoB revenue, gross margin, opex, rent, D&A, capex and tax
per year). The workbook receives the group drivers it implies (price/mix per segment, COGS %, the variable cost shares, rent
inflation, D&A %, capex %, the operating tax rate), so the workbook's 2026E is nine months reported + an explicit Q4 2026
estimate (Q4E below) and every later year is the segment build. The same build values each part (SOTP) and every story run.

Sources (all public; every document with URL and date in examples/EPR/data/KILDER.md)
  [AR19]..[AR25]  Europris ASA annual reports 2019-2025 (each year from the latest report that shows it, so restatements are in)
  [Q3-26]  Q3 2026 report, 29 Oct 2026: 9M 2026, balance sheet 30 Sep 2026 (p14), segments (note 4), facilities (note 6), shares (note 7)
  [Q3-26P] Q3 2026 presentation, 29 Oct 2026: targets (p25), store projects (p26), capex per store and rent indexation (p28)
  [Q4-25P] Q4 2025 presentation, 29 Jan 2026: ÖoB remodelling economics per store (p11-12)
  [Q3-25]  Q3 2025 report: SEK 300m capex need for the ÖoB 2028 target (p11)
  [XLS]    Spreadsheet quarterly figures Q3 2026 (company, 29 Oct 2026): quarters 2014-Q3 2026, segments, chain KPIs, ÖoB in SEK
  [NW]     Oslo Børs NewsWeb, issuer EPR (calendar 676049, store openings 676610/680666/687263, FMR 684099, share programme 681200)
  [YF]     Yahoo Finance via yfinance, 26-27 Nov 2026: EPR closes, consensus (5 analysts), peer market data and betas, FX
  [NB]     Norges Bank: 10-year government bond 26 Nov 2026 (4.165 %), SEK/NOK 0.9568 (26 Nov 2026), MPR 3/26 (wages, CPI)
  [MACRO]  SSB, SCB, Riksbank MPR Sep 2026, Konjunkturinstitutet, PwC/NFF Risikopremien 2025 (market risk premium, growth)
EST marks a case team estimate; DERIVED a calculation from reported figures; everything else is reported. No broker research.
"""

YEARS = list(range(2019, 2026))

# ---- segments: A = Norway, B = Sweden (ÖoB), C = not used --------------------------------------------------------
# Revenue = total operating income (IFRS revenue + other income; the company calls it "sales"). 2019-2023: group = Norway
# [AR20 p63-67, AR21 p67-71, AR22 p85-89, AR23 p115-119, AR24 p145-149]; 2024-2025: segment note [AR25 note 4 p150; XLS].
_PP = [0.0, 0.0, 423.0, 750.0, 823.0, 830.5, 828.4]   # pure play: 2023-2025 XLS 'Segment Norway' row PURE PLAY; 2021-2022 DERIVED = group e-commerce
                                                      # 570 / 853 less Europris.no 147 / 103 (Q4-21 p7, Q4-22 p8); none before Lunehjem (Mar 2021) and Lekekassen (Aug 2021)
SEG_REV = {
    "A": [round(a - b, 1) for a, b in zip([6234.4, 8012.6, 8648.2, 9015.8, 9466.9, 9877.5, 10589.7], _PP)],   # segment Norway less pure play
    "B": [0.0, 0.0, 0.0, 0.0, 0.0, 2872.7, 4288.8],     # 2024 = 2 May-31 Dec (eight months); 2019-2023 associate (not consolidated)
    "C": _PP,
}
# Volume = stores at year end (Europris does not disclose sales area or traffic per store, so the location engine runs on
# stores; like-for-like sales growth – reported in value – enters the model as price/mix, Drivers px_a / px_b).
SEG_LOC = {
    "A": [264, 266, 270, 276, 282, 283, 289],          # Europris chain incl. franchise [XLS 'Key figures'; AR text]; franchise 33 -> 21
    "B": [0, 0, 0, 0, 0, 93, 92],                      # ÖoB, consolidated years only (94 stores as an associate, AR19 p87)
    "C": [0, 0, 2, 3, 3, 3, 2],                        # web shops: Lunehjem (Mar 2021), Lekekassen (Aug 2021), Strikkemekka (Jul 2022); Lunehjem sold 1 Jan 2025
}
SEG_VOL = {k: list(v) for k, v in SEG_LOC.items()}
LOCATIONS = [sum(SEG_LOC[k][i] for k in "ABC") for i in range(7)]

HIST = dict(
    # ---- income statement (costs negative) – same pages as SEG_REV ----
    revA=SEG_REV["A"], revB=SEG_REV["B"], revC=SEG_REV["C"],
    cogs=[-3543.7, -4534.1, -4592.1, -4832.8, -5275.7, -7437.5, -8799.0],      # incl. realised and unrealised FX on purchases (AR25 note 19)
    pers=[-985.3, -1138.2, -1230.3, -1295.1, -1373.1, -1865.0, -2238.2],
    oth=[-611.1, -634.8, -742.7, -836.5, -848.4, -1288.1, -1462.1],            # premises (variable rent), transport, marketing, other (AR25 note 9)
    da=[-99.6, -90.3, -99.5, -111.9, -119.6, -145.6, -154.9],                   # DERIVED: total depreciation less right-of-use depreciation
    rou_dep=[-416.1, -449.6, -471.8, -499.1, -555.0, -777.4, -905.4],          # lease notes [AR20 n14 p86 ... AR25 n14 p158]
    special=[0.0] * 7,                                                          # no special items inside EBIT; APM one-offs: ONE_OFFS below
    # net financial items excl. lease interest, INCL. the ÖoB associate and option fair-value items (2020 2.6, 2021 0.2, 2022 4.0,
    # 2023 47.3 = option 101.8 less associate loss and impairment 54.5, 2024 33.9 step-acquisition gains) so that PBT ties
    netfin=[-51.3, -45.9, -21.5, -22.8, -48.1, -51.2, -130.6],
    lease_int=[-46.9, -90.6, -72.7, -80.6, -95.1, -116.6, -134.5],             # lease-liability roll-forward (lease notes)
    tax=[-105.0, -225.5, -313.6, -295.2, -243.1, -230.9, -245.2],
    minority_pl=[0.0, 0.0, -22.2, -21.9, -0.2, -0.8, -1.5],                     # Lekekassen 33 % (Aug 2021-Mar 2023), Strikkemekka, Lunehjem
    lease_pay=[-470.1, -491.8, -521.9, -562.6, -625.3, -877.2, -1025.8],       # DERIVED: principal (financing) + lease interest (inside CFO)
    # ---- balance sheet 31 Dec ----
    gw=[1611.4, 1617.7, 2073.4, 2191.1, 2191.4, 2475.8, 2495.5],                # Sweden NOK 302m of the 2025 figure (AR25 note 12 p156)
    intang=[433.3, 445.6, 656.7, 684.2, 669.7, 665.9, 637.6],                   # software + trademarks 'Europris' and 'Lekekassen' (591, not amortised)
    ppe=[338.4, 326.4, 494.1, 472.5, 509.5, 612.0, 621.7],
    rou=[2404.9, 2262.6, 2320.0, 2434.5, 2541.2, 3294.7, 3247.2],
    other_nca=[151.3, 168.9, 195.3, 246.6, 152.1, 159.0, 188.7],               # deferred tax asset, associates (ÖoB 20 % to 2024), derivatives, other
    inv=[1550.3, 1633.9, 1997.3, 2383.8, 2142.7, 3292.3, 3580.9],
    rec=[181.8, 195.3, 215.5, 215.2, 217.7, 226.9, 218.5],
    oca=[76.4, 87.8, 116.6, 132.9, 211.6, 214.9, 253.2],                        # other receivables, current derivatives, ÖoB option (2023: 101.8)
    cash=[568.0, 540.1, 570.3, 464.5, 676.3, 603.4, 988.1],
    equity=[1977.9, 2213.6, 2620.0, 2960.5, 3561.2, 4057.5, 4310.3],
    minority_bs=[0.0, 0.0, 268.7, 322.1, 50.6, 51.3, 47.0],
    debt_nc=[14.3, 995.1, 1091.5, 1085.3, 1041.8, 1018.5, 997.0],
    debt_c=[1642.0, 0.0, 5.0, 5.0, 5.0, 304.5, 849.3],                          # 2019: term loan reclassified before the Jan 2020 refinancing; 2024-25: RCF/overdraft
    lease_nc=[2004.0, 1850.6, 1913.6, 2015.0, 2080.0, 2566.9, 2520.9],
    lease_c=[414.1, 473.7, 490.2, 522.0, 588.6, 894.0, 913.4],
    deftax=[31.8, 4.7, 52.3, 57.6, 46.3, 56.1, 39.8],
    pay=[616.8, 742.8, 843.9, 876.4, 879.9, 1255.1, 1076.9],
    ocl=[615.0, 997.8, 1353.9, 1381.3, 1058.8, 1341.0, 1476.7],                 # tax, public duties, put option over NCI (27.8 in 2025), other
    # ---- cash flow (condensed; lease interest moved from CFO to lease_pay, DERIVED) ----
    cfo=[1079.4, 1795.5, 1664.1, 1328.3, 1864.1, 1612.4, 1605.0],
    capex=[-157.0, -104.1, -130.8, -116.7, -141.6, -138.5, -131.3],
    acq=[-2.7, -8.0, -553.1, -92.4, -216.6, 19.0, 4.8],                         # 2021 Lekekassen 67 %; 2022 Strikkemekka; 2023 Lekekassen 33 %; 2024 ÖoB (cash acquired)
    div_paid=[-298.7, -323.3, -434.2, -643.9, -603.9, -523.6, -573.0],
    fin_other=[-9.8, -896.2, 6.2, -18.6, -64.9, -165.1, 505.1],                 # debt, treasury shares (2020 buyback 244.5), NCI dividends, FX
    # ---- KPIs and per-share data ----
    volA=SEG_VOL["A"], volB=SEG_VOL["B"], volC=SEG_VOL["C"],
    locA=SEG_LOC["A"], locB=SEG_LOC["B"], locC=SEG_LOC["C"], locations=LOCATIONS,
    ftes=[1814, 1992, 2116, 2132, 2144, 3071, 3202],                            # note 6 of each annual report; 2024-25 incl. ÖoB
    # weighted-average shares, DERIVED = profit to owners of the parent / reported EPS (2.32 / 4.86 / 6.72 / 6.34 / 5.64 / 5.15 / 4.93, income statements
    # AR19 p60 ... AR25 p135), so that history EPS and P/E are on the reported basis of their own year (review F1)
    shares=[round(a / b, 3) for a, b in zip([375.4, 803.6, 1081.8, 1020.0, 908.6, 837.2, 807.1], [2.32, 4.86, 6.72, 6.34, 5.64, 5.15, 4.93])],
    dps=[1.95, 2.70, 4.00, 3.75, 3.25, 3.50, 3.75],                             # for the fiscal year (ordinary + additional)
    price=[34.20, 50.65, 69.98, 68.15, 76.75, 72.70, 95.80],                    # year-end close (AR shareholder pages)
)
SHARES_YE = [165.819, 160.819, 160.972, 161.031, 161.047, 163.649, 163.649]  # issued less treasury shares at year end (for market caps)
EPS_REPORTED = [2.32, 4.86, 6.72, 6.34, 5.64, 5.15, 4.93]
LFL_NORWAY = [0.044, 0.267, 0.0152, -0.0114, 0.0258, 0.0349, 0.0632]           # Europris chain like-for-like, value [AR19 p12; XLS]
CHAIN_SALES_NORWAY = [6561.3, 8387.5, 8569.2, 8585.6, 8944.8, 9323.4, 10032.2]  # incl. franchise stores' retail sales [XLS]


def simulate():
    """Return the historical data dict; assert that every balance sheet balances and every cash flow ties."""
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
        out.setdefault("rev", []).append(rev)
    return out


# ================================================================================================================
# Q4 2026E – the explicit quarter that closes 2026E (nine months reported [Q3-26] + this). Q4 is ~half of the year's EBIT.
# ================================================================================================================
SEKNOK_Q4 = 0.957            # NOK per SEK: Norges Bank 26 Nov 2026 0.9568 (Q3 2026 average 0.983, Q4 2025 1.066) – spot, EST for the quarter
NM9 = dict(rev=7508.9, gp=3360.3, opex=-1950.8, ebitda=1409.5, ebit=867.0, pp=426.6)        # Norway 9M 2026 [Q3-26 note 4; XLS]
SM9 = dict(rev=2957.9, gp=968.0, opex=-866.5, ebitda=101.6, ebit=-157.4, rev_sek=2915.7)   # Sweden 9M 2026 [Q3-26 note 4; XLS]
G9 = dict(rev=10466.7, cogs=-6138.4, pers=-1729.4, oth=-1087.8, ebitda=1511.2, da=-801.5, rou_dep=-686.8, ebit=709.6, netfin=-168.7,
          pbt=540.7, tax=-162.6, np=378.2, nci=-0.2, np_sh=378.1, capex=-203.4, lease_principal=-659.3)   # group 9M 2026 [Q3-26 p13, p16; XLS]
_Q4N = dict(chain_g=0.016,   # Europris chain sales Q4: LFL +1.0 % (Q2 -0.9 %, Q3 -0.1 %; Q4 2025 comparable +3.5 %) + 0.6pp from new stores (9M: chain +4.3 % vs LFL +3.7 %)
            pp_g=-0.07,      # pure play: Q3 2026 -6.9 % after the EU's EUR 3 duty on low-value parcels (1 Jul 2026) and the EUR 2 fee from 1 Nov 2026 [Q3-26 p8]
            gm=0.465,        # Norway gross margin: Q4 2025 45.7 %; Q2/Q3 2026 +0.8/+1.2pp y/y (private label, stronger NOK through 6-month hedges)
            opex_g=0.050,    # opex +5.0 % y/y (Q3 +4.4 %, 9M +6.4 %): wages +4.4 % (Norges Bank), more directly operated stores [Q3-26 p8]
            da=182.0)        # Norway D&A (incl. right-of-use): 9M 2026 542.5 = 180.8 a quarter; Q4 2025 178.7
_Q4S = dict(lfl=0.02,        # ÖoB LFL in SEK: 9M +1.7 %, Q3 +2.1 %
            lost=20.0,       # SEK 2m lost sales per store closed 2-3 weeks for remodelling [Q4-25P p11] x 10 stores (38 -> 48 remodelled, Q3-26 p10)
            gm=0.340,        # Q4 2025 34.0 %; remodelling gains offset by the SEK 1m gross-profit loss per closed store and a weaker SEK vs USD
            opex_g=0.070,    # opex in SEK +7 % y/y (EST): 9M +5.6 % in local currency, Q3 +9.7 %; 34 remodellings in 9M, 10 in Q4; the 2025 base held ERP
                             # implementation costs [Q3-26 p10] (review M8: the earlier comment cited Norway's +6.4 %)
            da=85.0)         # Sweden D&A: 9M 2026 259.0 = 86 a quarter, lower in NOK at the weaker SEK
Q4_NETFIN = -64.0            # net financial items incl. lease interest: Q2 -66.6, Q3 -61.5 (Q1 -40.6 incl. a one-off gain of 13)
Q4_NCI = -0.5
Q4_CAPEX = -60.0             # Q4 2025 -36.3 plus ten ÖoB remodellings at SEK 2.5m [Q4-25P p12]
Q4_ROU = 226.0               # right-of-use depreciation Q3 2026 226.4
LEASE_INT_2026 = 134.0       # EST: 2025 134.5 on a lease liability that fell from 3 434 (YE2025) to 3 352 (30 Sep 2026); quarterly interest not disclosed
LINT_SWEDEN = 0.33           # EST: Sweden's share of lease interest = its share of segment D&A in 2025 (349.7 of 1 060.3)


def _q4():
    n_rev_xpp = (2970.5) * (1 + _Q4N["chain_g"])                  # Q4 2025 Norway revenue 3 372.3 less pure play 401.8
    n_pp = 401.8 * (1 + _Q4N["pp_g"])
    n_rev = n_rev_xpp + n_pp
    n_gp = n_rev * _Q4N["gm"]
    n_opex = -714.3 * (1 + _Q4N["opex_g"])
    n_ebitda = n_gp + n_opex
    n_ebit = n_ebitda - _Q4N["da"]
    s_rev_sek = 1161.2 * (1 + _Q4S["lfl"]) - _Q4S["lost"]
    s_rev = s_rev_sek * SEKNOK_Q4
    s_gp = s_rev * _Q4S["gm"]
    s_opex = -(302.8 / 1.0663) * (1 + _Q4S["opex_g"]) * SEKNOK_Q4  # Q4 2025 opex in SEK at the Q4 2025 rate 1.0663 (1 238.2 / 1 161.2)
    s_ebitda = s_gp + s_opex
    s_ebit = s_ebitda - _Q4S["da"]
    rev = n_rev + s_rev
    ebitda = n_ebitda + s_ebitda
    ebit = n_ebit + s_ebit
    pbt = ebit + Q4_NETFIN
    s_pbt = s_ebit - LINT_SWEDEN * LEASE_INT_2026 / 4 - 7.0       # Swedish interest on the SEK 950m financing (~3 %), EST
    tax = -0.22 * (pbt - min(0.0, s_pbt))                          # no tax income on Swedish losses [Q3-26 p5]
    np_ = pbt + tax
    np_sh = np_ + Q4_NCI
    pers_share = 609.1 / (609.1 + 408.1)                           # Q4 2025 split of opex
    opex = n_opex + s_opex
    return dict(n_rev=n_rev, n_pp=n_pp, n_gp=n_gp, n_opex=n_opex, n_ebitda=n_ebitda, n_ebit=n_ebit,
                s_rev=s_rev, s_rev_sek=s_rev_sek, s_gp=s_gp, s_opex=s_opex, s_ebitda=s_ebitda, s_ebit=s_ebit,
                rev=rev, cogs=-(rev - n_gp - s_gp), pers=opex * pers_share, oth=opex * (1 - pers_share), ebitda=ebitda,
                da=-(_Q4N["da"] + _Q4S["da"]), rou_dep=-Q4_ROU, ebit=ebit, netfin=Q4_NETFIN, pbt=pbt, tax=tax, np=np_, np_sh=np_sh,
                eps=(G9["np_sh"] + np_sh) / 163.66 - (0.03 + 1.50 + 0.79), lease_int=LEASE_INT_2026 - 100.5, capex=Q4_CAPEX)
                # Q4 EPS = full-year EPS less the reported Q1-Q3 EPS (0.03 + 1.50 + 0.79) – as the quarter preview computes it


Q4E = _q4()

# ================================================================================================================
# The segment build, 2026E-2033E. Every input is a driver of one segment; the workbook drivers are derived from it.
# ================================================================================================================
FY = list(range(2026, 2034))
SEKNOK = [None, 0.957, 0.957, 0.957, 0.957, 0.957, 0.957, 0.957]   # 2027E+: spot 26 Nov 2026 held flat (no currency forecast), EST
NO_CPI = [None, 0.026, 0.023, 0.020, 0.020, 0.020, 0.020, 0.020]    # Norwegian CPI 2027 2.6 % (Norges Bank MPR 3/26), then towards the 2 % target, EST
NO_COST = [None, 0.036, 0.033, 0.030, 0.030, 0.030, 0.030, 0.030]   # opex inflation: 60 % wages (4.0 % in 2027, MPR 3/26) + 40 % other costs at CPI, EST
SE_CPI = [None, 0.015, 0.018, 0.020, 0.020, 0.020, 0.020, 0.020]    # Swedish CPIF ~1.5 % 2027 (Riksbank MPR Sep 2026), then the 2 % target, EST
SE_COST = [None, 0.0225, 0.0225, 0.0225, 0.020, 0.020, 0.020, 0.020]  # ÖoB fixed-opex inflation: wages 3.4 % (Konjunkturinstitutet) and CPIF ~1.5-2 %, partly
                                                                     # offset by the shared ERP and sourcing; 2 % from 2030 (= sales inflation, no further erosion), EST
RAMP = (0.35, 0.75, 0.95)    # template default; Europris does not disclose the ramp-up of a new store (EST)

SCN = {
    # Norway: like-for-like (value) per year 2027E-2033E, net openings per year, gross margin path, pure-play growth
    # ÖoB: SEK sales growth, gross margin, underlying opex, closure
    "base": dict(
        lfl=[0.025] * 7,        # about market growth: retail goods volume ~+1 % (SSB/Norges Bank consumption 2.1 % in 2027, goods below services) + ~1.5 % price;
                                # NOT the company's 'above market' – Q2-Q3 2026 LFL -0.9 % / -0.1 % while Rusta, Normal and Jula grew 7-11 % in Norway
        net=[3] * 7,            # what has been delivered: net +1 / +6 / +2 in 2024-2026 (average 3), below the guided net five a year
        gm=[0.456, 0.453, 0.451, 0.451, 0.451, 0.451, 0.451],   # FX lag: NOK 5-10 % stronger vs USD/EUR with 6-month hedges -> H1 2027 tailwind; long run = 2020-2025 mean 45.1 %
        pp=[-0.02, 0.02, 0.02, 0.02, 0.02, 0.02, 0.02],
        oob_phase=[0.55, 0.88, 0.92, 0.92, 0.92, 0.92, 0.92],   # share of ÖoB sales in remodelled stores past their 12-month ramp (48 of 92 at YE2026, ~85 by YE2027)
        oob_under=[0.015, 0.018, 0.02, 0.02, 0.02, 0.02, 0.02],# un-remodelled sales keep pace with Swedish inflation (they fell in real terms 2018-2025)
        oob_uplift=0.125,       # sales +10-15 % per remodelled store after the ramp [Q4-25P p12] – mid-point
        oob_gm_uplift=0.025,    # gross margin +2-3pp per remodelled store [Q4-25P p12] – mid-point
        oob_gm_fx=[-0.005, 0, 0, 0, 0, 0, 0],                  # weaker SEK vs USD (+7 % y/y) and CNY (+14 %) reaches COGS in 2027 through 6-month hedges, EST
        oob_closure=None,
    ),
    "bull": dict(
        lfl=[0.035] * 7,        # the company's 'above market' delivered: ~1pp above our market proxy
        net=[5] * 7,            # the guided net five a year
        gm=[0.458, 0.456, 0.454, 0.454, 0.454, 0.454, 0.454],
        pp=[0.0, 0.04, 0.04, 0.04, 0.04, 0.04, 0.04],
        oob_target=True,        # SEK 5bn at a 5 % EBIT margin in 2029 – the end-2028 target one year late; held after
        oob_closure=None,
    ),
    "bear": dict(
        lfl=[0.010] * 7,        # negative in real terms (CPI ~2-2.6 %) as Rusta, Normal, Jula and Clas Ohlson keep opening in Norway
        net=[1] * 7,
        gm=[0.448, 0.446, 0.446, 0.446, 0.446, 0.446, 0.446],   # promotions to defend traffic: 0.5pp below the base, inside the 2020-2025 range
        pp=[-0.06, -0.02, 0.0, 0.0, 0.0, 0.0, 0.0],
        oob_closure=2029,       # losses continue in 2027-2028 (no lift from the remodelling), the chain is closed at the start of 2029
        oob_phase=[0.20, 0.20, 0.0, 0.0, 0.0, 0.0, 0.0], oob_under=[0.0] * 7, oob_uplift=0.05, oob_gm_uplift=0.0, oob_gm_fx=[-0.005, 0, 0, 0, 0, 0, 0],
    ),
}
# ÖoB closure costs in the bear case (EST, NOKm, booked in 2029; inputs from the balance sheet so the reader can redo them):
#   leases: half of Sweden's lease liability bought out or sublet at a loss – Sweden ~1/3 of 3 352 (30 Sep 2026, by its 2025 share of D&A) x 50 %
#   inventory: NOK 977m (30 Sep 2026, Q3-26 note 4) sold at 60 % of cost -> loss 40 %, cash in 60 %
#   staff: six months of Swedish personnel cost (~55 % of segment opex, EST)
#   goodwill (NOK 302m) and the Swedish deferred tax asset (NOK 113m) written off – non-cash, no value effect
CLOSURE = dict(lease_liab=3352.0 / 3, lease_share=0.50, inventory=977.0, inv_recovery=0.60, staff_months=6, staff_share=0.55, other=50.0)


def _sweden_path(p, base_rev_sek, base_gm, base_opex_und, base_da_sek):
    """ÖoB per year 2027E-2033E in SEK: revenue, gross margin, opex, D&A (incl. right-of-use), capex."""
    out = []
    rev, und_opex, da, phase_prev = base_rev_sek, base_opex_und, base_da_sek, 0.15     # 2026: ~15 % of sales in ramped remodelled stores (EST)
    remod_stores = [37, 0, 0, 0, 0, 0, 0]          # remodellings 2027E: 85 of 92 (seven excluded for planning/relocation, EST) less 48 at YE2026
    for i in range(7):
        if p.get("oob_target"):
            g = [0.09, 0.09, 0.05, 0.02, 0.02, 0.02, 0.02][i]                 # 4 080 -> ~5 090 in 2029
            rev_n = rev * (1 + g)
            gm = [0.335, 0.345, 0.355, 0.355, 0.355, 0.355, 0.355][i]
        else:
            ph = p["oob_phase"][i]
            rev_n = rev * (1 + p["oob_under"][i]) * (1 + p["oob_uplift"] * ph) / (1 + p["oob_uplift"] * phase_prev)
            gm = 0.314 + 0.009 + p["oob_gm_uplift"] * ph + p["oob_gm_fx"][i]   # 2025 31.4 % + 0.9pp harmonisation/joint sourcing (9M 2026 +2.4pp in total), EST
            phase_prev = ph
        # opex: 85 % fixed (inflation), 15 % variable with sales; remodelling one-off opex SEK 1.1m per store [Q4-25P p11]
        und_opex = und_opex * (0.85 * (1 + SE_COST[i + 1]) + 0.15 * rev_n / rev)
        remod_opex = 1.1 * remod_stores[i]
        da = da * (1 + SE_CPI[i + 1]) + (10.0 if i == 0 else (6.0 if i == 1 else 0.0))   # rent CPI-indexed; depreciation of the SEK 2.5m remodelling capex per store (8 years)
        capex = 2.5 * remod_stores[i] + (25.0 if i == 0 else 55.0 * (1 + SE_CPI[i + 1]) ** (i - 1))   # remodelling SEK 2.5m per store [Q4-25P p12] + maintenance/IT
                                                                                     # (EST: ~the depreciation of owned assets once the remodelled fixtures need refreshing)
        if p.get("oob_target"):
            # opex set so that the EBIT margin is 5 % in 2029 and held: the target as stated (Q3-26 p11), a year late
            m = [0.0, 0.03, 0.05, 0.05, 0.05, 0.05, 0.05][i]
            if i == 0:
                opex = und_opex + remod_opex
            else:
                opex = rev_n * gm - da - m * rev_n
            und_opex = opex - remod_opex if i == 0 else opex
        else:
            opex = und_opex + remod_opex
        out.append(dict(rev=rev_n, gm=gm, opex=opex, da=da, capex=capex))
        rev = rev_n
    return out


def _build(name="base"):
    """Segment build 2026E-2033E. Returns per-year segment lines, the group lines and the workbook drivers they imply."""
    p = SCN[name]
    q = Q4E
    # ---------------- 2026E = 9M reported + Q4E
    n = dict(rev=[NM9["rev"] + q["n_rev"]], gp=[NM9["gp"] + q["n_gp"]], opex=[NM9["opex"] + q["n_opex"]],
             da=[(NM9["ebitda"] - NM9["ebit"]) + _Q4N["da"]], pp=[NM9["pp"] + q["n_pp"]], stores=[291])
    s = dict(rev=[SM9["rev"] + q["s_rev"]], rev_sek=[SM9["rev_sek"] + q["s_rev_sek"]], gp=[SM9["gp"] + q["s_gp"]],
             opex=[SM9["opex"] + q["s_opex"]], da=[(SM9["ebitda"] - SM9["ebit"]) + _Q4S["da"]], stores=[92])
    lease = [-(G9["rou_dep"] - Q4_ROU) + LEASE_INT_2026]            # 2026E lease payments = RoU depreciation (9M + Q4E) + lease interest (EST)
    lease_n = [lease[0] * (1 - 0.33)]                                # split by the 2025 segment shares of D&A (EST)
    lease_s = [lease[0] * 0.33]
    capex = [G9["capex"] + Q4_CAPEX]
    # ---------------- 2027E-2033E
    rate26 = s["rev"][0] / s["rev_sek"][0]
    opex_sek = -s["opex"][0] / rate26
    und_sek = opex_sek - 1.1 * 44                                     # remodelling opex in 2026: 34 stores in 9M + 10 in Q4 at SEK 1.1m
    da_sek = s["da"][0] / rate26
    sw = _sweden_path(p, s["rev_sek"][0], None, und_sek, da_sek)
    meq_n = [289 + 2 * RAMP[0]]                                       # 2026: net +2 (three openings, one closure) [NW; Q3-26P p26]
    opens = [0.0, 0.0, 2.0]
    n_cap = 128.0                                                     # Norway capex excl. openings 2027E: IT/maintenance 50 + category 25-35 + ~11 modernisations x 2.0 +
                                                                      # ~10 relocations x 1.7 + Moss initiatives (Q3-26P p28), EST
    closed = False
    n_opex_u = [n["opex"][0]]
    for i in range(7):
        # ---- Norway
        net = p["net"][i]
        op = max(0, net)
        o3, o2, o1 = opens
        meq = meq_n[-1] + min(0, net) + op * RAMP[0] + o1 * (RAMP[1] - RAMP[0]) + o2 * (RAMP[2] - RAMP[1]) + o3 * (1 - RAMP[2])
        opens = [o2, o1, op]
        stores = n["stores"][-1] + net
        rev_x = (n["rev"][-1] - n["pp"][-1]) * (meq / meq_n[-1]) * (1 + p["lfl"][i] + p.get("lfl_shift", 0.0))
        pp = n["pp"][-1] * (1 + p["pp"][i])
        rev = rev_x + pp
        gm = p["gm"][i] + p.get("gm_shift", 0.0)
        g_st = stores / n["stores"][-1] - 1
        opex_u = n_opex_u[-1] * (0.75 * (1 + NO_COST[i + 1]) * (1 + g_st) + 0.25 * rev / n["rev"][-1])
        n_opex_u.append(opex_u)
        opex = opex_u * p.get("opex_mult", 1.0)                         # what-if: opex level +1 % (not compounding)
        ln = lease_n[-1] * (1 + NO_CPI[i + 1]) * (1 + g_st)
        da_own = 0.0100 * rev                                            # Norway owned D&A ~1.0 % of sales (2025: ~1.07 % by our allocation, EST)
        n["rev"].append(rev); n["gp"].append(rev * gm); n["opex"].append(opex); n["pp"].append(pp); n["stores"].append(stores)
        n["da"].append(da_own + ln * 0.87)
        meq_n.append(meq)
        lease_n.append(ln)
        n_capex = n_cap * (1.025 ** i) + 2.4 * op                       # new store NOK 2.4m (Q3-26P p28)
        # ---- Sweden
        fx = SEKNOK[i + 1]
        x = sw[i]
        yr = 2027 + i
        if p.get("oob_closure") and yr >= p["oob_closure"]:
            closed = True
        if closed:
            s["rev"].append(0.0); s["rev_sek"].append(0.0); s["gp"].append(0.0); s["opex"].append(0.0); s["da"].append(0.0); s["stores"].append(0)
            lease_s.append(0.0)
            s_capex = 0.0
        else:
            s["rev"].append(x["rev"] * fx); s["rev_sek"].append(x["rev"]); s["gp"].append(x["rev"] * (x["gm"] + p.get("gm_shift", 0.0)) * fx)
            s["opex"].append(-x["opex"] * fx * p.get("opex_mult", 1.0)); s["stores"].append(92)
            ls = lease_s[-1] * (1 + SE_CPI[i + 1]) * fx / (SEKNOK[i] or rate26) if i else lease_s[-1] * (1 + SE_CPI[1]) * fx / rate26
            lease_s.append(ls)
            s["da"].append(x["da"] * fx)
            s_capex = x["capex"] * fx
        capex.append(-(n_capex + s_capex))
        lease.append(lease_n[-1] + lease_s[-1])
    # ---------------- group lines
    rev = [a + b for a, b in zip(n["rev"], s["rev"])]
    gp = [a + b for a, b in zip(n["gp"], s["gp"])]
    opex = [a + b for a, b in zip(n["opex"], s["opex"])]
    ebitda = [g + o for g, o in zip(gp, opex)]
    n_ebitda = [g + o for g, o in zip(n["gp"], n["opex"])]
    s_ebitda = [g + o for g, o in zip(s["gp"], s["opex"])]
    lint = [LEASE_INT_2026 / lease[0]] + [0.13] * 7                    # interest share of lease payments: 13.1 % in 2025
    rou = [l * (1 - li) for l, li in zip(lease, lint)]
    da_tot = [a + b for a, b in zip(n["da"], s["da"])]
    da_own = [t - r for t, r in zip(da_tot, rou)]
    ebit = [e - d for e, d in zip(ebitda, da_tot)]
    # segment EBIT (IFRS 16) and EBIT adj. (pre-IFRS 16 = EBIT less lease interest; Sweden's share of lease interest by its share of rent)
    n_ebit = [e - d for e, d in zip(n_ebitda, n["da"])]
    s_ebit = [e - d for e, d in zip(s_ebitda, s["da"])]
    s_lsh = [ls / l if l else 0 for ls, l in zip(lease_s, lease)]
    lease_int = [l * li for l, li in zip(lease, lint)]
    s_ebit_adj = [e - li * sh for e, li, sh in zip(s_ebit, lease_int, s_lsh)]
    n_ebit_adj = [e - li * (1 - sh) for e, li, sh in zip(n_ebit, lease_int, s_lsh)]
    # bear: closure costs in the first closed year
    exit_cost = [0.0] * 8
    exit_nwc = [0.0] * 8
    if p.get("oob_closure"):
        j = FY.index(p["oob_closure"])
        c = CLOSURE
        staff = -s["opex"][j - 1] * c["staff_share"] * c["staff_months"] / 12
        inv_loss = c["inventory"] * (1 - c["inv_recovery"])
        exit_cost[j] = c["lease_liab"] * c["lease_share"] + inv_loss + staff + c["other"]
        exit_nwc[j] = inv_loss                     # the written-down part of inventory does not come back as cash
        s_ebit_adj[j] -= exit_cost[j]
        s_ebit[j] -= exit_cost[j]
        ebit[j] -= exit_cost[j]
        opex[j] -= exit_cost[j]
        ebitda[j] -= exit_cost[j]
    ebit_adj = [a + b for a, b in zip(n_ebit_adj, s_ebit_adj)]
    # ---------------- tax: 22 % on Norway; no tax on Swedish losses and none on Swedish profits while the losses last [AR25 note 11; Q3-26 p5]
    s_loss_pool = 113.4 / 0.206 + 0.0                                # recognised Swedish loss carry-forwards ~NOK 550m (DTA 113.4 at 20.6 %) + losses from 2026 on
    op_tax = []
    s_tax = []
    for i in range(8):
        tn = 0.22 * n_ebit_adj[i]
        se = s_ebit_adj[i]
        if se < 0:
            s_loss_pool += -se
            ts = 0.0
        else:
            use = min(se, s_loss_pool)
            s_loss_pool -= use
            ts = 0.206 * (se - use)
        s_tax.append(ts)
        op_tax.append((tn + ts) / ebit_adj[i] if abs(ebit_adj[i]) > 1 else 0.22)   # a negative group EBIT (bear exit year) still pays Norway's tax
    nwc_pct = [None] + [0.100] * 7                                       # NWC 10.1 % of revenue at YE2025 (inventory 3 581); held at 10 %, EST
    return dict(name=name, n=n, s=s, rev=rev, gp=gp, opex=opex, ebitda=ebitda, n_ebitda=n_ebitda, s_ebitda=s_ebitda, lease=lease,
                lease_n=lease_n, lease_s=lease_s, lint=lint, lease_int=lease_int, rou=rou, da_own=da_own, ebit=ebit, ebit_adj=ebit_adj,
                n_ebit=n_ebit, s_ebit=s_ebit, n_ebit_adj=n_ebit_adj, s_ebit_adj=s_ebit_adj, capex=capex, op_tax=op_tax, s_tax=s_tax,
                exit_cost=exit_cost, exit_nwc=exit_nwc, nwc_pct=nwc_pct, meq_n=meq_n, s_lsh=s_lsh, loss_pool_end=s_loss_pool)


# ================================================================================================================
# From the segment build to the workbook drivers (location mode). The workbook's own formulas, replicated in _wb():
#   revenue  = last year x mature-equivalent stores / last year's x (1 + price/mix)           -> price/mix per segment solved
#   fixed    = fixed share of 2025 opex x (1 + cpi) x (1 + 0.7 x growth in average stores)
#   rent     = last year x (1 + cpi) x (1 + growth in average stores)                          -> cpi solved from the rent path
#   variable = revenue x variable share                                                       -> variable shares solved from total opex
# ================================================================================================================
COST_CAPITAL = dict(pers_fixsh=0.70, oth_fixsh=0.60, central=0.30, lev_t=1.5, bb_on=0, bb_g=0.05)
# Store staff, rent-related services, logistics (Moss) and IT are largely fixed per store; marketing, card fees and freight scale with
# sales (EST, the company gives no split). No buybacks are modelled: none since 2020, the board has paid dividends above the 50-60 %
# policy instead (68 % for 2024, 76 % for 2025); the leverage capacity is shown as an exhibit, not as a forecast.
PERS25, OTH25, LEASE25, NWC25 = 2238.2, 1462.1, 1025.8, 1499.0     # NWC = inventory + receivables + other current assets - payables - other current liabilities
LOC25, LOC24 = 289 + 92 + 2, 283 + 93 + 3


def _drivers(b, name="base"):
    p = SCN[name]
    out = {k: [] for k in ("priceA", "priceB", "priceC", "netA", "netB", "cogs", "pers_var", "oth_var", "cpi", "da", "mcapex", "nwc", "tax", "lease_int")}
    pf, of = PERS25 * COST_CAPITAL["pers_fixsh"], OTH25 * COST_CAPITAL["oth_fixsh"]
    pv_sh = PERS25 * (1 - COST_CAPITAL["pers_fixsh"]) / (PERS25 * (1 - COST_CAPITAL["pers_fixsh"]) + OTH25 * (1 - COST_CAPITAL["oth_fixsh"]))
    lease_prev, loc_prev, avg_prev = LEASE25, LOC25, (LOC25 + LOC24) / 2
    meq_prev_a, rev_prev_a, rev_prev_b, rev_prev_c = 289.0, SEG_REV["A"][-1], SEG_REV["B"][-1], SEG_REV["C"][-1]
    net_a = [2] + list(p["net"])
    loc_b_prev = 92
    for i in range(8):
        # revenue
        meq_a = b["meq_n"][i]
        rev_x = b["n"]["rev"][i] - b["n"]["pp"][i]
        out["priceA"].append(rev_x / (rev_prev_a * meq_a / meq_prev_a) - 1)
        out["priceC"].append(b["n"]["pp"][i] / rev_prev_c - 1)
        rb = b["s"]["rev"][i]
        loc_b = b["s"]["stores"][i]
        out["priceB"].append(0.0 if (rb == 0 or rev_prev_b == 0) else rb / rev_prev_b - 1)
        out["netA"].append(net_a[i])
        out["netB"].append(loc_b - loc_b_prev)
        meq_prev_a, rev_prev_a, rev_prev_b, rev_prev_c, loc_b_prev = meq_a, rev_x, rb, b["n"]["pp"][i], loc_b
        R = b["rev"][i]
        out["cogs"].append(1 - b["gp"][i] / R)
        # rent and the fixed base
        loc = b["n"]["stores"][i] + loc_b + 2
        avg = (loc_prev + loc) / 2
        loc_g = avg / avg_prev - 1
        cpi = b["lease"][i] / (lease_prev * (1 + loc_g)) - 1
        out["cpi"].append(cpi)
        pf *= (1 + cpi) * (1 + (1 - COST_CAPITAL["central"]) * loc_g)
        of *= (1 + cpi) * (1 + (1 - COST_CAPITAL["central"]) * loc_g)
        var = -b["opex"][i] - pf - of
        out["pers_var"].append(var * pv_sh / R)
        out["oth_var"].append(var * (1 - pv_sh) / R)
        lease_prev, loc_prev, avg_prev = b["lease"][i], loc, avg
        out["da"].append(b["da_own"][i] / R)
        opened = max(0, net_a[i])
        out["mcapex"].append((-b["capex"][i] - opened * 2.4) / R)
        out["nwc"].append(0.100 if i else 0.100)
        out["lease_int"].append(b["lint"][i])
        if i == 0:
            out["tax"].append((-G9["tax"] - Q4E["tax"]) / (G9["pbt"] + Q4E["pbt"]))      # 2026E: the P&L tax rate of 9M + Q4E (26 %)
        else:
            out["tax"].append(b["op_tax"][i])
    # the bear-case exit costs: the inventory write-down is not released as cash
    for i, x in enumerate(b["exit_nwc"]):
        if x:
            out["nwc"][i] = (0.100 * b["rev"][i] + x) / b["rev"][i]
    return out


_B = _build("base")
_D = _drivers(_B)

BASE = dict(
    volA=[0.0] * 8, volB=[0.0] * 8, volC=[0.0] * 8,          # segment mode only (not used)
    priceA=[round(x, 5) for x in _D["priceA"]],                # Europris chain sales per mature store: 2026E = 9M + Q4E; 2027E+ like-for-like 2.5 %
    priceB=[round(x, 5) for x in _D["priceB"]],                # ÖoB in NOK: 2026E 9M + Q4E (SEK/NOK 0.998 -> 0.957); 2027E+ the remodelling maths (_sweden_path)
    priceC=[round(x, 5) for x in _D["priceC"]],                # pure play: 2026E -3.4 % (9M flat, Q4E -7 %), 2027E -2 % (EU parcel duty), +2 % after
    lflA=[0.0] * 8, lflB=[0.0] * 8, lflC=[0.0] * 8,            # volume per store is held: like-for-like is reported in value and sits in price/mix
    netA=_D["netA"], netB=_D["netB"], netC=[0] * 8,
    cogs=[round(x, 5) for x in _D["cogs"]],                    # from the segment gross margins and the sales mix (Norway ~45 %, ÖoB 33-34.5 %)
    pers_var=[round(x, 5) for x in _D["pers_var"]],            # solved: total opex of the segment build less the fixed part
    oth_var=[round(x, 5) for x in _D["oth_var"]],
    cpi=[round(x, 5) for x in _D["cpi"]],                      # = rent inflation (CPI-indexed leases, Q3-26P p28): Norway CPI and Swedish CPIF in NOK; 2026E from the
                                                               # reported right-of-use depreciation (9M 686.8) + lease interest; it also moves the fixed cost base
    fix_real=[0.0] * 8, lease=[0.07] * 8, s2c=[50.0] * 8,      # segment mode only
    da=[round(x, 5) for x in _D["da"]],                        # D&A of owned assets: 9M 2026 114.7 (801.5 - 686.8); 2027E+ Norway 1.05 % of sales + ÖoB remodelling
    mcapex=[round(x, 5) for x in _D["mcapex"]],                # 2026E 9M 203.4 + Q4E 60; 2027E Norway 128 + ÖoB remodelling 37 x SEK 2.5m; then maintenance
    capex_loc=[2.4] * 8,                                       # NOK 2.4m per new Europris store (Q3-26P p28)
    nwc=_D["nwc"],
    tax=[round(x, 5) for x in _D["tax"]],                      # 22 % on Norway, nothing on Swedish losses (no tax income recognised in 2026, Q3-26 p5) and nothing on
                                                               # Swedish profits while the loss carry-forwards last (~NOK 550m recognised at YE2025 + the losses from 2026)
    payout=[0.74, 0.65] + [0.60] * 6,                          # DPS held at NOK 3.75 in 2026E-2027E (74 % / 65 %), then the top of the 50-60 % policy (Q3-26P p25);
                                                               # paid 68 % (2024) and 76 % (2025). Review F7: a cut to 60 % in 2026E was not credible at 0.6x leverage
    rate_debt=[round(-(G9["netfin"] + Q4_NETFIN + LEASE_INT_2026) / (HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1]), 5)] + [0.10] * 7,
    # interest on OPENING year-end NIBD (the workbook avoids circularity): year-end is the seasonal low (858 at YE2025, 1 402 at 30 Sep 2026), so
    # 2026E net financial items ex leases of 98.7 (9M 168.7 incl. lease interest + Q4E 64 - 134) are 11.5 % of it; 10 % from 2027E, EST
    rate_cash=[0.030] * 8,
    lease_int=[round(x, 5) for x in _D["lease_int"]],
    min_share=[0.0008] + [0.002] * 7,                          # Strikkemekka 33 % (NCI 0.2 % of profit in 2025)
)

TERMINAL = dict(tg=0.020, ronic=0.10, tax=0.22, exit=9.0)
# RONIC 10 % (review M5, advisor's decision): ~1.2x the WACC. Incremental returns 2021-2025 were negative (NOPAT down, capital +NOK 1.9bn with the
# pure plays, ÖoB and inventory), against 52 % in 2019-2023; a new Europris store still earns far above the WACC (deep dive 4).
# g 2.0 % = PwC/NFF 2025 survey median and Norges Bank's inflation target. RONIC 12 % (EST): a new Europris store costs NOK 2.4m of capex plus
# ~NOK 5m of net working capital and earns far more than the WACC (deep dive 4), but terminal growth is mostly price, competitors keep opening and
# ÖoB earns below its cost of capital – 12 % is ~1.5x the WACC, below today's 18 % ROIC. Exit 9.0x EV/EBITDAaL is a cross-check only.

WACC_INPUTS = dict(rf=0.04165, erp=0.050, size=0.0, specific=0.0, spread=0.0125, target_dv=0.10, blume=1)
RF_3M_AVG = 0.044585   # Norges Bank B.10Y.GBON, average of 67 business days 26 Aug-26 Nov 2026 (sensitivity, not the base: house practice is the spot rate)
# Beta (review M2, advisor's decision): median Blume-adjusted unlevered beta of the four Nordic peers regressed on their home indices (HOME_BETAS, 0.855);
# Europris's own regression beta (0.62 5y monthly / 0.42 2y weekly vs OSEBX, R² < 0.1) is shown beside it and is lower; the international discounters
# are a memo line. Size premium 0 % per ANALYSE.md 1.2 (> NOK 5bn); the SATS (1.0 %) and Elkem (0.75 %) cases differ – Oscar's call (case.md).
# rf = Norwegian 10-year government bond, 26 Nov 2026 (Norges Bank GOVT_GENERIC_RATES, 4.165 %). ERP 5.0 % = PwC/NFF 2025 median. Size premium
# 0 %: market cap NOK 13.8bn > NOK 5bn (house rule, ANALYSE 1.2); liquid OSEBX share. Spread 125bp: NIBOR + margin on the DNB/Nordea/Danske
# facilities (no rating; covenant 3.5x vs 0.64x). Target D/(D+E) 10 %: NIBD of ~NOK 1.0-1.5bn over the year against a NOK 13.8bn market cap.
# Cross-check: the company's own impairment test uses 10.0 % pre-tax for Norway and 14.6 % pre-tax for Sweden (AR25 note 12 p156).

ENGINE = dict(rev_mode=2, ramp=RAMP, util_tol=0.15, scenario_from_year2=True)   # 2026E = 9M reported + Q4E in every scenario

# ---- the workbook replica (Python) – the same formulas as Model/DCF/WACC, used for the SOTP, the story runs and the scenario calibration
MARKET_SHARES = 163.6595


def _wacc():
    import statistics
    bu = statistics.median([(0.67 * pz[10] + 0.33) / (1 + (1 - pz[12]) * pz[11]) for pz in PEERS])
    w = WACC_INPUTS
    dv = w["target_dv"]
    bl = bu * (1 + (1 - TERMINAL["tax"]) * dv / (1 - dv))
    ke = w["rf"] + bl * w["erp"] + w["size"] + w["specific"]
    return (1 - dv) * ke + dv * (w["rf"] + w["spread"]) * (1 - TERMINAL["tax"]), ke, bu, bl


STUB = 34 / 365          # 27 Nov -> 31 Dec 2026, as the workbook computes it (Inputs stub)


def _fcff(b, d):
    nwc_prev = NWC25
    out = []
    for i in range(8):
        R = b["rev"][i]
        nop = b["ebit_adj"][i] * (1 - d["tax"][i])
        nwc = R * d["nwc"][i]
        out.append(nop + b["da_own"][i] + b["capex"][i] - (nwc - nwc_prev))
        nwc_prev = nwc
    return out


def _pv(cf, ebit_last_m, rev_last, wacc=None, g=None, ronic=None):
    wacc = wacc or _wacc()[0]
    g = TERMINAL["tg"] if g is None else g
    ronic = ronic or TERMINAL["ronic"]
    per = [STUB / 2] + [STUB + n - 1.5 for n in range(2, 9)]
    pv = sum(cf[i] * (STUB if i == 0 else 1) / (1 + wacc) ** per[i] for i in range(8))
    nop_ty = rev_last * (1 + g) * ebit_last_m * (1 - TERMINAL["tax"])
    tv = nop_ty * (1 - g / ronic) / (wacc - g)
    return pv, tv / (1 + wacc) ** per[-1]


def value(name="base", wacc=None):
    """DCF of a segment-build scenario: total and per part (NOKm and NOK per share)."""
    b = _build(name)
    d = _drivers(b, name)
    tot = _fcff(b, d)
    pv, pvtv = _pv(tot, b["ebit_adj"][-1] / b["rev"][-1], b["rev"][-1], wacc)
    eq = pv + pvtv - (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["minority_q"] + MARKET["associates_q"] - MARKET["pension_q"] + MARKET["other_adj"]
    return dict(b=b, d=d, fcff=tot, pv=pv, pvtv=pvtv, ev=pv + pvtv, eq=eq, ps=eq / MARKET_SHARES)


# ================================================================================================================
# The balance sheet of 30 September 2026 and the fourth quarter (lessons from the Elkem review: roll from the reported
# balance sheet, and value the cash the quarter after it generates)
# ================================================================================================================
BS_Q3 = dict(inv=3697.2, rec=202.7, oca=222.5, pay=1309.6, ocl=25.3 + 297.2 + 27.8 + 533.5, debt=998.375 + 1442.403, cash=1039.300, leases=2432.2 + 919.8,
             equity=4046.5, nci=47.2, provisions=203.5)       # Q3-26 p14; ocl = tax payable, public duties, put option liability, other current liabilities
TAX_ACCRUAL_Q3 = BS_Q3["provisions"] - HIST["deftax"][-1]   # 163.7: 'Provisions' rose from 39.8 (YE2025 = deferred tax) to 203.5 while tax payable fell to 25.3 after
# NOK 281m of tax was paid; the rise matches the 9M tax expense (162.6) and the line was 207.7 at 30 Sep 2025 too. The report does not explain it –
# our reading (unconfirmed): the year's accrued tax is presented under provisions in the interim balance sheet. Treated as a current liability here.
NWC_Q3 = BS_Q3["inv"] + BS_Q3["rec"] + BS_Q3["oca"] - BS_Q3["pay"] - BS_Q3["ocl"] - TAX_ACCRUAL_Q3   # 1 765.3 – seasonal build ahead of Christmas (YE2025: 1 499.0)


def _q4_bridge(b, d):
    """Q4 2026E free cash flow from the 30 Sep 2026 balance sheet to year-end, on the workbook's definitions."""
    nwc_ye = b["rev"][0] * d["nwc"][0]
    q_lint = LEASE_INT_2026 - 100.5                     # lease interest Q4E (9M EST 100.5 = 3/4 of the year)
    ebit_adj = Q4E["ebit"] - q_lint
    nopat = ebit_adj * (1 - d["tax"][0])
    da_own = -Q4E["da"] - Q4_ROU
    fcff = nopat + da_own + Q4_CAPEX - (nwc_ye - NWC_Q3)
    netfin_x = Q4_NETFIN + q_lint                       # net financial items excl. lease interest
    fcfe = fcff + netfin_x * (1 - d["tax"][0])
    return dict(nwc_ye=nwc_ye, ebit_adj=ebit_adj, nopat=nopat, da_own=da_own, capex=Q4_CAPEX, d_nwc=-(nwc_ye - NWC_Q3), fcff=fcff,
                netfin_x=netfin_x, fcfe=fcfe, nibd_ye=(BS_Q3["debt"] - BS_Q3["cash"]) - fcfe)


Q4_BRIDGE = _q4_bridge(_B, _D)
FCFF_2026_MODEL = _fcff(_B, _D)[0]
# The workbook values STUB (9.6 %) of the full-year 2026E FCFF; the cash generated after the 30 Sep balance sheet is the Q4 2026E FCFF (the
# seasonal working-capital release of ~268 at Christmas, net of the interim tax accrual). The difference is added in the EV bridge (Inputs other_adj), EST.
Q4_CASH_ADJ = Q4_BRIDGE["fcff"] - STUB * FCFF_2026_MODEL

MARKET = dict(
    company="Europris ASA", ticker="EPR", exchange="Oslo Børs", sector="Discount variety retail – Norway and Sweden",
    currency="NOK", unit="NOKm", team="[Case team name]",
    model_date=(2026, 11, 29), val_date=(2026, 11, 27), price_date=(2026, 11, 27), bs_date=(2026, 9, 30),
    share_price=84.60,                # close Fri 27 Nov 2026 (unchanged from 26 Nov), the last close before the reviewed edition of 29 Nov 2026 [YF]
    shares=163.66,                    # m, 166 968 888 issued less 3 309 373 treasury shares (Q3-26 note 7 p20; NewsWeb 681200)
    dilutive=0.0,                     # EPS basic = diluted; no options or convertibles (AR25 note 17)
    high52=99.80, low52=79.60,        # closing prices, 12 months to 26 Nov 2026 (28 Apr 2026 cum-dividend / 30 Oct 2026) [YF]
    consensus_tp=95.2,                # mean of 5 analysts (85-110), Yahoo Finance 27 Nov 2026; the company publishes no consensus
    debt_q=BS_Q3["debt"], cash_q=BS_Q3["cash"], leases_q=BS_Q3["leases"],   # 30 Sep 2026 [Q3-26 p14]: NIBD 1 401.478 = the company's APM 1 401 (Q3-26 p4)
    minority_q=47.2,                  # non-controlling interests (Strikkemekka 33 %), book value
    associates_q=0.0,                 # no associates since ÖoB was consolidated (2 May 2024)
    pension_q=0.0,                    # defined-contribution pensions; the NCI put option (27.8) sits in other current liabilities, i.e. in NWC
    other_adj=round(Q4_CASH_ADJ, 1),  # Q4 2026E cash flow after the balance-sheet date that the stub does not capture (EST, see Q4_BRIDGE)
    equity_issue_fc1=0.0,
    seg_a="Norway – Europris", seg_b="Sweden – ÖoB", seg_c="Norway – pure play", vol_unit="Stores / web shops, year end",
    loc_label="stores / web shops", rpu_label="revenue per store / web shop (NOKm)",
    peer_lease=1,                     # Yahoo enterprise values include lease liabilities (IFRS 16); EBIT is IFRS 16 operating profit
    peer_year=1,                      # EV/EBIT: peers' trailing multiple on 2026E (≈ LTM); NTM EV multiples are not public without a paid terminal
    peer_year_by={"pe": 2},           # P/E: forward P/E on 2027E EPS (review M3; advisor: EV/EBIT + forward P/E, Nordic set)
    fictional=False,
    data_note="Europris reports and NewsWeb; Yahoo Finance; Norges Bank – line by line in KILDER.md and europris_data.py",
    yahoo="EPR.OL", index_yahoo="OSEBX.OL", free_float="~98 % (AR25 note 21)",
    beta_note="Raw betas: OLS on each peer's home index (Kid vs OSEBX, Clas Ohlson vs OMXSPI, Tokmanni vs OMX Helsinki 25: 5y monthly; Rusta vs OMXSPI: "
              "3y weekly, listed Oct 2023), Yahoo adjusted closes to 26 Nov 2026. Blume-adjusted (0.67 x raw + 0.33), unlevered with D/E = financial debt excl. "
              "leases over market cap (Yahoo quarterly balance sheet).",
    beta_blume_column=True,
    cons_note="Yahoo Finance, 27 Nov 2026 (FX of the day); home-index betas: own regressions. One lease basis (IFRS 16): EV = market cap + financial "
              "debt + lease liabilities - cash from each peer's latest quarterly balance sheet (Clas Ohlson rebuilt this way – Yahoo's EV field was below "
              "its market cap); EV/EBIT = EV / trailing operating profit. Tokmanni's trailing EBIT holds a EUR 24m goodwill impairment (left blank), Clas "
              "Ohlson's forward P/E of 41x is inconsistent with its 27x trailing (left blank). 2026E column = trailing twelve months, 2027E = forward P/E",
)

# Peers = the Nordic set (advisor's decision after the review, M2/M3): betas regressed on each home index, multiples on one lease basis. Market cap and
# EV in NOKm at Yahoo FX (EUR 10.689, SEK 0.953). Raw beta = own OLS (HOME_BETAS below). Multiples: FY0 = trailing twelve months; FY1 = forward P/E.
HOME_BETAS = {  # peer: (index, window, raw beta, standard error, n) – Yahoo adjusted closes to 26 Nov 2026, OLS of returns on the index
    "Tokmanni": ("OMX Helsinki 25", "5y monthly", 0.761, 0.255, 61), "Rusta": ("OMXSPI", "3y weekly (listed Oct 2023)", 0.946, 0.184, 158),
    "Clas Ohlson": ("OMXSPI", "5y monthly", 1.031, 0.277, 61), "Kid": ("OSEBX", "5y monthly", 0.756, 0.260, 61)}
OWN_BETA = {"5y monthly": (0.619, 0.255, 61, 0.091), "2y weekly": (0.416, 0.167, 106, 0.056), "3y weekly": (0.410, 0.150, 158, 0.046)}  # Europris vs OSEBX
PEERS = [  # name, country, mcap, ev, evs(3), evebitda(3), evebit(3), pe(3), ebit margin, growth, raw beta (home index), D/E (ex leases), tax
    ("Tokmanni", "FI", 3920, 13550, (0.71, None, None), (None, None, None), (None, None, None), (None, 8.5, None), 0.046, 0.029, 0.761, 0.764, 0.20),
    ("Rusta", "SE", 11355, 15946, (1.30, None, None), (None, None, None), (16.7, None, None), (20.0, 16.5, None), 0.077, 0.099, 0.946, 0.0, 0.206),
    ("Clas Ohlson", "SE", 31833, 31512, (2.55, None, None), (None, None, None), (20.1, None, None), (26.6, None, None), 0.127, 0.165, 1.031, 0.0, 0.206),
    ("Kid", "NO", 6194, 8437, (2.02, None, None), (None, None, None), (16.4, None, None), (19.6, 14.5, None), 0.123, 0.123, 0.756, 0.156, 0.22),
]
PEER_GROUPS = {"Nordic peers": ["Tokmanni", "Rusta", "Clas Ohlson", "Kid"]}
# International discounters – memo only (not in the beta median or the peer value): Yahoo 5y monthly betas vs their own markets, IFRS 16 EV where the
# reporter is IFRS. name, country, mcap NOKm, EV/EBIT LTM, P/E LTM, P/E fwd, Yahoo raw beta, D/E ex leases, tax
PEERS_MEMO = [("B&M", "UK", 44700, 13.7, 18.3, 13.8, 1.103, 0.283, 0.25), ("Dollarama", "CA", 413183, 36.5, 45.1, 38.4, 0.313, 0.050, 0.265),
              ("Dollar General", "US", 299974, None, 18.1, 16.7, 0.191, 0.149, 0.21), ("Five Below", "US", 117223, None, 19.6, 19.6, 0.906, 0.0, 0.21)]
# Not in either table: Outlet Group (Yahoo has P/E only: 21.1x trailing, 14.3x forward, 27 Nov 2026), Pepco (Yahoo mixes PLN prices with EUR
# accounts), Dollar Tree (P/E 18.4x / 19.1x). Action is private (3i).


def _wb_forecast(drv, adj=None):
    """The workbook's Model sheet in Python (location mode, segments A and B): revenue, EBIT adj. and FCFF from a driver set.
    `adj` = scenario adjustments as on Drivers section B (price, cogs, pers, oth in pp; open in stores a year per segment)."""
    a = dict(price=0.0, cogs=0.0, pers=0.0, oth=0.0, open=0)
    a.update(adj or {})
    rev = {k: SEG_REV[k][-1] for k in "ABC"}
    loc = {k: SEG_LOC[k][-1] for k in "ABC"}
    meq = dict(loc)
    opens = {k: [0.0, 0.0, 0.0] for k in "ABC"}
    L_prev, avg_prev = float(sum(loc.values())), (sum(loc.values()) + sum(SEG_LOC[k][-2] for k in "ABC")) / 2
    pf, of = PERS25 * COST_CAPITAL["pers_fixsh"], OTH25 * COST_CAPITAL["oth_fixsh"]
    lease, nwc_prev = LEASE25, NWC25
    o = {k: [] for k in ("rev", "rev_a", "rev_b", "ebitda", "lease", "ebit_adj", "fcff", "loc", "opened")}
    for i in range(8):
        opened = 0.0
        on = 0.0 if (i == 0 and ENGINE.get("scenario_from_year2")) else 1.0     # the switch leaves 2026E (9M reported + Q4E) alone
        for sg in "ABC":
            net = (drv["net" + sg][i] if sg != "C" else 0) + a["open"] * on
            net = max(net, -loc[sg])
            op = max(0.0, net)
            o3, o2, o1 = opens[sg]
            mp = meq[sg]
            loc[sg] += net
            meq[sg] = meq[sg] + min(0.0, net) + op * RAMP[0] + o1 * (RAMP[1] - RAMP[0]) + o2 * (RAMP[2] - RAMP[1]) + o3 * (1 - RAMP[2])
            opens[sg] = [o2, o1, op]
            rev[sg] = (rev[sg] * meq[sg] / mp if mp else 0.0) * (1 + drv["price" + sg][i] + a["price"] * on)
            opened += op
        R = rev["A"] + rev["B"] + rev["C"]
        L = loc["A"] + loc["B"] + loc["C"]
        avg = (L_prev + L) / 2
        loc_g = avg / avg_prev - 1
        cpi = drv["cpi"][i]
        pf *= (1 + cpi) * (1 + (1 - COST_CAPITAL["central"]) * loc_g)
        of *= (1 + cpi) * (1 + (1 - COST_CAPITAL["central"]) * loc_g)
        lease = lease * (1 + cpi) * (1 + loc_g)
        costs = R * (drv["cogs"][i] + a["cogs"] * on) + pf + R * (drv["pers_var"][i] + a["pers"] * on) + of + R * (drv["oth_var"][i] + a["oth"] * on)
        ebitda = R - costs
        da = R * drv["da"][i]
        ebit_adj = ebitda - lease - da
        nwc = R * drv["nwc"][i]
        capex = R * drv["mcapex"][i] + opened * drv["capex_loc"][i]
        fcff = ebit_adj * (1 - drv["tax"][i]) + da - capex - (nwc - nwc_prev)
        for k, v in (("rev", R), ("rev_a", rev["A"]), ("rev_b", rev["B"]), ("ebitda", ebitda), ("lease", lease), ("ebit_adj", ebit_adj),
                     ("fcff", fcff), ("loc", L), ("opened", opened)):
            o[k].append(v)
        nwc_prev, L_prev, avg_prev = nwc, L, avg
    return o


def _wb_value(drv, adj=None, wacc=None, other_adj=None):
    o = _wb_forecast(drv, adj)
    pv, pvtv = _pv(o["fcff"], o["ebit_adj"][-1] / o["rev"][-1], o["rev"][-1], wacc)
    oa = MARKET["other_adj"] if other_adj is None else other_adj
    eq = pv + pvtv - (MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["minority_q"] + MARKET["associates_q"] - MARKET["pension_q"] + oa
    return eq / MARKET_SHARES, o


def _drv_full(name="base"):
    """A complete workbook driver set (the BASE keys) for a segment-build scenario – what the story runs write into Drivers."""
    d = _drivers(_build(name), name)
    out = {k: list(v) for k, v in BASE.items()}
    for k in ("cogs", "pers_var", "oth_var", "cpi", "da", "mcapex", "nwc", "tax", "lease_int"):
        out[k] = [round(x, 6) for x in d[k]]
    out["priceA"], out["priceB"], out["priceC"] = ([round(x, 6) for x in d[k]] for k in ("priceA", "priceB", "priceC"))
    out["netA"], out["netB"] = d["netA"], d["netB"]
    return out


def _wbkeys(drv):
    return dict(priceA=drv["priceA"], priceB=drv["priceB"], priceC=drv["priceC"], netA=drv["netA"], netB=drv["netB"], cogs=drv["cogs"], pers_var=drv["pers_var"],
                oth_var=drv["oth_var"], cpi=drv["cpi"], da=drv["da"], mcapex=drv["mcapex"], nwc=drv["nwc"], tax=drv["tax"], capex_loc=drv["capex_loc"])


STORY = {k: _drv_full(k) for k in ("base", "bear", "bull")}
STORY_VALUE = {k: _wb_value(_wbkeys(STORY[k]))[0] for k in STORY}


def pnl(name="base"):
    """The workbook's P&L, net debt and dividends in Python (Model sections 2 and 4, buybacks off): EBIT, PBT, EPS, DPS, NIBD per year."""
    b = _build(name)
    d = _drivers(b, name)
    fcff = _fcff(b, d)
    nibd_prev = HIST["debt_nc"][-1] + HIST["debt_c"][-1] - HIST["cash"][-1]
    dps_prev = HIST["dps"][-1]
    sh = MARKET["shares"]
    out = {k: [] for k in ("ebit", "netfin", "pbt", "tax", "np_sh", "eps", "dps", "nibd", "lev", "ebitdaal")}
    for i in range(8):
        rate = BASE["rate_debt"][i] if nibd_prev > 0 else BASE["rate_cash"][i]
        netfin = -nibd_prev * rate
        ebit = b["ebit_adj"][i] + b["lease"][i] * b["lint"][i]
        pbt = b["ebit_adj"][i] + netfin
        tax = -pbt * d["tax"][i]
        np_ = pbt + tax
        np_sh = np_ * (1 - BASE["min_share"][i])
        eps = np_sh / sh
        dps = max(0.0, eps * BASE["payout"][i])
        nibd = nibd_prev - (fcff[i] + netfin * (1 - d["tax"][i])) + dps_prev * (HIST["shares"][-1] if i == 0 else sh)
        ebitdaal = b["ebitda"][i] - b["lease"][i]
        for k, v in (("ebit", ebit), ("netfin", netfin), ("pbt", pbt), ("tax", tax), ("np_sh", np_sh), ("eps", eps), ("dps", dps), ("nibd", nibd),
                     ("lev", nibd / ebitdaal), ("ebitdaal", ebitdaal)):
            out[k].append(v)
        nibd_prev, dps_prev = nibd, dps
    return out


def _solve_switch(story):
    """The uniform price/mix and COGS adjustments (from 2027E, both segments) that give the workbook's scenario switch the story run's DCF value AND
    its 2027E EBIT adj. – so the switch and the story have the same DCF and the same 12-month target (the peer leg uses 2026E EBIT and 2027E EPS).
    Nested bisection on the workbook replica; no rounding (review M6)."""
    v_t, o_t = _wb_value(_wbkeys(STORY[story]))
    # match 2027E net profit (EPS) rather than EBIT: the switch keeps the base tax rate, the story has its own
    nf = pnl(story)["netfin"][1]
    ts, tb = STORY[story]["tax"][1], BASE["tax"][1]
    e_t = (o_t["ebit_adj"][1] + nf) * (1 - ts) / (1 - tb) - nf

    def cogs_for(px):
        lo, hi = -0.10, 0.10
        for _ in range(60):
            mid = (lo + hi) / 2
            e = _wb_forecast(_wbkeys(BASE), dict(price=px, cogs=mid))["ebit_adj"][1]
            lo, hi = (lo, mid) if e < e_t else (mid, hi)
        return (lo + hi) / 2
    lo, hi = -0.08, 0.08
    for _ in range(60):
        mid = (lo + hi) / 2
        v = _wb_value(_wbkeys(BASE), dict(price=mid, cogs=cogs_for(mid)))[0]
        lo, hi = (mid, hi) if v < v_t else (lo, mid)
    px = (lo + hi) / 2
    return px, cogs_for(px)


_PX_BEAR, _CG_BEAR = _solve_switch("bear")
_PX_BULL, _CG_BULL = _solve_switch("bull")

SCENARIO_ADJ = [  # key, label, bear, base, bull, comment
    # The scenarios are stories built segment by segment (SCN, _build): bear = Norway LFL 1 % (negative in real terms) and ÖoB closed in 2029 after two
    # more loss years, with exit costs of ~NOK 1.3bn; bull = Norway 'above market' (3.5 %) with five openings a year and ÖoB at SEK 5bn / 5 % in 2029.
    # The workbook's scenario switch applies uniform adjustments from 2027E (ENGINE scenario_from_year2); price/mix and COGS below are solved so that the
    # switch gives the story run's DCF and 2027E EBIT adj., hence the same target (what-if runs 'Bear story' / 'Bull story' write the full paths).
    ("vol", "Volume per store (pp p.a.; like-for-like sits in price/mix)", 0.0, 0.0, 0.0, "Not used – Europris reports like-for-like in value"),
    ("price", "Price/mix growth from 2027E, both segments (pp p.a.) – solved", _PX_BEAR, 0.0, _PX_BULL,
     "Solved with the COGS line so the switch gives the story run's DCF and 2027E EBIT adj. (bear: Norway LFL 1 %, ÖoB closed 2029; bull: LFL 3.5 %, ÖoB at target)"),
    ("open", "Net new stores per segment per year (count)", 0, 0, 0,
     "0 on the switch (it would add stores to every segment); the story runs use Norway net 1 (bear) / 5 (bull) a year"),
    ("cogs", "COGS in % of revenue from 2027E (pp) – solved", _CG_BEAR, 0.0, _CG_BULL, "Solved with the price line; 2026E is 9M reported + Q4E in every scenario"),
    ("pers", "Personnel expenses, variable part (pp of revenue)", 0.0, 0.0, 0.0, "Wages are in the base case (4.0 % in 2027) in every scenario"),
    ("oth", "Other opex, variable part (pp of revenue)", 0.0, 0.0, 0.0, ""),
    ("capex", "Maintenance capex in % of revenue (pp)", 0.0, 0.0, 0.0, "Unchanged"),
    ("tg", "Terminal growth (pp)", 0.0, 0.0, 0.0, "2 % in every scenario – the difference is in the margins"),
    ("exit", "Exit multiple, EV/EBITDAaL (x)", -1.0, 0.0, 1.0, "Cross-check only"),
    ("prob", "Scenario probability (for weighted value)", 0.25, 0.55, 0.20, "Must sum to 100%"),
]


# ================================================================================================================
# Sum of the parts (Python, on the workbook's own formulas): Norway estate / Norway openings / pure play / ÖoB / net debt
# ================================================================================================================
PUREPLAY_EVS = 212.0 / 0.33 / 609.0   # 1.05x: Europris paid NOK 212m for the last 33 % of Lekekassen (28 Mar 2023) on 2023 sales of 609 [AR23 note 15 p139]


def _seg_fcff(b, d):
    """FCFF per segment: Norway taxed at 22 %, ÖoB with its own (cash) tax; NWC pro rata to revenue; 2026E scaled to the workbook's P&L rate."""
    s_rou = [ls * (1 - li) for ls, li in zip(b["lease_s"], b["lint"])]
    s_down = [sd - r for sd, r in zip(b["s"]["da"], s_rou)]
    n_down = [t - x for t, x in zip(b["da_own"], s_down)]
    s_capex = [-(44 * 2.5 + 25.0) * b["s"]["rev"][0] / b["s"]["rev_sek"][0]] + [0.0] * 7      # 2026E: 44 remodellings x SEK 2.5m + SEK 25m maintenance, EST
    for i in range(1, 8):
        s_capex[i] = b["capex"][i] - (-(128.0 * 1.025 ** (i - 1) + 2.4 * max(0, SCN[b["name"]]["net"][i - 1])))
    n_capex = [c - sc for c, sc in zip(b["capex"], s_capex)]
    out = {"N": [], "S": []}
    _r25 = sum(SEG_REV[k][-1] for k in "ABC")
    nwc_prev = {"N": NWC25 * (SEG_REV["A"][-1] + SEG_REV["C"][-1]) / _r25, "S": NWC25 * SEG_REV["B"][-1] / _r25}
    for i in range(8):
        R = b["rev"][i]
        nwc_tot = R * d["nwc"][i]
        shares = {"N": b["n"]["rev"][i] / R, "S": b["s"]["rev"][i] / R}
        nwc = {"N": nwc_tot * shares["N"], "S": nwc_tot - nwc_tot * shares["N"]}
        tax_n = 0.22 * b["n_ebit_adj"][i]
        tax_s = b["s_tax"][i]
        if i == 0:                                                       # scale 2026E to the workbook's P&L tax rate
            k = b["ebit_adj"][0] * d["tax"][0] / (tax_n + tax_s)
            tax_n, tax_s = tax_n * k, tax_s * k
        out["N"].append(b["n_ebit_adj"][i] - tax_n + n_down[i] + n_capex[i] - (nwc["N"] - nwc_prev["N"]))
        out["S"].append(b["s_ebit_adj"][i] - tax_s + s_down[i] + s_capex[i] - (nwc["S"] - nwc_prev["S"]))
        nwc_prev = nwc
    return out


def sotp(name="base"):
    """Value per part, NOKm and NOK per share; the parts sum to the DCF of the scenario."""
    b = _build(name)
    d = _drivers(b, name)
    w = _wacc()[0]
    sf = _seg_fcff(b, d)
    nm = b["n_ebit_adj"][-1] / b["rev"][-1]          # each segment's share of the group's terminal margin (the TV is linear in it)
    sm = b["s_ebit_adj"][-1] / b["rev"][-1]
    pv_n, tv_n = _pv(sf["N"], nm, b["rev"][-1], w)
    pv_s, tv_s = _pv(sf["S"], sm, b["rev"][-1], w)
    norway = pv_n + tv_n
    oob = pv_s + tv_s
    # Norway openings: the same scenario with no net openings after 2026 (workbook replica)
    drv = _wbkeys(_drv_full(name))
    v_all = _wb_value(drv)[0]
    drv0 = dict(drv, netA=[drv["netA"][0]] + [0] * 7)
    v_none = _wb_value(drv0)[0]
    openings = (v_all - v_none) * MARKET_SHARES
    pure = PUREPLAY_EVS * b["n"]["pp"][0]
    nd = -(MARKET["debt_q"] - MARKET["cash_q"]) - MARKET["minority_q"] + MARKET["other_adj"]
    parts = [("Norway – existing estate (EST: Norway less openings and pure play)", norway - openings - pure),
             ("Norway – net openings 2027E-2033E", openings),
             ("Norway – pure play: allocation at the 2023 Lekekassen price, 1.05x sales (EST)", pure),
             ("Sweden – ÖoB", oob),
             ("Net debt 30 Sep 2026, minorities and the Q4 2026E cash flow", nd)]
    tot = sum(v for _, v in parts)
    return dict(name=name, parts=[(k, v, v / MARKET_SHARES) for k, v in parts], total=tot, ps=tot / MARKET_SHARES, wacc=w,
                check=_wb_value(drv)[0], leases_memo=MARKET["leases_q"],
                norway_ebit_2026=b["n_ebit"][0], oob_ebit_m=[x / r if r else None for x, r in zip(b["s_ebit"], b["s"]["rev"])])


SOTP_BASE = sotp("base")
SOTP_ALL = {k: sotp(k) for k in ("bear", "base", "bull")}
OOB_VALUE_BASE = {k: v for k, v, _ in SOTP_BASE["parts"]}["Sweden – ÖoB"]       # used by the what-if run 'ÖoB worth nothing'

# ---- reverse DCF on the segments: what the price implies for Norway like-for-like and for ÖoB's margin
def _implied_lfl(price=84.60):
    lo, hi = -0.06, 0.04
    base_lfl = list(SCN["base"]["lfl"])
    for _ in range(50):
        mid = (lo + hi) / 2
        SCN["base"]["lfl"] = [x + mid for x in base_lfl]
        v = value("base")["ps"]
        lo, hi = (mid, hi) if v < price else (lo, mid)
    SCN["base"]["lfl"] = base_lfl
    return base_lfl[0] + (lo + hi) / 2


def _implied_oob_margin(price=84.60):
    """Shift ÖoB's opex (pp of its sales, every year from 2027E) until the group DCF equals the price; return the implied 2030E EBIT margin."""
    v0 = value("base")
    ps_gap = (v0["ps"] - price) * MARKET_SHARES          # NOKm of value the price does not pay for
    b = v0["b"]
    w = _wacc()[0]
    per = [STUB / 2] + [STUB + n - 1.5 for n in range(2, 9)]
    s_rev = b["s"]["rev"]
    # PV of 1pp of ÖoB sales after tax at 22 % (losses carry no tax shield, profits are sheltered – 22 % is the long-run rate in the TV)
    pv1 = sum(0.01 * s_rev[i] * (1 / (1 + w) ** per[i]) for i in range(1, 8)) + 0.01 * s_rev[-1] * (1 + TERMINAL["tg"]) * (1 - TERMINAL["tax"]) * (
        1 - TERMINAL["tg"] / TERMINAL["ronic"]) / (w - TERMINAL["tg"]) / (1 + w) ** per[-1]
    shift = ps_gap / pv1 / 100
    return b["s_ebit"][4] / s_rev[4] - shift, shift


IMPLIED = dict(lfl=_implied_lfl(), oob_m2030=_implied_oob_margin()[0])

# ================================================================================================================
# Consensus, variant view, scenarios, kill criteria
# ================================================================================================================
CONSENSUS = dict(
    # Europris publishes no consensus (investor.europris.no 'Analyst coverage' shows none; AR25 p189 lists seven brokers). Yahoo Finance, 27 Nov 2026,
    # five analysts: revenue and EPS for 2026E-2027E and Q4 2026E, mean target NOK 95.2 (85-110). EBITDA, EBIT and DPS: not available.
    source="Yahoo Finance (27 Nov 2026): revenue and EPS, 5 analysts; EBITDA, EBIT and DPS not available – Europris publishes no consensus",
    date=(2026, 11, 27), n=5, buy=2, hold=3, sell=0,     # recommendations: 1 strong buy, 1 buy, 3 hold, 0 sell
    rev=[15125.2, 15891.1, None], ebitda=[None, None, None], ebit=[None, None, None], eps=[5.25, 6.56, None], dps=[None, None, None],
)
CONSENSUS_Q = dict(source="Yahoo Finance, 5 analysts (27 Nov 2026); EBITDA, EBIT and net profit not available", date="27 Nov 2026",
                   rev=4658.5, eps=2.98, ebitda=None, ebitdaal=None, ebit_adj=None, ebit=None, np=None)


PNL = pnl("base")

VARIANT = [  # topic, our view, consensus view, why we differ (evidence), what proves it – and when, metric key, year (1-3)
    ("Norway like-for-like and the fourth quarter",
     "Q4 2026E revenue NOK 4.51bn (-2 % y/y): Norway chain LFL +1 %, pure play -7 %, ÖoB in NOK -10 % at the weaker SEK; Q4 EPS NOK 2.78",
     "Q4 2026E revenue NOK 4.66bn (+1 %) and EPS NOK 2.98 (Yahoo, 5 analysts)",
     "Norway LFL -0.9 % (Q2) and -0.1 % (Q3) after the Easter-flattered Q1; SEK/NOK 0.957 vs 1.066 in Q4 2025; pure play -6.9 % in Q3 after the EU parcel duty [Q3-26 p3-9; Norges Bank]",
     "Q4 2026 report, 27 Jan 2027: Norway LFL for Q4 and the Christmas season", "rev", 1),
    ("Earnings in 2027",
     "EPS 2027E below the market: Norway's margin flat at ~13.8 % (opex growing with 4 % wages) and ÖoB still loss-making (EBIT -2.3 %)",
     "EPS 2027E NOK 6.56 (5.82-6.99; revised down from 6.91 90 days ago) – needs ÖoB near break-even or a higher Norway margin",
     "9M 2026: Norway opex +6.4 % vs sales +4.0 %; ÖoB 9M EBIT -157 (-186) with a gross margin +2.4pp – the gain went into remodelling opex and the SEK [Q3-26 p5-9]",
     "Q1 2027 report, 15 Apr 2027: Norway opex growth and ÖoB's first quarter with 48 remodelled stores", "eps", 2),
    ("What the price pays for",
     "Norway alone is worth more than the share price at our WACC (sum of the parts); ÖoB in our base case is worth about zero, not the target",
     "At NOK 84.60 the market pays ~10x Norway's EBIT and nothing for ÖoB; the mean target of NOK 95.2 sits between",
     "EV excl. leases ~NOK 14.7bn (incl. the Q4 cash flow) against Norway EBIT 2026E of ~NOK 1.5bn; ÖoB's 2026 loss guided 'in line with 2025' [Q4-25 p12]",
     "Annual report 2026, 17 Mar 2027: the Swedish impairment test (headroom) and the 2027 plan", "eps", 1),
]
SCENARIO_STORIES = {  # story, what has to happen, signpost to watch
    "bear": ("Norway's like-for-like stays at ~1 % (negative in real terms) as Rusta, Normal and Jula keep opening; ÖoB loses money two more years and is closed in 2029",
             "Norway LFL below 1 % for four quarters and ÖoB's 2027 EBIT no better than 2026",
             "Norway LFL each quarter; ÖoB EBIT vs 2025-26; the Swedish impairment test"),
    "base": ("Norway grows with the market (LFL 2.5 %), opens three net stores a year and holds a 13 % EBIT margin; ÖoB reaches ~1 % EBIT on the remodelling",
             "Q4 2026 Norway LFL ≥ 0 % and ÖoB EBIT positive in H2 2027",
             "Norway LFL and opex growth; ÖoB gross margin and opex in SEK"),
    "bull": ("Norway beats the market (LFL 3.5 %) with the guided five openings a year; ÖoB reaches SEK 5bn at a 5 % EBIT margin in 2029, a year late",
             "Norway LFL above 3 % and ÖoB EBIT margin above 3 % in 2028",
             "ÖoB sales in SEK vs the SEK 5bn path; Norway LFL vs SSB's index"),
}
KILL = [  # KPI label, Model row key, kill if ('below'/'above'), threshold, watch buffer, format ('pct'/'mult')
    ("Gross margin, group", "gm", "below", 0.395, 0.010, "pct"),
    ("EBIT adj. margin (pre-IFRS 16)", "ebit_adj_m", "below", 0.065, 0.010, "pct"),
    ("Cash conversion (FCFF / EBITDAaL)", "cconv", "below", 0.300, 0.100, "pct"),
    ("NIBD / EBITDAaL", "lev", "above", 1.50, 0.50, "mult"),
]
# Dated criteria the workbook rows cannot carry (measured in the company's reports). Exported with the estimates (kill_list) so the research book,
# the dashboard and the proposed judgement row are checked against the same list. None is breached at publication (27 Nov 2026).
KILL_TEXT = [
    "Europris chain like-for-like below -2.0 % in Q4 2026 (Q4 report 27 Jan 2027; Q3 2026: -0.1 %, Q4 2025: +3.5 %)",
    "ÖoB (segment Sweden) EBIT for 2026 below NOK -180m (Q4 report 27 Jan 2027; 9M 2026: -157; our 2026E: -155)",
    "ÖoB EBIT in H1 2027 worse than H1 2026 (NOK -107m) – the first half with 48+ remodelled stores (H1 report 9 Jul 2027)",
    "Norway gross margin, last twelve months, below 44.0 % (LTM Q3 2026: 45.0 %; each quarterly report, next 27 Jan 2027)",
    "Inventory days above 165 at year-end 2026 (inventory / COGS x 365; YE2025: 149 days; Q4 report 27 Jan 2027)",
    "NIBD excl. leases / EBITDA excl. IFRS 16 above 1.5x at year-end 2026 (bank definition; YE2025: 0.64x, covenant 3.5x)",
    "Impairment of the Swedish goodwill (NOK 302m) in the 2026 accounts (annual report 17 Mar 2027)",
]

# ---- audit inputs (model_builder/audit.py) ----
META = dict(
    sector="consumer", cyclical=False, commodity=None, binary_event=None, reporting_currency="NOK",
    last_share_issue=None,            # no share issue; 10 263 treasury shares sold to executives on 28 Aug 2026 (NewsWeb 681200) – before the balance-sheet date
    guidance=dict(ebit_margin=None),  # the targets are segment- and ÖoB-specific (SEK 5bn / 5 % EBIT by end-2028), not a group EBIT margin; see the targets table
    conflicts=None,                   # author's holdings and other conflicts – to be filled by the author (VPFF Standard 3)
    disclosures=dict(
        author="Case author (private student case study)",
        price_datetime="27 Nov 2026, close (Oslo Børs, Yahoo Finance) – the last close before the reviewed edition of 29 Nov 2026",
        rating_definitions="BUY: 12-month expected total return above the cost of equity + 5pp; SELL: below Ke − 5pp; HOLD in between",
        valuation_summary="70% DCF (FCFF after lease payments, value-driver terminal value) + 30% peer multiples, rolled forward 12 months",
        update_frequency="After each quarterly report",
        history_12m="First edition: first build 27 Nov 2026 (BUY, TP 107, not published), reviewed edition 29 Nov 2026",
        status="Private student case study; not investment research or advice",
    ),
    reasons=dict(
        B19="The return on new capital in the explicit period is high because most of the growth is price (like-for-like) on existing stores and ÖoB's losses "
            "shrinking – neither needs capital beyond the remodelling capex already in the forecast; openings carry their NOK 2.4m capex and 10 % working capital.",
        B20="The WACC uses a target D/(D+E) of 10 % (NIBD of NOK 1.0-1.5bn over the year: 9 % of the market cap at the 30 Sep seasonal peak, ~6 % at YE2025); "
            "the forecast builds net cash because no buybacks are modelled. A lease-inclusive D/V would be wrong with FCFF after rent.",
        A2="The value range is wide (bear 40 % below base, bull 39 % above). The revenue spread on the scenario switch is narrow because the switch applies "
           "uniform adjustments; the bear story's revenue loss is ÖoB's closure in 2029 (-NOK 4.6bn of revenue a year, story run in the what-if table) and its "
           "Norway like-for-like of 1 % vs 3.5 % in the bull brackets the 2019-2025 history outside the pandemic years (-1.1 % to +6.3 %).",
    ),
)

ONE_OFFS = [  # year, item, NOKm, line, source – for the adjusted figures (the company publishes no adjusted EBIT since 2020)
    (2023, "ÖoB 20 %: share of loss and goodwill impairment -54.5; option at fair value +101.8", 47.3, "financial items", "AR23 note 16 p140"),
    (2024, "ÖoB step acquisition: option and 20 % stake remeasured", 34.0, "financial items", "AR25 note 15 p159"),
    (2025, "Unrealised FX in COGS -8; unrealised swap and currency-swap losses -27", -35.0, "COGS / financial items", "Q4-25 p7; AR25 note 10"),
    (2026, "9M: unrealised FX in COGS +11; hedge-termination gain +13 (Q1)", 24.0, "COGS / financial items", "Q3-26 p5"),
]

if __name__ == "__main__":
    d = simulate()
    for i, y in enumerate(YEARS):
        rev = d["rev"][i]
        ebitda = rev + d["cogs"][i] + d["pers"][i] + d["oth"][i]
        ebit = ebitda + d["da"][i] + d["rou_dep"][i] + d["special"][i]
        pbt = ebit + d["netfin"][i] + d["lease_int"][i]
        np_ = pbt + d["tax"][i]
        print(y, "rev", round(rev, 1), "EBITDA", round(ebitda, 1), "EBIT", round(ebit, 1), "PBT", round(pbt, 1), "NP", round(np_, 1),
              "EPS", round((np_ + d["minority_pl"][i]) / d["shares"][i], 2))
    print("Q4E", {k: round(v, 1) for k, v in Q4E.items()})
    print("2026E = 9M + Q4E: revenue", round(G9["rev"] + Q4E["rev"], 1), "EBIT", round(G9["ebit"] + Q4E["ebit"], 1), "EPS",
          round((G9["np_sh"] + Q4E["np_sh"]) / MARKET["shares"], 2))
    for k in ("bear", "base", "bull"):
        s_ = SOTP_ALL[k]
        print(k, "DCF", round(s_["ps"], 2), {p[0][:30]: round(p[2], 1) for p in s_["parts"]})
    print("EPS", [round(x, 2) for x in PNL["eps"]], "DPS", [round(x, 2) for x in PNL["dps"]], "NIBD", [round(x) for x in PNL["nibd"]])
    print("implied", IMPLIED, "Q4 bridge", {k: round(v, 1) for k, v in Q4_BRIDGE.items()})


# ---- research report blocks (deck_builder/build_report.py) --------------------------------------------------------
# Quarterly series [XLS, Q3-26, Q2-26, Q1-26, Q4-25 reports]. ebitdaal = EBITDA less right-of-use depreciation and lease interest; ebit_adj = EBIT less
# lease interest (the workbook's definitions: rent = depreciation + interest). Lease interest per quarter is not disclosed: a quarter of the year's
# (2025 134.5; 2026 EST 134) – marked EST in the exhibit. np = profit to owners of the parent; the quarters do not sum to the audited 2025 net profit
# (815.0 vs 808.6: the audit moved 6.6 of financial items, AR25 p135).
def _q(rev, ebitda, rou, ebit, lint, np_, eps, n, s):
    return dict(rev=rev, ebitda=ebitda, ebitdaal=ebitda - rou - lint, ebit=ebit, ebit_adj=ebit - lint, np=np_, eps=eps,
                stores=n[3] + s[3], lfl_n=n[4], lfl_s=s[4],
                seg={"Norway": dict(rev=n[0], cebitda=n[1], ebit=n[2]), "Sweden (ÖoB)": dict(rev=s[0], cebitda=s[1], ebit=s[2])})


_LI25, _LI26 = 134.5 / 4, 100.5 / 3
QUARTERS = dict(
    source="Europris ASA quarterly spreadsheet (29 Oct 2026) and interim reports Q4 2025-Q3 2026", date="29 Oct 2026", unit="NOKm",
    seg_ebitda_label="segment EBITDA (IFRS 16)", seg_volume_label="stores",
    kpis=[("Stores, group (year end of quarter)", "stores", "n"), ("Europris chain like-for-like", "lfl_n", "p"), ("ÖoB like-for-like (SEK)", "lfl_s", "p")],
    q4_residual=True,       # Q4 2026E = the full-year model less the reported Q1-Q3 (the same Q4 as the model and the text)
    preview_lines=[("Revenue", "rev", "n"), ("EBITDA reported", "ebitda", "n"), ("EBIT reported (IFRS 16)", "ebit", "n"), ("EBITDA after leases", "ebitdaal", "n"),
                   ("EBIT adj.", "ebit_adj", "n"), ("Net profit", "np", "n"), ("EPS (NOK)", "eps", "n2")],
    rows={
        "Q4 2024": _q(4377.7, 884.4, 219.4, 624.0, _LI25, 442.6, 2.72, (3223.2, 839.9, 665.3, 283, 0.0484), (1154.5, 44.5, -41.3, 93, -0.0156)),
        "Q1 2025": _q(2938.2, 223.8, 222.9, -37.0, _LI25, -80.3, -0.49, (2049.9, 254.1, 78.3, 285, -0.0090), (888.3, -30.3, -115.2, 93, -0.0710)),
        "Q2 2025": _q(3801.7, 689.4, 228.3, 422.5, _LI25, 276.0, 1.69, (2659.7, 634.6, 456.6, 287, 0.1183), (1141.9, 54.8, -34.1, 92, 0.0470)),
        "Q3 2025": _q(3528.1, 521.4, 226.3, 256.1, _LI25, 154.0, 0.94, (2507.8, 471.0, 292.9, 288, 0.1070), (1020.3, 50.4, -36.8, 92, 0.0040)),
        "Q4 2025": _q(4610.5, 944.7, 227.9, 677.3, _LI25, 463.8, 2.83, (3372.3, 826.5, 647.8, 289, 0.0345), (1238.2, 118.2, 29.5, 92, 0.0380)),
        "Q1 2026": _q(3299.7, 340.2, 231.9, 71.4, _LI26, 4.3, 0.03, (2331.6, 325.3, 145.2, 289, 0.1474), (968.1, 14.9, -73.8, 92, 0.0770)),
        "Q2 2026": _q(3694.0, 660.6, 228.5, 394.0, _LI26, 244.7, 1.50, (2662.1, 608.6, 427.5, 290, -0.0086), (1031.9, 52.0, -33.5, 92, -0.0330)),
        "Q3 2026": _q(3473.0, 510.4, 226.4, 244.2, _LI26, 129.1, 0.79, (2515.2, 475.7, 294.3, 290, -0.0013), (957.8, 34.7, -50.1, 92, 0.0210)),
    },
)
EVENTS = [  # date, event, source
    ("2027-01-27", "Q4 2026 report", "Europris financial calendar, NewsWeb 676049 (12 Jun 2026); Q3-26P p22"),
    ("2027-03-17", "Annual report 2026 (impairment test Sweden)", "NewsWeb 676049"),
    ("2027-04-15", "Q1 2027 report", "NewsWeb 676049"),
    ("2027-04-21", "Annual general meeting (dividend for 2026)", "NewsWeb 676049"),
    ("2027-07-09", "Half-year report 2027", "NewsWeb 676049"),
    ("2027-11-04", "Q3 2027 report", "NewsWeb 676049"),
]
HISTORY = [("2026-11-27", "BUY", 107, 84.60, "First build, before the committee review (not published)")]

SOTP = dict(order="a", labels={"a": "Norway – net openings (3 a year from 2027E)"})   # sotp_runs.py: the workbook rebuilt without and with the openings


# ---- what-if story runs (model_builder/whatif_europris.py writes these driver paths into Drivers, one run at a time)
SCN["oob_target"] = dict(SCN["base"], oob_target=True)                                    # Norway base, ÖoB at SEK 5bn / 5 % in 2029
SCN["oob_bear"] = dict(SCN["base"], **{k: SCN["bear"][k] for k in ("oob_closure", "oob_phase", "oob_under", "oob_uplift", "oob_gm_uplift", "oob_gm_fx")})
SCN["lfl_m1"] = dict(SCN["base"], lfl_shift=-0.01)
SCN["lfl_p1"] = dict(SCN["base"], lfl_shift=0.01)
SCN["gm_m05"] = dict(SCN["base"], gm_shift=-0.005)
SCN["gm_p05"] = dict(SCN["base"], gm_shift=0.005)
SCN["opex_p1"] = dict(SCN["base"], opex_mult=1.01)
WHATIF_STORY = {k: _wbkeys(_drv_full(k)) for k in ("bear", "bull", "oob_target", "oob_bear", "lfl_m1", "lfl_p1", "gm_m05", "gm_p05", "opex_p1")}
WHATIF_EXPECT = {k: round(_wb_value(v)[0], 2) for k, v in WHATIF_STORY.items()}          # the replica's values – the Excel runs must agree
FX_SHARE = 0.50     # EST: half of the cost of goods is bought in USD/EUR (the split is not disclosed; AR25 note 2 gives only balance-sheet sensitivities)
FX_PASS = 0.50      # EST: half of a currency move is passed on to prices within the year (price changes hit competitors similarly, AR25 p30)


# ---- review pass (27 Nov 2026): the WACC choices and the stock's own trading history, as rows for the valuation summary
def _wacc_case(rf=None, size=0.0, bu=None):
    w = WACC_INPUTS
    rf = w["rf"] if rf is None else rf
    bu = _wacc()[2] if bu is None else bu
    dv = w["target_dv"]
    bl = bu * (1 + (1 - TERMINAL["tax"]) * dv / (1 - dv))
    ke = rf + bl * w["erp"] + size
    return (1 - dv) * ke + dv * (rf + w["spread"]) * (1 - TERMINAL["tax"]), ke


_bu_yahoo8 = 0.744      # first build: median Blume-unlevered beta of eight peers on Yahoo betas (4 Nordic + 4 international)
_bu_own = (0.67 * OWN_BETA["5y monthly"][0] + 0.33) / (1 + (1 - TERMINAL["tax"]) * 0.10 / 0.90)
WACC_CASES = []
for _lab, _kw in (("Base: Nordic home-index beta, spot rf 4.165 %, no size premium", {}),
                  ("rf at its 3-month average (4.46 %)", dict(rf=RF_3M_AVG)),
                  ("Size premium 0.75 % (the Elkem case's practice)", dict(size=0.0075)),
                  ("rf 3-month average + size premium 0.75 %", dict(rf=RF_3M_AVG, size=0.0075)),
                  ("First build: eight peers on Yahoo betas (βu 0.744)", dict(bu=_bu_yahoo8)),
                  ("Europris's own beta (0.62, 5y monthly, Blume) – weak fit, R² 0.09", dict(bu=_bu_own))):
    _w, _k = _wacc_case(**_kw)
    WACC_CASES.append((_lab, _w, _k, value("base", wacc=_w)["ps"]))


def _hist_multiples():
    """Europris's own year-end multiples 2019-2025 on reported (weighted-average) EPS and EV/EBIT adj. (EV = price x year-end shares + NIBD ex leases + NCI;
    EBIT adj. = EBIT less lease interest), and what the medians give on 2027E."""
    import statistics
    H = HIST
    rows = []
    for i, y in enumerate(YEARS):
        rev = H["revA"][i] + H["revB"][i] + H["revC"][i]
        ebit = rev + H["cogs"][i] + H["pers"][i] + H["oth"][i] + H["da"][i] + H["rou_dep"][i]
        ebit_adj = ebit + H["lease_int"][i]
        ev = H["price"][i] * SHARES_YE[i] + H["debt_nc"][i] + H["debt_c"][i] - H["cash"][i] + H["minority_bs"][i]
        rows.append((y, H["price"][i], EPS_REPORTED[i], H["price"][i] / EPS_REPORTED[i], ev, ebit_adj, ev / ebit_adj))
    pe_med = statistics.median(r[3] for r in rows)
    ev_med = statistics.median(r[6] for r in rows)
    nd = (MARKET["debt_q"] - MARKET["cash_q"]) + MARKET["minority_q"] - MARKET["other_adj"]
    v_pe = pe_med * PNL["eps"][1]
    v_ev = (ev_med * _B["ebit_adj"][1] - nd) / MARKET_SHARES
    return dict(rows=rows, pe_med=pe_med, ev_med=ev_med, v_pe=v_pe, v_ev=v_ev, nd=nd)


HIST_MULT = _hist_multiples()
# The 30 Sep 'Provisions' line (203.5) – two readings of the same number for the Q4 bridge (review F5): as the interim tax accrual (our base: a current
# liability that stays in NWC, release 268) or as deferred tax (non-cash, outside NWC: release 432, +NOK 1.0 a share).
PROV_ALT_PS = TAX_ACCRUAL_Q3 / MARKET_SHARES


def _implied_wacc(price=84.60):
    lo, hi = 0.06, 0.14
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if value("base", wacc=mid)["ps"] < price else (mid, hi)
    return (lo + hi) / 2


IMPLIED_WACC = _implied_wacc()
