"""Elkem ASA – narrative for the research report (second edition, 27 November 2026; first edition 3 November 2026). Numbers on the
pages come from the Excel model; the facts below are from Elkem's Q3 2026 report and presentation, the Capital Markets Update 2026, the
Q2 2026 report, the 2025 annual report, the February 2026 transaction deck, NewsWeb, Norges Bank, Nord Pool (via hvakosterstrommen.no),
Ferroglobe's 6-K, Miljødirektoratet, the Federal Register and the open sector sources listed in examples/ELKEM/data/KILDER.md. Only the
`report` key is used by build_report.py; keys are read with deck_case.ct(key, default). Model figures quoted in the text are from the
second-edition workbook (examples/ELKEM/Elkem_ASA_DCF_Model.xlsx, 29 Nov 2026)."""

Q3 = "Elkem ASA Q3 2026 report, 29 Oct 2026"
Q3D = "29 Oct 2026"
CMU = "Elkem Capital Markets Update, 29 Oct 2026"
PRES = "Elkem Q3 2026 presentation, 29 Oct 2026"
DEAL = "Elkem transaction presentation 'Strategic divestment for profitable growth', 13 Feb 2026"
MD = "29 Nov 2026"

CT = dict(
    cover_title="Elkem – a smaller company at the bottom of its cycle",
    cover_dates="Share price of 27.11.26 (close); second edition after the review of the first (03.11.26)",
    mgmt=[("DT", "CEO – Dag Teigland", "Since 3 Aug 2026; ex-Elkem 1998-2002, ex-CEO Tinfos and Holta Invest"),
          ("MV", "CFO – Morten Viga", "CFO since 2006, joined Elkem 2001"),
          ("LS", "SVP Elkem Silicon – Luiz Simão", "Division head since the March 2026 reorganisation")],
    risks=[("Silicon price", "±10 % on the Silicon price from 2027 moves the DCF by about ±NOK 23 a share (what-if runs).", 3, 3),
           ("CO2 compensation after 2030", "NOK 0.73bn a year in 2025; 0 % / 100 % after 2030 gives a DCF of NOK 19 / 33.", 3, 3),
           ("Power and coal", "+10 % on the full 3.5 TWh at the November NO3 level is ~NOK 0.47bn a year (DCF NOK 11).", 2, 3),
           ("Asset sales", "Iceland and Roussillon at book add NOK 3.5 a share to our haircut values; at zero they take away 5.9.", 2, 2),
           ("Trade policy", "A higher EU duty (review due Sep-Dec 2027) is the bull case; US AD 2.47 % + CVD 17.27 % on Norwegian silicon.", 2, 2)],
    skip_guide=True,
)

CT["report"] = dict(
    kind="Second edition – the first edition rebuilt after review (nine months reported, per-tonne costs, the balance sheet after the redemption)",
    title="Rebuilt on nine reported months and costs per tonne: the price already pays for the recovery – SELL",
    memo=[
        ("What changed since 3 November", "The first edition's 2026 did not match the nine months already reported, its balance sheet still held Silicones and "
         "its scenarios moved costs with revenue. Rebuilt – 2026E = 9M reported + a Q4 at the company's 'stable' guidance (EBITDA NOK 555m), raw materials "
         "and energy per tonne, the CO2 compensation as its own line – the DCF falls from NOK 47.0 to 25.8 (bridge on the valuation page)."),
        ("What the price pays for", "At NOK 31.32 the share prices a final-year EBIT adj. margin of 9.5 % against our 8.3 %, or a WACC of 7.6 % against our 8.5 %. "
         "Our base case already lets Silicon prices return to their 2025 level by 2029 and the EBITDA margin to 17 % by 2030."),
        ("The two calls that decide it", "The Silicon price (±10 % = ±NOK 23 a share) and the Norwegian CO2 compensation after 2030 (NOK 0.73bn a year in 2025, "
         "28 % of EBITDA): we assume half of it from 2031 (EST). At 100 % the DCF is NOK 33 and the rating HOLD; at 0 % it is NOK 19."),
        ("Valuation", "100 % DCF with the non-operating items shown one by one; peers are a cross-check (trough multiples). Target NOK 28, expected total return "
         "−11 % against a cost of equity of 10.1 %: SELL by the house rule. Bear NOK 5.7 / base 25.8 / bull 50.7 today (30 / 45 / 25 %)."),
    ],
    case_lead="The thesis in one sentence: once the nine reported months, the cost per tonne and the after-tax, after-haircut value of the balance sheet are "
              "put in, the market already pays for a Silicon recovery and for most of the CO2 compensation after 2030 – the upside needs a higher EU duty.",
    thesis=["**The 2026 starting point is lower than it looked:** 9M 2026 EBITDA NOK 1 393m plus a 'stable' Q4 (our NOK 555m) is 1.95bn (13.4 %); 448 of "
            "the nine-month EBITDA was realised hedge results and 2025's 2.57bn contained NOK 730m of CO2 compensation (28 %) [Q3-26; AR-25 note 9; review 2].",
            "**Price drops through, and so does cost:** with raw materials and energy per tonne, ±10 % on the Silicon price from 2027 moves the DCF from NOK 25.8 "
            "to 2.7 / 48.7; unit costs +1pp a year take it to 11.8. The base needs Silicon back at its 2025 nominal price by 2029 just to reach a 17 % EBITDA margin.",
            "**The specialty core is real, Silicon is the bet:** Foundry Alloys and Carbon earned a pre-tax ROCE of 20 % and 29 % over the last twelve months "
            "while Silicon was at −2 % [CMU-26]; at 8x and 7x LTM EBITDA (EST) they are worth ~NOK 12bn – the market's whole operating EV is ~16bn.",
            "**The balance sheet is worth NOK 8.5 a share, not 13:** held for sale at a haircut (2.15bn), allowances after tax (0.94bn), minorities at their profit "
            "share (0.81bn); 5.5bn cash and ~4.5bn undrawn against 1.9bn of current interest-bearing debt [Q3-26 note 1, 6, 9]."],
    risks_down=["Chinese overcapacity (GFEX Si2707 8 335 CNY/t on 27 Nov, 19 % below our implied 2027 price) keeps EU prices flat and the review ends without a higher duty.",
                "Power and coal: NO3 averaged 133 øre/kWh on 1-26 Nov 2026 (94 in Q3); the unhedged ~15 % and coal/coke are exposed now, the contracts from 2031.",
                "The CO2 compensation is not extended after 2030 (DCF NOK 19 at 0 %), or the 1 Oct 2026 amendment's new claimants dilute it before.",
                "Leverage 3.3x against covenants of 4.75x to Q1 2027 and 4.25x after: LTM EBITDA below ~NOK 1.52bn breaches from Q2 2027."],
    risks_up=["A higher EU duty on Chinese silicon (review 1 Sep 2026, conclusion by 1 Dec 2027) with retroactive effect from the 27 Oct 2026 registration – the bull case (NOK 50.7).",
              "The CO2 compensation continues at today's level after 2030 (DCF NOK 32.7, HOLD) – a political decision we cannot date.",
              "A weaker krone (EUR/NOK 10.72 on 26 Nov): NOK 5 % weaker from 2027 is worth ~NOK 9 a share.",
              "Iceland or Roussillon sold at book (+NOK 3.5 a share against our haircut), or allowance sales sheltered by tax losses (+0.7)."],
    description=["Elkem ASA is a Norwegian producer of silicon, ferrosilicon and microsilica (Elkem Silicon), foundry alloys for cast iron (Elkem Foundry Alloys) and "
                 "carbon electrode materials (Elkem Carbon): 19 division production sites at 17 locations on the continuing perimeter (Silicon 6 incl. two quartz "
                 "mines, Foundry Alloys 7, Carbon 6), plus Iceland and Roussillon held for sale, and ~2 275 employees in the divisions [CMU-26 slides 23-24, 34-35, 44-45].",
                 "Revenue 2025 on the new perimeter NOK 15.0bn: external sales Silicon 60 %, Foundry Alloys 18 %, Carbon 20 %, other 3 %; EBITDA NOK 2.6bn (17 %), "
                 "of which NOK 0.73bn CO2 compensation [Q3-26 note 2; AR-25 note 9]. Bluestar has held no shares since 30 Apr 2026.",
                 "The model is a segment build: sales volume × realised price per division; raw materials and energy are a cost per tonne per division (the 2025 "
                 "total split by divisional operating expenses, EST) that grows with input inflation; the CO2 compensation is a separate driver row."],
    revenue_by_category=dict(year="2025A", rows=[("Sale of goods", 14257), ("Other revenue (power, services)", 590), ("Other operating income", 99), ("Equity-accounted investments", 21)],
                             source=Q3 + ", note 2 (restated FY2025)", date=Q3D),
    targets=[("EBITDA margin", "> 20 % average over the cycle, assuming market normalisation for Silicon (LTM Q3 2026: 13 %)", CMU + ", slide 56-57"),
             ("Leverage", "< 2.5x NIBD / EBITDA at all times; investment-grade profile (3.3x at 30 Sep 2026)", CMU + ", slide 56, 59"),
             ("Reinvestments", "~100 % of D&A in the CMU; '80-90 % of D&A' in the Q3 report (61 % in nine months of 2026)", CMU + ", slide 58; Q3 2026 report p6"),
             ("Dividend", "30-50 % of EPS; none for 2025", CMU + ", slide 60; AGM 30 Apr 2026"),
             ("Cost programme", "NOK 600m a year from Q3 2026, ~400 FTEs; working capital −NOK 1.0bn (841 done by June)", "Elkem release 11 Mar 2026; Q2 2026 report p4")],
    management=[("DT", "CEO – Dag Teigland", "Since 3 Aug 2026; ex-Elkem 1998-2002, ex-CEO Tinfos and Holta Invest; bought 30 000 shares at NOK 31.46 on 30 Oct 2026"),
                ("MV", "CFO – Morten Viga", "CFO since 2006, joined Elkem 2001"),
                ("HA", "Chair – Helge Aasen", "CEO 2009-2019 and 2021-Aug 2026; elected chair 30 Apr 2026")],
    owners=dict(rows=[("Folketrygdfondet", 0.0879), ("Must Invest AS", 0.0681), ("J.P. Morgan SE (nominee)", 0.0562), ("Pareto Aksje Norge", 0.0553), ("ODIN Norge", 0.0414),
                      ("Citibank N.A. (nominee)", 0.0385), ("MH Capital AS", 0.0298), ("SpareBank 1 Norge Verdi", 0.0205), ("DNB AM Norske Aksjer", 0.0193), ("Elkem ASA (treasury)", 0.0142)],
                source="elkem.com, largest shareholders (undated list; reconciles to the 367 769 508 shares registered 8 Jun 2026). Bluestar: 0 since 30 Apr 2026; free float ~98 % (EST)",
                date="read 3 Nov 2026"),
    swot=dict(strengths=["Lowest cash cost among Western silicon producers at Salten and Thamshavn (CRU cost curve, CMU-26 slide 26)",
                         "Global #1 positions in foundry alloys and Søderberg electrode paste: ROCE 20 % and 29 % at the trough (LTM)",
                         "Long-term hydropower contracts, 85 % short/medium-term hedging ratio (CMU-26 slide 12)"],
              weaknesses=["Silicon (55 % of revenue) earns index prices set by Chinese overcapacity; ROCE −2 % LTM",
                          "28 % of 2025 EBITDA was CO2 compensation; a third of 9M 2026 EBITDA was realised hedges",
                          "Leverage 3.3x, BBB− negative outlook; one year of comparable history"],
              opportunities=["EU trade defence: silicon duty review (Sep-Dec 2027), ferrosilicon duties renewed, safeguards",
                             "Sale of Iceland and Roussillon; 1.3m EU ETS allowances to sell (NOK ~0.9bn after tax)",
                             "Foundry Alloys growth in India and bolt-on M&A where returns exceed the cost of capital"],
              threats=["The CO2 compensation after 2030 and the power repricing when the '30-øringen' ends (31 Dec 2030)",
                       "The 2026 Middle East energy shock: Ferroglobe lost ~USD 19m of Q3 EBITDA to energy (6-K 3 Nov 2026)",
                       "US AD/CVD duties on Norwegian silicon (2.47 % + 17.27 %)"]),
    quarter_lead="The Q4 2026 report is due on 11 February 2027. Our quarter is the full-year model less the nine reported months – one number in the preview, "
                 "the model and the text: EBITDA NOK 555m against 554 in Q3, built from the company's 'stable' guidance, Silicon prices that 'continued to rise', "
                 "seasonally lower Foundry Alloys, a 'modest improvement' in Carbon, the ≥10 % EU ferrosilicon price increase of 10 November (NewsWeb 686097) and the "
                 "November power prices on the unhedged share. Two analysts on Yahoo expect revenue of NOK 3 613m and EPS of NOK 0.44 (basis not stated).",
    since_last=[
        ("2026E", "Net profit NOK 306m, EPS 0.78; Q4 EBITDA 407 (seasonality split)", "9M profit from continuing operations already 645, incl. FX gains of 664 [Q3-26 p9]",
         "broken"),
        ("Balance sheet", "Equity 26.0bn in 2026E (BVPS 71.6)", "Equity 12 982 at 30 Sep 2026 after the 11 826 capital decrease [Q3-26 p11, p13]", "broken"),
        ("Scenarios", "Bear 3.6 / bull 87.4 from ±pp on all divisions, costs in % of revenue", "Rebuilt as division price paths with costs per tonne", "broken"),
        ("Silicon price", "+10 % in 2027", "EU 5-5-3 EUR 1 700-1 770 in Sep (from 1 475-1 600 in Jun); FeSi +10 % from 10 Nov; GFEX Si2707 −2.3 % to 8 335", "weaker"),
        ("Power", "'The hedges hold until 2030'", "NO3 133 øre/kWh on 1-26 Nov (Q1 2026: 105); Ferroglobe −USD 19m from energy in Q3", "weaker"),
        ("CO2 compensation", "NOK 0.7bn a year, implicitly forever", "Scheme to 2030; 1 Oct 2026 amendment: intensity 0.80, 20 new sectors, cap unchanged [Miljødirektoratet]", "watch"),
        ("Non-operating items", "NOK 13.4 a share at book and pre-tax", "No sale announced to 27 Nov; Iceland's value falls 1.4bn on −5 % price [Q3-26 note 9]", "weaker"),
        ("Rating", "BUY, target NOK 48 at 30.92", "SELL, target NOK 28 at 31.32 (this edition)", "broken"),
    ],
    since_last_source="First edition (3 Nov 2026); review of 27 Nov 2026; Elkem Q3 2026 report; NewsWeb; Nord Pool; Fastmarkets",
    deep_dives=[
        dict(title="Power and CO2: the contracts cover power to 2030 – coal, the unhedged share and the compensation do not",
             question="Energy is the largest cost a smelter cannot pass on, and the CO2 compensation was 28 % of 2025 EBITDA. What is exposed now, and what after 2030?",
             text=["Elkem uses about 3.5 TWh a year [AR-25]. NO3 (Thamshavn, Rana) averaged 25 øre/kWh in 2025, 105 in Q1 2026 and 94 in Q3 2026, and 133 øre on "
                   "1-26 November 2026, with 297 øre on 26 November alone; NO4 (Salten) 40 øre in November [NVE; Nord Pool via hvakosterstrommen.no]. The company "
                   "states an 85 % short/medium-term hedging ratio and long-term contracts – the '30-øringen' to end-2030, Axpo 2027-2035, NTE for Salten "
                   "2028-2037, Statkraft for Bjølvefossen 2031-2037 [CMU-26 slide 12]. The 2026 energy shock that followed the Middle East conflict is visible "
                   "at the peers: Ferroglobe lost ~USD 19m of Q3 EBITDA to energy and is closing five plants [Ferroglobe 6-K, 3 Nov 2026]; Elkem raised EU "
                   "ferrosilicon prices by at least 10 % citing 'coal and energy prices' [NewsWeb 686097]. The model therefore carries +3 % unit-cost inflation "
                   "in 2027 (first edition +2 %) and a +4 % step in 2031 (EST) when the contracts roll; neither is passed on in the price.",
                   "CO2 compensation was NOK 730m in 2025 (593 in 2024, 549 in 2023), credited to raw materials and energy [AR-25 note 9, p203]. The scheme runs "
                   "2021-2030 under the EU ETS state-aid guidelines; its cap binds (the 2024 payout was cut 43 %), and the amendment of 1 Oct 2026 raised the aid "
                   "intensity from 0.75 to 0.80 but added 20 sectors under an unchanged cap [Miljødirektoratet, 1 Oct 2026]. No legal basis after 2030 was found. "
                   "The model holds 730 flat to 2030 and assumes 50 % from 2031 and in the terminal value (EST, a 'we do not know' prior): the DCF is NOK 18.8 at "
                   "0 % and 32.7 at 100 % (what-if runs) – the single assumption that moves the rating most (SELL to HOLD)."],
             exhibits=[dict(kind="line", title="Day-ahead power price, øre/kWh – NVE quarterly averages and Nord Pool day-ahead since Q3 2026",
                            x=["Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26", "Oct 26", "1-26 Nov"],
                            series=[("NO3 (Thamshavn, Rana)", [27, 14.0, 10.8, 47, 105, 81, 93.7, 97.8, 133.4]), ("NO4 (Salten)", [8, 4.9, 3.5, 24.1, 65, 27, 23.1, 24.5, 40.4])],
                            source="NVE Kraftsituasjonen Q1 2025-Q2 2026; Nord Pool day-ahead via hvakosterstrommen.no (unweighted daily means, case calculation) from Q3 2026",
                            date="26 Nov 2026", note="Two sources: NVE area averages to Q2 2026, Nord Pool day-ahead (excl. VAT) after; Q3 2026 NO2 133 and NO5 123, Nov NO2 223, NO5 212."),
                       dict(kind="table", title="±10 % power price – EBITDA effect with disclosed quantities (NOKm a year, EST)", headers=["Price level", "±10 % (NOK/MWh)", "Unhedged 15 %", "Full 3.5 TWh"],
                            rows=[["NO3 2025 (25 øre)", "±25", "±13", "±88"], ["NO3 Q3 2026 (94 øre)", "±94", "±49", "±328"], ["NO3 1-26 Nov 2026 (133 øre)", "±133", "±70", "±467"]],
                            source="Case arithmetic on Elkem's 3.5 TWh (AR-25), the 85 % hedging ratio (CMU-26 slide 12) and the prices in the chart", date=MD, left=(0,)),
                       dict(kind="bar", title="CO2 compensation (NOKm): reported, and the model (base; what-ifs at 0 % and 100 % after 2030)", x=["2023", "2024", "2025", "2026-30E", "2031E+"],
                            series=[("CO2 compensation", [549, 593, 730, 730, 365])], legend=False,
                            source="Elkem integrated annual report 2025, note 9 p203 (2023 from the 2024 report); case model (Drivers | grant)", date="19 Mar 2026",
                            note="2025: 28 % of EBITDA and 4.9 % of revenue. Grants receivable 774 (31 Dec 2025) and 490 (30 Sep 2026) [Q3-26 p28]."),
                       dict(kind="table", title="The CO2 regime – what changed in 2026", headers=["Item", "Status", "Source"],
                            rows=[["Norwegian CO2 compensation", "2021-2030; cap ~NOK 7bn a year (price-adjusted), 40 % to climate measures by 2034; 2024 payout cut 43 %; 2027 budget proposal NOK 7.52bn (search snippet, not opened)", "Miljødirektoratet; Prop. 1 S (2026-2027)"],
                                  ["Amendment 1 Oct 2026", "Aid intensity 0.75 → 0.80; 20 new sectors at 0.75; emission factor 0.36 for 2026-30; cap unchanged", "Miljødirektoratet, 1 Oct 2026"],
                                  ["EU ETS free allocation", "1.3m extra allowances for 2021-25 (Sep 2026); 2026-30 in line with EU producers", "Q3-26 p4, note 1"],
                                  ["Surplus allowances", "~1.3m at zero book value; fair value NOK 1 200m; sales booked as revenue (taxable): NOK 936m after 22 %", "Q3-26 note 1; case"],
                                  ["EUA price", "~EUR 90/t in November 2026 (secondary sources)", "gmk.center; carbon-pulse (headlines)"]],
                            source="As stated per row", date=MD, left=(0, 1, 2), wrap=True, wide=True)],
             into_model=[("Unit-cost inflation 2027E / 2028-30E / 2031E", "+3.0 % / +2.5 % / +4.0 % (EST; power and coal, then the contract roll)", "Drivers | ucost"),
                         ("CO2 compensation", "730 a year to 2030, 365 from 2031 and in the terminal value (EST)", "Drivers | grant"),
                         ("EU ETS allowances", "NOK 936m after tax as a non-operating asset", "Inputs | other_adj")]),
        dict(title="The silicon cycle and China: the base needs Silicon back at its 2025 price by 2029",
             question="Silicon is 55 % of revenue and earned a 2 % EBITDA margin in nine months of 2026. Where is the price, and what can EU trade policy change?",
             text=["Chinese spot (East China 553#) was 9 300-9 400 CNY/t on 26 Oct 2026 against ~13 650 in June 2023; the GFEX Si2707 contract was 8 335 CNY/t on "
                   "27 Nov (8 530 on 3 Nov) [review 3, Sina/metal.com; not re-read]. In Europe the price has decoupled once already: Fastmarkets' 5-5-3 "
                   "Rotterdam assessment was EUR 1 700-1 770/t on 18 Sep 2026 against 1 475-1 600 in June (Argus, as quoted) [Fastmarkets, 22 Sep 2026]. "
                   "Ferroglobe's realised silicon price was USD 2 669/t in Q3 2026 (+3.0 % q/q) and its silicon-based alloys USD 1 973/t (−0.7 %) [6-K, 3 Nov 2026]. "
                   "Elkem calls Q3 'modestly up' and says prices 'continued to rise in the fourth quarter' [Q3-26 p8].",
                   "The base case therefore re-anchors the first edition's +10 % on Elkem's realised prices: +6 % in 2027 – mostly the Q4 exit rate carried over, less "
                   "a krone still stronger than its 2026 average – then +5 % and +4 %, which brings the nominal Silicon price back to its 2025 level in 2029 (a real "
                   "decline of ~8 %), then cost inflation. Applied to the 2026 average Chinese spot the 2027 price is 19 % above the GFEX curve; we keep the gap because "
                   "the model price is an EU price behind a 16.8 % duty under review with registration since 27 Oct 2026, and because the bear case (prices held at "
                   "the trough) and the 'Silicon price −10 %' run (DCF NOK 2.7) show what closing it costs. Volume falls 8 % in 2027: the 2026 volume of 233 kt "
                   "included a stock sell-down and one Rana furnace is out for 3-4 months."],
             exhibits=[dict(kind="line", title="Chinese silicon metal spot price, 441#/553# (CNY/t incl. VAT, dated points)", x=["Jun 23", "Aug 24", "Dec 24", "Mar 25", "Jul 25", "Sep 25", "Jan 26", "Mar 26", "Jul 26", "Oct 26"],
                            series=[("China spot", [13650, 12020, 11750, 10980, 10100, 9390, 9620, 9200, 9330, 9350])],
                            source="SunSirs (2023-2026 price notes), SMM (Mar 2026), Mysteel (8 and 26 Oct 2026) – see KILDER.md 9a", date="26 Oct 2026",
                            note="Points, not a series; Fastmarkets/CRU/Argus indices are not available. GFEX Si2707 8 335 CNY/t on 27 Nov 2026 (review 3)."),
                       dict(kind="bar", title="Ferroglobe realised silicon metal price (USD/t) – the only free Western series", x=["2021", "2022", "2023", "2024", "2025", "Q2 26", "Q3 26"],
                            series=[("Silicon metal ASP", [2511, 5332, 3715, 3262, 2924, 2592, 2669])], legend=False,
                            source="Ferroglobe SEC 6-K filings (22 Feb 2023, 21 Feb 2024, 4 Aug 2026, 3 Nov 2026)", date="3 Nov 2026"),
                       dict(kind="table", title="Silicon price path – first edition, second edition and the evidence", headers=["", "2027E", "2028E", "2029E", "Index 2029 vs 2025", "Evidence"],
                            rows=[["First edition", "+10 %", "+5 %", "+2 %", "1.01", "'EU prices rising since Q3'"],
                                  ["Second edition – base", "+6 %", "+5 %", "+4 %", "1.00", "EU 5-5-3 +12 % Jun-Sep; FeSi +10 % 10 Nov; NOK 10.72/EUR"],
                                  ["Bear (no duty)", "+3 %", "+2.5 %", "+2.5 %", "0.93", "trough held in real terms"],
                                  ["Bull (higher duty)", "+12 %", "+10 %", "+2.5 %", "1.10", "review concludes Sep-Dec 2027"],
                                  ["GFEX Si2707 vs front", "−1.3 %", "–", "–", "–", "8 335 vs 8 445 CNY/t (27 Nov)"]],
                            source="Case model (Drivers A and G); Fastmarkets 22 Sep 2026; NewsWeb 686097; review 3 for GFEX", date=MD, left=(0, 5), wrap=True, wide=True),
                       dict(kind="table", title="EU and US trade measures on Elkem's products", headers=["Measure", "Level", "Status", "Source"],
                            rows=[["EU anti-dumping, silicon from China", "16.8 % (Reg. 2022/1394)", "Interim review opened 1 Sep 2026; imports registered from 27 Oct 2026 (Reg. 2026/2346); conclusion within 12-15 months", "Q3-26 p4; Fastmarkets 22 Sep 2026"],
                                  ["EU anti-dumping, ferrosilicon", "China 15.6-31.2 %, Russia 22.7 %", "Renewed five years (Reg. 2026/1794, 27 Jul 2026)", "Q3-26 p4"],
                                  ["EU safeguard, ferroalloys", "Country quotas", "Reg. 2025/2351, 19 Nov 2025-17 Nov 2028; year 2 from 18 Nov 2026; silicon metal excluded; 'less positive impact than expected'", "Q3-26 note 9; review 3"],
                                  ["US AD/CVD, silicon from Norway", "AD 2.47 %, CVD 17.27 % (Elkem)", "AD order 91 FR 54306, CVD order 91 FR 54305 (21 Aug 2026)", "Federal Register 21 Aug 2026"],
                                  ["EU CBAM", "Not on ferrosilicon, silicon metal or FeSiMn", "Norway/Iceland are in the EU ETS: no direct protection for Elkem's products", "Reg. 2023/956 Annex I (review 3)"]],
                            source="As stated per row", date=MD, left=(0, 1, 2, 3), wrap=True, wide=True)],
             into_model=[("Silicon price/mix 2026E", "−13.4 % (9M + Q4E: 9 111 on 233 kt against 9 348 on 207 kt)", "Drivers | priceA"),
                         ("Silicon price/mix 2027E-2029E", "+6 % / +5 % / +4 %, then 2.5 %", "Drivers | priceA"),
                         ("Silicon volume 2027E / 2028E", "−8 % (stock sold, Rana outage) / +5 %", "Drivers | volA"),
                         ("Bear / bull", "division paths: flat in real terms with curtailment / higher duty", "Drivers | G")]),
        dict(title="Foundry Alloys and Carbon: the specialty core that earns its cost of capital",
             question="The two divisions are 45 % of revenue and earned three quarters of 9M 2026 EBITDA. How stable are they, and what does the model assume?",
             text=["Foundry Alloys sells inoculants and nodularisers to more than 1 300 iron foundries on the value created for each customer [CMU-26 slide 36]; its margin "
                   "was 19.5-22.3 % in the four quarters on the new basis and ROCE 18-20 %. The model gives it 2 % volume (India 7-8 %, mature markets 0-2 %) and price "
                   "growth equal to cost inflation (2.5 %), i.e. the margin held, not expanded.",
                   "Carbon's electrode and ramming paste follow furnace activity at ferroalloy, silicon and aluminium producers; the margin went from 31 % (2022-24) to 23 % "
                   "and quarterly EBITDA from 261 (Q1 2025) to 164 (Q1 2026) and 183 (Q3 2026) [Q3-26 p8]. The model has +3 %/+2 % volume and +3 %/+2.5 % price in "
                   "2027-28 – a 'modest improvement' – not a return to 31 %. At 8x and 7x LTM EBITDA (EST) the two are worth ~NOK 12bn (valuation page)."],
             exhibits=[dict(kind="line", title="Carbon: quarterly EBITDA (NOKm) on the current perimeter", x=["Q1 25", "Q2 25", "Q3 25", "Q4 25", "Q1 26", "Q2 26", "Q3 26"],
                            series=[("Carbon EBITDA", [261, 242, 231, 174, 164, 172, 183])], source=Q3 + "; Q2 2026 report (Q1 and Q4 derived)", date=Q3D),
                       dict(kind="bar", title="EBITDA margin by division, 2021-LTM Q3 2026", x=["2021", "2022", "2023", "2024", "2025", "LTM"],
                            series=[("Foundry Alloys", [0.18, 0.38, 0.26, 0.22, 0.21, 0.22]), ("Carbon", [0.23, 0.31, 0.31, 0.31, 0.28, 0.23]), ("Silicon", [0.23, 0.38, 0.13, 0.16, 0.09, 0.04])],
                            unit="%", source=CMU + ", slides 29, 39, 49", date=Q3D),
                       dict(kind="table", title="The three divisions after the restructuring", headers=["Division", "Revenue 2025 (total / external)", "EBITDA 2025 (margin)", "ROCE 2025 / LTM", "Sites / capacity", "Share of 9M 2026 EBITDA"],
                            rows=[["Silicon", "9 452 / 8 945", "873 (9 %)", "6 % / −2 %", "6 sites incl. 2 quartz mines; 245 kt Si + FeSi", "12 %"],
                                  ["Foundry Alloys", "4 181 / 2 642", "862 (21 %)", "18 % / 20 %", "7 plants, 190 kt, >1 300 customers", "50 %"],
                                  ["Carbon", "3 272 / 2 976", "908 (28 %)", "43 % / 29 %", "6 plants, 500 kt", "37 %"]],
                            source=Q3 + ", note 2; " + CMU + ", slides 23-49", date=Q3D, left=(0, 4), wide=True)],
             into_model=[("Foundry Alloys volume / price", "+2 % / +2.5 % a year", "Drivers | volB, priceB"),
                         ("Carbon volume / price 2027E-2028E", "+3 % and +2 % / +3 % and +2.5 %", "Drivers | volC, priceC"),
                         ("Raw materials and energy per tonne (2025)", "Silicon 20.9k, Foundry Alloys 12.7k, Carbon 4.6k NOK/t (EST split)", "Inputs 7 | cogs_split")]),
        dict(title="Returns, earnings quality and the balance sheet",
             question="What does the company earn on its capital, how good are the earnings, and what can the balance sheet carry?",
             text=["Return = NOPAT margin × capital turnover. Turnover is 1.0-1.3x everywhere, so return is all margin. The group earned ROIC 9.0 % in 2025 "
                   "(economic profit ~+NOK 0.07bn at our 8.5 % WACC) and 5.5 % over the last twelve months (−0.4bn); Silicon, about 55 % of capital "
                   "employed, lost ~0.65bn of economic profit while Foundry Alloys and Carbon created ~0.47bn [Q3-26 note 2, p28; CMU-26; review 2].",
                   "Earnings quality: a third of 9M 2026 EBITDA (448 of 1 393) was realised hedge results, mainly power contracts struck below a spot market that "
                   "reached 105 øre in Q1; other operating income was 219 (143 in Silicon in Q2, unexplained); the restructuring cost of the programme (120) sits "
                   "below EBITDA and the saving above it. The working-capital release is mostly done: the cash conversion cycle fell from 194 to 143 days and the "
                   "company-definition working capital to 27.7 % of revenue against a historic 23 % – ~NOK 0.7bn left, of which the model takes half.",
                   "Covenants (NIBD incl. leases / LTM EBITDA, continuing operations): 3.3x against 4.75x to Q1 2027 and 4.25x after – breached below LTM EBITDA of "
                   "1 360 / 1 520, i.e. a 30 % / 22 % fall. Our 2026E/2027E leverage is 3.2x / 2.8x; the <2.5x target needs EBITDA of ~2.6bn at today's net debt "
                   "– or the held-for-sale proceeds. Sequencing that respects '<2.5x at all times': sell Iceland and Roussillon, repay to below 2.5x, then distribute "
                   "the surplus and the allowance cash. The current interest-bearing debt is NOK 1.9bn (bonds 0.5bn, 'other than bank' 1.3bn), not 0.9bn."],
             exhibits=[dict(kind="table", title="ROIC = NOPAT margin × capital turnover, and economic profit (NOKm)", headers=["Period", "Revenue", "EBIT (APM)", "NOPAT margin", "Avg CE", "Turnover", "ROIC", "EP @ 8.5 %"],
                            rows=[["Group FY2025", "14 966", "1 685", "8.4 %", "14 042", "1.07x", "9.0 %", "+70"], ["Group LTM Q3 26", "14 554", "1 016", "5.2 %", "13 862", "1.05x", "5.5 %", "−415"],
                                  ["Silicon LTM", "9 108", "−136", "−1.1 %", "~6 800", "1.34x", "−1.5 %", "−680"], ["Foundry Alloys LTM", "4 175", "673", "12.1 %", "~3 400", "1.23x", "14.8 %", "+216"],
                                  ["Carbon LTM", "2 980", "516", "13.0 %", "~1 800", "1.66x", "21.5 %", "+234"]],
                            source="Q3-26 p3, p9, p28, note 2 (EBIT; CE 15 259 / 14 684 / 12 464); division CE implied from CMU-26 ROCE (EBIT / ROCE, ±10 %); NOPAT = EBIT × 0.75; review 2",
                            date=Q3D, left=(0,), wide=True,
                            note="FY2025 average CE implied from the reported 12 % ROCE; LTM = FY2025 − 9M 2025 + 9M 2026. EP = (ROIC − WACC 8.5 %) × average CE (case)."),
                       dict(kind="table", title="Earnings quality – what sits inside EBITDA (NOKm)", headers=["Item", "FY2025", "9M 2026", "Source"],
                            rows=[["EBITDA (APM)", "2 566", "1 393", "Q3-26 p3"], ["Realised hedge effects inside EBITDA", "186 (7 %)", "448 (32 %)", "note 7, APM (review 2)"],
                                  ["CO2 compensation (in raw materials)", "730 (28 %)", "n.a. (receivable 490)", "AR-25 note 9; Q3-26 p28"],
                                  ["Other operating income", "99", "219", "Q3-26 p9"], ["Restructuring, excluded", "(18)", "(120)", "note 4"]],
                            source="Elkem Q3 2026 report; AR-25; review 2 for the hedge split", date=Q3D, left=(0, 3)),
                       dict(kind="table", title="Working capital and cash conversion (company definition)", headers=["", "31 Dec 2025", "30 Sep 2026"],
                            rows=[["Working capital (NOKm)", "5 194", "4 030"], ["WC / revenue (FY / LTM)", "34.7 %", "27.7 %"], ["DIO / DSO / DPO (days)", "216 / 38 / 61", "156 / 41 / 54"],
                                  ["Cash conversion cycle", "194 days", "143 days"], ["Gap to the historic 23 %", "1.7bn", "0.7bn"]],
                            source="Q3-26 p28 (WC 5 194 / 4 030; inventories, AR, AP); days = balance / (raw materials and energy + other opex) or revenue × 365 (case)", date=Q3D, left=(0,)),
                       dict(kind="table", title="Covenant headroom and the <2.5x target", headers=["Test", "Today", "Breach / target point"],
                            rows=[["NIBD / LTM EBITDA", "3.3x (6 459 / 1 945)", "EBITDA 1 360 (4.75x) / 1 520 (4.25x from Q2 2027)"], ["Equity ratio ≥ 30 %", "44.8 %", "an equity loss of 6.1bn"],
                                  ["<2.5x target", "3.3x", "EBITDA 2 584 or NIBD 4 862"], ["Model leverage 2026E / 2027E / 2028E", "–", "3.2x / 2.8x / 2.1x (NIBD ex leases / EBITDAaL)"],
                                  ["Current interest-bearing debt", "1 913", "bonds 500, other than bank 1 332, leases 52, accrued 29"]],
                            source="Q3-26 note 6, p11, p27; case model (Model | lev)", date=Q3D, left=(0, 1, 2), wrap=True)],
             into_model=[("Working capital (case definition)", "36.3 % (2026E) → 34 % from 2028 (half of the ~0.7bn left)", "Drivers | nwc"),
                         ("Terminal RONIC", "10 % – a Silicon-recovery assumption (group ROIC 9.0 % / 5.5 %)", "Drivers | ronic"),
                         ("Kill criterion", "NIBD incl. leases / LTM EBITDA above 4.0x from Q1 2027", "Thesis | kill 3")]),
        dict(title="The balance sheet after the redemption, the net-debt bridge and the transaction evidence",
             question="What is the balance sheet worth to a shareholder after tax, haircuts and minorities – and what did the only 2026 transaction price?",
             text=["Net interest-bearing debt fell from NOK 9.4bn at year-end 2025 to 6.5bn at 30 September 2026 (company definition incl. leases). Ex leases, the model "
                   "rolls 8 863 to 5 990 at end-2026E: equity raised 1 756, the model's 2026E free cash flow 1 817 (incl. a NWC release of ~1.0bn) and after-tax "
                   "financial items, and NOK 782m of cash outside the FCFF – the discontinued operations' drain (−1 340 in 9M, −100 in Q4E) net of the held-for-sale "
                   "group's own cash (+982), NCI dividends (−22), the option settlement (−35) and a derived remainder of −267 (tax and interest paid against accrued, "
                   "FX on EUR debt). The equity rolls from 23 922 to 12 914: the 11 826 capital decrease, the 1 015 + 100 discontinued losses, OCI of −544 and the "
                   "continuing profit (756). Book value per share 2026E NOK 35.6, P/B 0.85x [Q3-26 p11-13, note 9].",
                   "The only arm's-length-ish price on Elkem assets in 2026 is Bluestar's: 338 338 536 shares at NOK 28.88 (12 Feb 2026, the day before the "
                   "announcement) = NOK 9.8bn of equity for the sold Silicones, NOK 11.9bn with its 2.1bn of net debt – ~10.8x a weak 2025 EBITDA of 1.1bn and 0.83x "
                   "its book value of 11 826 [DEAL p6, p8, p12]. A chemicals multiple that says little about smelters; for the smelters themselves no transaction "
                   "with a disclosed multiple was found, so the valuation leans on the DCF, EV/capital employed and the Rana renewal cost (NOK 260m for one furnace)."],
             exhibits=[dict(kind="table", title="Net debt ex leases, 31 Dec 2025 → 2026E (NOKm; model roll and the cash outside FCFF)", headers=["Item", "NOKm", "Source"],
                            rows=[["NIBD ex leases 31 Dec 2025 (9 306 + 2 251 − 2 694)", "8 863", "Q3-26 p11, note 6"], ["Equity raised, net", "−1 756", "Q3-26 p13"],
                                  ["Model FCFF 2026E (9M + Q4E)", "−1 817", "case model"], ["After-tax financial and special items 2026E", "−81", "case model"],
                                  ["Discontinued operations, net cash (9M / Q4E)", "+1 340 / +100", "note 9 / EST"], ["of which the held-for-sale group's own cash (1 112 → 130)", "−982", "Q3-26 p12, note 9"],
                                  ["NCI dividends, option settlement", "+22 / +35", "Q3-26 p12"], ["Remainder: tax and interest timing, FX on EUR debt (derived)", "+267", "derived"],
                                  ["NIBD ex leases 2026E (= 30 Sep 6 125 less Q4E net cash 137)", "5 990", "case model / Q3-26 note 6"]],
                            source=Q3 + "; case model (Inputs 7 other_cf_fc1 = −782)", date=MD, left=(0, 2)),
                       dict(kind="table", title="Equity to owners, 31 Dec 2025 → 2026E (NOKm)", headers=["Item", "NOKm", "Source"],
                            rows=[["31 Dec 2025", "23 922", "Q3-26 p13"], ["Capital decrease (Bluestar's shares cancelled)", "−11 826", "Q3-26 p13, note 9"],
                                  ["Capital increase / share options", "+1 756 / −35", "Q3-26 p13"], ["Discontinued operations 9M / Q4E", "−1 015 / −100", "Q3-26 p9 / EST"],
                                  ["Other comprehensive income (owners, 9M)", "−544", "Q3-26 p13"], ["Profit from continuing operations to owners 2026E", "+756", "593 + Q4E 163"],
                                  ["2026E (30 Sep reported: 12 852)", "12 914", "case model"]],
                            source=Q3 + "; case model (Inputs 7)", date=MD, left=(0, 2)),
                       dict(kind="table", title="Debt maturities and facilities", headers=["Instrument", "Amount", "Maturity"],
                            rows=[["Bond NO0011079204 (coupon 5.91 % to maturity)", "NOK 500m", "25 Feb 2027"], ["Bond NO0013331280", "NOK 400m", "17 Sep 2027"],
                                  ["Loan agreements other than bank (current)", "NOK 1 332m", "< 12 months (nature not described)"], ["Bonds NO0013005306 / NO0013007401", "NOK 650m + 350m", "31 Aug 2028"],
                                  ["Bond NO0013331298", "NOK 800m", "17 Sep 2029"], ["EUR term loan / RCF", "EUR 600m drawn / EUR 400m undrawn", "22 Jun 2031"], ["NIB loan", "NOK 750m", "10 years from Jul 2026"],
                                  ["Bond NO0013331272", "NOK 300m", "17 Sep 2031"]],
                            source="elkem.com financing page; " + Q3 + ", note 6; NewsWeb 687192 (23 Nov 2026)", date=MD, left=(0, 1, 2)),
                       dict(kind="table", title="Transaction and replacement-cost evidence", headers=["Evidence", "Value (NOKm)", "Implied"],
                            rows=[["Bluestar redemption: 338.3m shares × NOK 28.88 + net debt 2.1bn", "~11 870", "~10.8x 2025 EBITDA 1.1bn; 0.83x book"],
                                  ["Elkem Iceland, company fair value less cost to sell", "~1 300", "0 / 1.5 / 3.0bn at 6 / 11 / 16 % margin; −1.4bn on −5 % price"],
                                  ["Roussillon (book)", "1 700", "take-or-pay 50 kt siloxane to Bluestar to 2031"],
                                  ["Rana furnace renewal (one of two)", "260", "~NOK 6.5k per t of capacity (EST)"]],
                            source=DEAL + " p6, p8, p12; " + Q3 + " note 9; " + PRES + " slides 7, 10; Yahoo close 12 Feb 2026", date=MD, left=(0, 2), wrap=True)],
             into_model=[("Held for sale", "NOK 2 150m (Iceland 650, Roussillon 1 275, India 100, disposal-group WC 323, carrying cost −200; EST)", "Inputs | associates"),
                         ("Minorities", "NOK 810m – 8 % of the equity value before minorities (EST)", "Inputs | minority"),
                         ("First-year balance sheet", "equity −13 520, cash outside FCFF −782, liabilities −6 950", "Inputs 7")]),
    ],
    competition={
        "Silicon metal (EU and US)": dict(intro="Prices are index-linked; the Western cost curve and the duty wall against China decide who earns money. Elkem's Salten and Thamshavn are the lowest-cost Western sites on CRU's June 2026 curve.",
                                         headers=["Producer", "Position", "Volume / size", "Price indicator", "Note", "Source", "Observed"],
                                         rows=[("Elkem Silicon", "Norway: Thamshavn 50 kt, Salten 80 kt, Bremanger 30 kt; Rana 85 kt FeSi", "207 kt sold 2025; 178 kt 9M 2026", "'Modestly up' in Q3, rising in Q4", "Lowest Western cash cost (CRU via CMU-26)", CMU + ", slides 24, 26", Q3D),
                                               ("Ferroglobe", "Spain, France, US, South Africa", "Q3 2026 silicon 38.2 kt; sales USD 370m", "ASP USD 2 669/t Q3 2026 (+3.0 % q/q)", "Adj. EBITDA −USD 2.4m; closing five plants, 'minimal changes' to volumes", "Ferroglobe 6-K 3 Nov 2026", "3 Nov 2026"),
                                               ("Chinese producers (Hoshine and others)", "China", "Hoshine Q3 2026 revenue CNY 4.56bn (−16 % y/y)", "553# 9 300-9 400 CNY/t; GFEX Si2707 8 335", "Social inventory 458 kt (Sep 2026)", "Mysteel 26 Oct 2026; eastmoney (secondary); review 3", "27 Nov 2026"),
                                               ("Wacker Chemie (customer and polysilicon producer)", "Germany", "Q3 2026 sales EUR 1.47bn", "n.a.", "Solar polysilicon 'challenging'", "Wacker Q3 2026 release (secondary)", "29 Oct 2026")],
                                         takeaway="Ferroglobe closes plants without cutting volume, so Europe gets no supply relief; the EU price has to come from the duty review. The kill criterion is a Silicon EBITDA margin below 3 % for two quarters from Q4 2026."),
        "Ferrosilicon (EU)": dict(intro="Ferrosilicon goes to steelmakers; the safeguard has not lifted prices ('less positive impact than expected'); Elkem raised EU prices ≥10 % on 10 Nov 2026 citing costs.",
                                  headers=["Producer", "Position", "Volume / size", "Price indicator", "Note", "Source", "Observed"],
                                  rows=[("Elkem (Rana; Iceland held for sale)", "Rana 85 kt; Iceland 120 kt held for sale", "~160 kt a year from Norway/Iceland to the EU", "EU FeSi +≥10 % vs Q3 2026 (list)", "Rana furnace renewal NOK 260m in Q1 2027", "NewsWeb 686097; Q3-26 p4", "10 Nov 2026"),
                                        ("Ferroglobe silicon-based alloys", "EU, US", "Q3 2026 59.2 kt", "USD 1 973/t (−0.7 % q/q); 'significant decline in EMEA'", "Middle East energy shock", "Ferroglobe 6-K 3 Nov 2026", "3 Nov 2026"),
                                        ("Chinese and Russian exporters", "Duty 15.6-31.2 % (China) / 22.7 % (Russia)", "–", "ZCE ferrosilicon 5 960 CNY/t (27 Nov, review 3)", "No producer cooperated with the EU review", "Presentation slide 16; review 3", "27 Nov 2026")],
                                  takeaway="Ferrosilicon is the weaker Silicon product; the list increase is cost pass-through, so the model gives Silicon +6 % in 2027 against +3 % unit costs."),
        "Foundry alloys and carbon products": dict(intro="Two niches with a consolidated supply side and fragmented customers; competitors are not named in Elkem's material and no public price series exists.",
                                                   headers=["Producer", "Position", "Volume / size", "Price indicator", "Note", "Source", "Observed"],
                                                   rows=[("Elkem Foundry Alloys", "Global leader in cast iron metal treatment", "190 kt capacity, 131 kt sold 2025", "Value-based pricing; margin 22 %", ">1 300 customers", CMU + ", slides 34-36", Q3D),
                                                         ("Elkem Carbon", "Global leader in Søderberg electrode paste", "500 kt capacity, 262 kt sold 2025", "Lower average prices 2025-26; margin 23 %", "Demand = customer furnace activity", CMU + ", slides 44-49; Q3-26 p8", Q3D),
                                                         ("Tokai Carbon, HEG, Graphite India (graphite electrodes)", "Listed carbon-materials peers (not paste)", "–", "EV/EBITDA 7.8x / 8.6x / 37x (Yahoo, TTM)", "Used for multiples and betas only", "Yahoo Finance", "27 Nov 2026"),
                                                         ("Other paste and foundry-alloy producers", "Not collected", "–", "–", "No public source identified", "–", "–")],
                                                   takeaway="The two divisions are valued on stability, not growth: prices grow with costs in the model, so their margins are held near today's level, below their 2021-2024 peaks."),
    },
    macro=dict(columns=["Norway", "Markets"],
               rows=[("Policy rate / Eurozone manufacturing PMI", "4.50 % (Oct 2026)", "52.9 in Sep 2026", "Norges Bank; Elkem presentation slide 12", "Oct 2026"),
                     ("CPI 2026E / 2027E; wage growth", "3.3 % / 2.6 %; 4.4 % / 4.0 %", "World crude steel Sep 2026 −0.2 % y/y", "Norges Bank MPR 3/26; worldsteel (headline)", "Sep-Oct 2026"),
                     ("10-year government bond", "4.165 % (26 Nov 2026)", "EUA ~EUR 90/t (Nov 2026)", "Norges Bank; secondary EUA headlines", "26 Nov 2026"),
                     ("EUR/NOK; USD/NOK; CNY/NOK", "10.718; 9.766; 1.466 (26 Nov 2026)", "GFEX Si2707 8 335 CNY/t; ZCE FeSi 5 960", "Norges Bank; review 3", "26-27 Nov 2026"),
                     ("Power NO3 / NO4 (øre/kWh)", "1-26 Nov 2026: 133 / 40; Q3: 94 / 23", "NO2 223, NO5 212 (Nov)", "Nord Pool via hvakosterstrommen.no", "26 Nov 2026"),
                     ("Energy shock", "–", "Ferroglobe: energy −USD 19m of Q3 EBITDA ('Middle East conflict')", "Ferroglobe 6-K", "3 Nov 2026")],
               bullets=["**Silicon prices → Silicon revenue:** ±10 % from 2027 is ±NOK 23 a share with costs per tonne; the Chinese curve sets the floor, the EU duty the premium.",
                        "**Currency → every line:** sales in EUR and USD, costs largely in NOK; the krone weakened 3.3 % against the EUR between 2 and 26 Nov 2026 – NOK 5 % weaker from 2027 is worth ~NOK 9 a share (what-if, 60 % of raw materials in foreign currency, EST).",
                        "**Power → raw materials and energy:** 85 % hedged, so the November spot reaches the P&L through the unhedged share (±NOK 70m a year per 10 %) and coal; the contract roll from 2031 is in the model as +4 %.",
                        "**Rates → discount rate and interest:** risk-free 4.165 % and a 225bp spread; NOK bond coupons 5.9-6.2 %; WACC 8.5 % (Elkem's own Iceland test uses 8.1 %)."],
               exhibits=[dict(kind="line", title="EUR/NOK and USD/NOK, annual averages and the latest fix", x=["2021", "2022", "2023", "2024", "2025", "2 Nov 26", "26 Nov 26"],
                              series=[("EUR/NOK", [10.16, 10.10, 11.42, 11.63, 11.72, 10.38, 10.72]), ("USD/NOK", [8.60, 9.62, 10.56, 10.74, 10.39, 9.25, 9.77])], source="Norges Bank exchange rates (EXR)", date="26 Nov 2026"),
                         dict(kind="bar", title="Division revenue on the current perimeter (NOKbn)", x=["2021", "2022", "2023", "2024", "2025", "LTM"], stacked=True,
                              series=[("Silicon", [10.3, 17.6, 11.8, 10.7, 9.5, 9.1]), ("Foundry Alloys", [3.5, 6.0, 5.6, 4.4, 4.2, 4.2]), ("Carbon", [2.2, 3.8, 4.2, 3.6, 3.3, 3.0])],
                              source=CMU + ", slides 29, 39, 49 (before eliminations)", date=Q3D)]),
    valuation_lead="The DCF is the target (100 %): the commodity peers' trailing multiples are trough artefacts and the first edition's 30 % peer weight could not be "
                   "reproduced from its own exhibits. The value is shown as a sum of the parts – operations, then each non-operating item – so the reader sees it with "
                   "and without each one, and the bridge from the first edition is a real model run per change, not an estimate.",
    valuation_exhibits=[
        dict(kind="table", title="Sum of the parts – value per share with and without each non-operating item (NOKm, 30 Sep 2026 balance sheet)",
             headers=["Part", "NOKm", "NOK per share", "Basis", "Flip (what-if run, DCF per share)"],
             rows=[["Operations – DCF enterprise value (FCFF after leases)", "13 415", "37.0", "case model, WACC 8.5 %", "WACC ±1pp: 21.0 / 32.2"],
                   ["less net interest-bearing debt ex leases", "−6 125", "−16.9", "11 584 − 5 459 [note 6]", "–"],
                   ["less pensions and employee obligations", "−227", "−0.6", "book [p11]", "–"],
                   ["less minorities (8 % of the equity value before them, EST)", "−810", "−2.2", "book 130", "at book: 27.6"],
                   ["= Value of operations to shareholders", "6 253", "17.2", "", "ex non-operating: 17.2"],
                   ["plus held for sale at a haircut (EST)", "+2 150", "+5.9", "book 3 423 [note 9]", "at book: 29.3; at zero: 19.8"],
                   ["plus EU ETS allowances after 22 % tax", "+936", "+2.6", "company 1 200 [note 1]", "pre-tax: 26.5"],
                   ["= DCF equity value (362.5m shares)", "9 339", "25.8", "", "target NOK 28 (12m)"]],
             source="Case model (DCF sheet, Inputs); Elkem Q3 2026 report notes 1, 6, 9; what-if runs (whatif_runs_elkem.json)", date=MD, left=(0, 3, 4), wrap=True),
        dict(kind="table", title="First edition → second edition: the DCF per share, one change at a time (cumulative model runs)",
             headers=["Change", "DCF per share", "Step", "Review finding"],
             rows=[["First edition (3 Nov 2026)", "47.0", "", ""], ["Dates (price 27 Nov), risk-free rate 4.165 %, peer data refreshed", "47.5", "+0.5", "review 3"],
                   ["Continuing lease cost (96, not 172)", "50.3", "+2.8", "E1"], ["2026E = 9M reported + Q4E", "54.2", "+3.9", "F1"],
                   ["Raw materials and energy per tonne; CO2 compensation as its own row", "53.2", "−1.0", "F3, M5"],
                   ["Silicon price re-anchored (+6/+5/+4 %)", "51.9", "−1.3", "M5, m17"], ["Silicon volume after the stock sell-down (−8 % in 2027)", "48.0", "−3.8", "M5"],
                   ["Unit-cost inflation +3 % in 2027", "45.5", "−2.5", "M5, review 3"], ["Foundry Alloys and Carbon at cost inflation", "44.7", "−0.8", ""],
                   ["D&A, capex, working capital and the rest", "42.9", "−1.9", "review 2 §1.3"], ["CO2 compensation 50 % after 2030 (EST)", "35.3", "−7.6", "M4"],
                   ["WACC 8.5 %: cyclical-peer beta, no size premium", "32.5", "−2.7", "M8"], ["Equity-accounted 243 removed", "31.9", "−0.7", "E7, m8"],
                   ["Held for sale at a haircut", "28.4", "−3.5", "M2"], ["Allowances after tax", "27.6", "−0.7", "M3, E5"], ["Minorities at their profit share", "25.8", "−1.9", "M6, E6"]],
             source="Case model: the verify_dcf.py replica run once per change on the first-edition data module, cumulatively; the last row equals the Excel DCF (25.76)",
             date=MD, left=(0, 3), wrap=True,
             note="The order matters for the size of each step (the CO2 step is larger after the switch to costs per tonne); the total does not. The balance-sheet corrections (F2) do not change the DCF."),
        dict(kind="table", title="What the price implies – EV/capital employed, mid-cycle EV/EBITDA and the value left for Silicon (NOKm)",
             headers=["Measure", "Inputs", "Result"],
             rows=[["Operating EV at NOK 31.32 incl. leases", "mcap 11 354 + NIBD 6 125 + leases 333 + NCI 810 + pensions 227 − held for sale 2 150 − allowances 936", "15 763"],
                   ["EV / capital employed", "15 763 / 12 464 (30 Sep 2026)", "1.26x"], ["Implied perpetual ROIC", "g + EV/CE × (WACC − g) = 2 % + 1.26 × 6.5 %", "10.2 %"],
                   ["EV / EBITDA: 2025 / LTM / mid-cycle ex 2022", "2 566 / 1 945 / ~3 480 (CMU division series, EST)", "6.1x / 8.1x / 4.5x"],
                   ["Foundry Alloys + Carbon at 8x / 7x LTM EBITDA (EST)", "901 × 8 + 693 × 7", "12 059"], ["Left for Silicon and Other", "15 763 − 12 059", "~3 700"],
                   ["… per tonne sold / vs capital employed", "207 kt (2025) / ~6 800 CE", "NOK 18k/t / ~0.5x"]],
             source="Case arithmetic on Yahoo close 27 Nov 2026, Q3-26 p11, p28, note 2, note 6; CMU-26 slides 29, 39, 49; multiples EST (review 2)", date=MD, left=(0, 1), wrap=True),
    ],
    revision_notes=["Second edition: every change from the first edition is listed in the bridge on the valuation page (cumulative model runs). The 2026E line is now "
                    "9M reported + Q4E, so its revision mixes an error fix (F1) with new information.",
                    "Revenue 2027E falls (Silicon volume −8 % after the stock sell-down, price +6 % instead of +10 %); EBITDA falls more (costs per tonne +3 %, and "
                    "from 2031 the CO2 compensation halves and power steps up); EPS 2026E rises (the FX gains of 9M are booked).",
                    "The rating moves from BUY (target 48) to SELL (target 28). The house rule (expected total return against Ke ± 5pp) decides it, not a view on the "
                    "next quarter."],
    reverse_text=["The price implies a final-year EBIT adj. margin of 9.5 % against our 8.3 % – about 1.2pp more than we model, roughly the value of the CO2 compensation "
                  "staying at today's level after 2030 (our 100 % what-if: 10.2 %).",
                  "2025 was not a clean trough margin: its 11.2 % EBIT adj. margin contained NOK 730m of CO2 compensation (4.9pp) and realised hedges.",
                  "Solved on the discount rate instead, the price needs a WACC of 7.6 % – below Elkem's own 8.1 % for Iceland.",
                  "The gate asks for a 1pp gap on at least one driver and 10 % between DCF and price; the DCF is 18 % below the price."],
    data_map=[("Quarterly history by division on the new basis", "Partly", "Q3 2025, Q4 2025 (derived) and Q3 2026; Carbon for all seven quarters; Q1-Q2 as the old Silicon Products segment"),
              ("Annual history on the current perimeter", "One year", "2025 restated in the Q3 2026 report; 2021-2024 only as division revenue and margins from the CMU charts"),
              ("Consensus by line", "Partly", "Yahoo revenue (5-6 analysts), EPS (3) and Q4 2026 revenue/EPS (2); EBITDA, EBIT, DPS not available – Elkem publishes none"),
              ("Raw materials and energy by division", "Not disclosed", "the 2025 total is split by divisional operating expenses (EST)"),
              ("Silicon, ferrosilicon and foundry-alloy price series", "Points only", "Fastmarkets/CRU/Argus indices not available; dated quotes from SunSirs, Mysteel, Fastmarkets' open article and Ferroglobe filings"),
              ("Power contract prices; CO2 compensation after 2030", "Not available", "Elkem discloses volumes and the hedging ratio, not prices; no post-2030 scheme found"),
              ("Peer NTM multiples", "Not available", "Yahoo gives trailing EV multiples and forward P/E only"),
              ("GFEX curve on 27 Nov", "Secondary", "from review 3 (Sina/metal.com); the case team's automated read was refused")],
    flips=["Without the held-for-sale plants and the allowances the DCF is NOK 17.2; with the plants at book it is 29.3 (target 32, still SELL at 31.32).",
           "CO2 compensation at 100 % after 2030 gives NOK 32.7 (target 36, HOLD); at 0 % NOK 18.8 – the assumption that moves the rating most.",
           "Silicon price +10 % from 2027 gives NOK 48.7 (BUY); −10 % gives NOK 2.7. Halving the recovery gives NOK 14.2.",
           "WACC −1pp (7.5 %) gives NOK 32.2 (HOLD); +1pp gives 21.0. Elkem's own 8.1 % for Iceland sits in between.",
           "Silicon volume −2 % in 2027 (the first edition) instead of −8 % gives NOK 31.3 (HOLD); a krone 5 % weaker from 2027 gives 34.4 (BUY).",
           "Power +10 % on the full volume at the November level gives NOK 11.3; on the unhedged share only, 23.6. Unit costs +1pp a year give 11.8."],
    whatif_cited=["Ex non-operating items (held for sale and allowances at zero)", "Held for sale at book (3 423)", "Held for sale at zero",
                  "Allowances pre-tax at the company's 1 200", "Minorities at book (130)", "CO2 compensation 0 % after 2030", "CO2 compensation 100 % after 2030",
                  "Silicon price -10 % from 2027", "Silicon price +10 % from 2027", "Power +10 % on the unhedged share (NOK 70m a year)",
                  "Power +10 % on the full volume (NOK 467m a year)", "NOK 5 % weaker from 2027", "WACC +1pp", "WACC -1pp",
                  "Halve the recovery (Silicon price 2027-28 and Carbon 2027-28 at half)", "Silicon volume 2027 -2 % (the first edition) instead of -8 %",
                  "Unit costs +1pp a year from 2027"],
    unknowns=["Whether the Norwegian CO2 compensation continues after 2030, and at what share – worth NOK 14 a share between 0 % and 100 %.",
              "Elkem's realised prices per product against the indices, and how much of the Q4 exit rate holds into 2027.",
              "The average price of the Norwegian power contracts and what replaces the '30-øringen' after 2030.",
              "What Iceland and Roussillon sell for, and when; the held-for-sale group still loses ~NOK 0.1bn a quarter.",
              "The outcome of the EU interim review on Chinese silicon (Sep-Dec 2027).",
              "How raw materials and energy split by division (we use an EST split), and the size of Silicon sales to the former Silicones plants (now 'external').",
              "What the current 'loan agreements other than bank' of NOK 1.3bn are."],
    sources=[("Elkem ASA Q3 2026 report and presentation (NewsWeb 685070)", "Restated 2025, quarterly series, divisions, balance sheet, cash flow, equity, shares, held for sale, allowances, debt, covenants", "29 Oct 2026"),
             ("Elkem Capital Markets Update 2026", "Financial targets, division history 2021-2025, plants and capacities, power positions, cost curve", "29 Oct 2026"),
             ("Elkem 2025 integrated annual report", "CO2 compensation (note 9 p203), tax losses carried forward (note 16 p218)", "19 Mar 2026"),
             ("Elkem transaction presentation (Silicones to Bluestar)", "Sold Silicones 2025 revenue, EBITDA, net debt; share count", "13 Feb 2026"),
             ("Oslo Børs NewsWeb, issuer ELK", "686097 (FeSi price increase, 10 Nov 2026), 687192 and 687503 (bond coupons), calendar", "27 Nov 2026"),
             ("Yahoo Finance via yfinance", "Elkem closes, consensus (annual and Q4 2026), target prices, peer market data and betas, FX", "27 Nov 2026"),
             ("Norges Bank", "10-year government bond 4.165 %; EUR/NOK, USD/NOK, CNY/NOK", "26 Nov 2026"),
             ("Nord Pool day-ahead via hvakosterstrommen.no; NVE Kraftsituasjonen", "Area power prices NO2-NO5", "26 Nov 2026"),
             ("Ferroglobe 6-K; Fastmarkets open article; Federal Register 91 FR 54305/54306; Miljødirektoratet", "Peer results and prices, EU silicon price, US duties, CO2 regulation", "Aug-Nov 2026"),
             ("Reviews of the first edition (sell-side, corporate finance, facts since 3 Nov)", "Findings implemented or rejected – examples/ELKEM/LÆRDOM.md; GFEX curve and secondary items from review 3", "27 Nov 2026"),
             ("Case model (Equity Research Toolkit workbook, model_builder/elkem_data.py)", "Every estimate, scenario, sensitivity and valuation figure", "29 Nov 2026")],
)
