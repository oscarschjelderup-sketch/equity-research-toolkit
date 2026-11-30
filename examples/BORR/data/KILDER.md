# Borr Drilling Limited (BORR) – source register (KILDER)

Compiled 27–29 November 2026 for the Borr numbers pack (`tallpakke.md` / `tallpakke.json` in this folder). All company documents are primary: Form 20-F annual reports and Form 6-K submissions on SEC EDGAR (CIK 0001715497), Oslo Børs NewsWeb notices (issuer BORR), SEC Schedules 13D/13G and Form 4, and Finanstilsynet's short register. Prices and consensus are from Yahoo Finance (the only non-primary source, used for market data only). Downloaded copies are in `kilder/` (not in git): `kilder/20f/`, `kilder/edgar/<filing date>_6-K_<accession>/`, `kilder/edgar13/`, `kilder/edgar_form4/`, `kilder/newsweb/` (message JSON, attachments, `att_text.txt`), `kilder/finanstilsynet/`, `kilder/yahoo/`, `kilder/company/`. SEC requests used a generic declared User-Agent; web text was treated as data. DERIVED = computed from reported figures; n.d. = not disclosed.

## 0. The most important points

| Point | What the documents show | Source |
|---|---|---|
| USD 200m 'insurance payment' | H&M insured value of Prospector 5 (sank off Gabon 24 Oct 2026, total loss); payment recommended by the claims leader, due 24 Nov 2026; NBV 94.8. No primary source confirms receipt by 29 Nov 2026 | 6-K 2026-11-20 Ex 99.2 p 1, 3; 6-K 2026-11-18 note 22 p F-25; EDGAR submissions and NewsWeb list read 29 Nov 2026 |
| Convertible conversion prices | 2033 notes: 125.0 shares per $1,000 = ~$8.00, 37.5m shares; 2028 bonds: $7.3471 initial, adjusted $6.9376, 6.4m shares on 44.2 outstanding | 6-K 2026-04-15 Ex 99.1; 6-K 2026-11-18 note 17 p F-19, note 10 p F-14 |
| Covenants | SSRCF cl. 26.2: leverage max 7.0x / 6.0x / 4.0x, springing (tested only if RCF loans net of cash exceed 40% of commitments); ICR min 1.5x (2.0x final 6 months); liquidity >= $30m; book equity >= 20%; collateral >= 500% of commitments. Relief to 31 Mar 2028: ICR 1.2x, leverage 8.0x | 6-K 2026-08-12 Ex 4.2 (amended and restated SSRCF); 6-K 2026-11-20 Ex 99.2 p 4 |
| Insider purchases Aug-Nov 2026 | Drew Holdings (Trøim) 22.85m shares for USD 91.5m, incl. 9.0m at 3.3835 on 20 Nov; holding 50,117,808 after 24 Nov; CEO Morand 45,500 at 4.40; director Currie 125,000 at 4.0131 | NewsWeb 679812-687330 (forms); Form 4 filed 2026-11-23 and 2026-11-25; Schedule 13D/A 2026-11-23 |
| Closing prices | NYSE USD 4.17 and Oslo NOK 40.42 on Friday 27 Nov 2026 | Yahoo Finance daily history read 29 Nov 2026 |
| Restatements | 2021 BS restated in the FY2022 20-F; 2021 interest reclassified (99.4 vs 92.9); 2023 Adj. EBITDA recast to 367.8; backlog 2023/2024 restated in the FY2025 20-F; Q4 2024 CFO -14.8 -> -11.0 | 20-F FY2022/FY2023/FY2024/FY2025; tallpakke CHECKS |

## 1. Annual reports (Form 20-F)

| Code | Document | Filed | URL | Used for |
|---|---|---|---|---|
| 20F-19 | Borr Drilling Form 20-F FY2019 | 2020-06-16 | https://www.sec.gov/Archives/edgar/data/1715497/000114036120013837/form20f.htm | 2019 operational measures (p 65), Adj. EBITDA 2017-19 (p 9); page breaks unreliable in the HTML |
| 20F-20 | Borr Drilling Form 20-F FY2020 | 2021-04-30 | https://www.sec.gov/Archives/edgar/data/1715497/000162828021008274/borr-20201231.htm | Balance sheet 2019/2020 (p F-6), Adj. EBITDA 2020 (p 9), debt by instrument 2019-20 (note 22 p F-40), related-party revenue 2019-20 (p F-48/49), fleet YE2019-20 (p 51) |
| 20F-21 | Borr Drilling Form 20-F FY2021 | 2022-04-11 | https://www.sec.gov/Archives/edgar/data/1715497/000162828022008881/borr-20211231.htm | P&L and cash flow 2019 (p F-3, F-6/F-7), BS 2020 (p F-5), reverse splits (p 3), region/customers 2019-21 (p F-21), employees 2019-20 (p 82), operational measures (p 64), Adj. EBITDA 2021 (p 70) |
| 20F-22 | Borr Drilling Form 20-F FY2022 | 2023-03-30 | https://www.sec.gov/Archives/edgar/data/1715497/000162828023009769/borr-20221231.htm | P&L and CF 2020 (p F-3, F-6), restated BS 2021 (p F-5), Adj. EBITDA 2022 (p 68), operational measures 2020-22 (p 61), employees 2021 (p 80) |
| 20F-23 | Borr Drilling Form 20-F FY2023 | 2024-03-27 | https://www.sec.gov/Archives/edgar/data/1715497/000162828024013209/borr-20231231.htm | P&L/CF 2021-22 (p F-4, F-7), BS 2022 (p F-6), equity issues 2022-23 (p 69-72), Adj. EBITDA 2023 old definition (p 66), Mexico structure (note 7), onerous contracts (note 22) |
| 20F-24 | Borr Drilling Form 20-F FY2024 | 2025-03-25 | https://www.sec.gov/Archives/edgar/data/1715497/000162828025014602/borr-20241231.htm | BS 2023 (p F-6), Adj. EBITDA 2023 recast (p 63), operational measures 2022-24 (p 57), backlog, Vali/Var deliveries (p F-31) |
| 20F-25 | Borr Drilling Form 20-F FY2025 | 2026-03-26 | https://www.sec.gov/Archives/edgar/data/1715497/000162828026021450/borr-20251231.htm | P&L/CF 2023-25 (p F-4, F-7), BS 2024-25 (p F-6), operational measures and backlog (p 54), management (p 56, 65-67), Item 7 shareholders (p 73), buyback (p 87), debt note 17 (p F-34/35), region/customers (p F-21), employees (p 69), treasury cancellation (p F-45) |

## 2. Form 6-K submissions, Oct 2024 – Nov 2026 (EDGAR; title of the first exhibit)

Quarterly earnings releases: Ex 99.2 = full release with statements, Ex 99.3 = fleet status report; interim financial reports (Ex 99.1, notes with F-pages) are separate 6-Ks filed by Workiva (accession 0001628280-...).

| Filed | Accession | Title | URL (filing folder) |
|---|---|---|---|
| 2026-11-20 | 0001140361-26-044996 | Exhibit 99.1 Borr Drilling Limited – Q3 2026 Presentation Hamilton, Bermuda, November 19, 2026 – Please find enclosed the presentation of Borr Drillin | https://www.sec.gov/Archives/edgar/data/1715497/000114036126044996/ |
| 2026-11-20 | 0001140361-26-044994 | Exhibit 99.1 Borr Drilling Limited Announces Third Quarter 2026 Results Hamilton, Bermuda, November 18, 2026 - Borr Drilling Limited (NYSE and OSE: BO | https://www.sec.gov/Archives/edgar/data/1715497/000114036126044994/ |
| 2026-11-18 | 0001628280-26-074853 | Exhibits 99.1 Unaudited Interim Financial Report as of and for the three and nine months ended September 30, 2026 and 2025. SIGNATURES Pursuant to the | https://www.sec.gov/Archives/edgar/data/1715497/000162828026074853/ |
| 2026-11-16 | 0001140361-26-043911 | Exhibit 99.1  Borr Drilling Limited – Invitation to Webcast and Conference Call for Q3 2026 Results Hamilton, Bermuda, November 13, 2026 – Borr Drilli | https://www.sec.gov/Archives/edgar/data/1715497/000114036126043911/ |
| 2026-11-02 | 0001140361-26-041400 | Exhibit 99.1  Borr Drilling Limited - Prospector 5 Rig Incident Update - November 2, 2026 Hamilton, Bermuda, November 2, 2026 - Borr Drilling Limited  | https://www.sec.gov/Archives/edgar/data/1715497/000114036126041400/ |
| 2026-10-30 | 0001140361-26-041261 | Exhibit 99.1  Borr Drilling Limited - Prospector 5 Rig Incident Update - October 29, 2026 Hamilton, Bermuda, October 29, 2026 - Borr Drilling Limited  | https://www.sec.gov/Archives/edgar/data/1715497/000114036126041261/ |
| 2026-10-26 | 0001140361-26-040699 | Exhibit 99.1  Borr Drilling Limited – Prospector 5 Rig Incident Hamilton, Bermuda, October 25, 2026 - Borr Drilling Limited (NYSE and OSE: BORR) (“Bor | https://www.sec.gov/Archives/edgar/data/1715497/000114036126040699/ |
| 2026-10-16 | 0001140361-26-039844 | Exhibit 99.1  Borr Drilling Limited – Investor Presentation Hamilton, Bermuda, September 16, 2026 - Borr Drilling Limited (NYSE and OSE: BORR) today p | https://www.sec.gov/Archives/edgar/data/1715497/000114036126039844/ |
| 2026-10-01 | 0001140361-26-038129 | Exhibit 99.1 PRESS RELEASE Borr Drilling Limited – Contracting Updates Hamilton, Bermuda, September 30, 2026 - Borr Drilling Limited (NYSE and OSE: BO | https://www.sec.gov/Archives/edgar/data/1715497/000114036126038129/ |
| 2026-09-16 | 0001140361-26-036705 | Exhibit 99.1  Borr Drilling Limited – Operational and Contracting Updates Hamilton, Bermuda, September 15, 2026 - Borr Drilling Limited (NYSE and OSE: | https://www.sec.gov/Archives/edgar/data/1715497/000114036126036705/ |
| 2026-09-15 | 0001140361-26-036608 | Exhibit 99.1  Borr Drilling Limited – Streamlines Mexico Operations Hamilton, Bermuda, September, 15, 2026 – Borr Drilling Limited (NYSE and OSE: BORR | https://www.sec.gov/Archives/edgar/data/1715497/000114036126036608/ |
| 2026-08-13 | 0001140361-26-032660 | Exhibit 99.1 Borr Drilling Limited – Q2 2026 Presentation Please find enclosed the presentation of Borr Drilling Limited’s financial results for the t | https://www.sec.gov/Archives/edgar/data/1715497/000114036126032660/ |
| 2026-08-13 | 0001140361-26-032598 | Exhibit 99.1 Borr Drilling Limited Announces Second Quarter 2026 Results Hamilton, Bermuda, August 11, 2026: Borr Drilling Limited (NYSE and OSE: BORR | https://www.sec.gov/Archives/edgar/data/1715497/000114036126032598/ |
| 2026-08-12 | 0001628280-26-055957 | EX-4.1 2 exhibit41indenturedatedj.htm EX-4.1 exhibit41indenturedatedj Execution Version BORR IHC LIMITED BORR FINANCE LLC as Issuers The Guarantors pa | https://www.sec.gov/Archives/edgar/data/1715497/000162828026055957/ |
| 2026-07-29 | 0001140361-26-029929 | Exhibit 99.1 PRESS RELEASE Borr Drilling Limited – Completes Acquisition of Five Rigs Through New Joint Venture Hamilton, Bermuda, July 29, 2026 – Bor | https://www.sec.gov/Archives/edgar/data/1715497/000114036126029929/ |
| 2026-07-15 | 0001140361-26-028487 | Exhibit 99.1 Borr Drilling Limited – Invitation to Webcast and Conference Call for Q2 2026 Results Hamilton, Bermuda, July 15, 2026 – Borr Drilling Li | https://www.sec.gov/Archives/edgar/data/1715497/000114036126028487/ |
| 2026-06-30 | 0001140361-26-026831 | Exhibit 99.1  Borr Drilling Limited – Completion of Previously Announced Consent Solicitation and Tender Offer and Redemption of Remaining Senior Secu | https://www.sec.gov/Archives/edgar/data/1715497/000114036126026831/ |
| 2026-06-11 | 0001140361-26-024890 | Exhibit 99.1  Borr Drilling Limited – Pricing Terms for its Previously Announced Consent Solicitation and Tender Offer for its Senior Secured Notes du | https://www.sec.gov/Archives/edgar/data/1715497/000114036126024890/ |
| 2026-06-09 | 0001140361-26-024590 | Exhibit 99.1  Borr Drilling Limited – Early Tender Results for its Previously Announced Consent Solicitation and Tender Offer and Early Settlement Dat | https://www.sec.gov/Archives/edgar/data/1715497/000114036126024590/ |
| 2026-05-28 | 0001140361-26-023043 | Exhibit 99.1 Borr Drilling Limited – Announces Increase in Tender Amount for Notes Due 2030 Hamilton, Bermuda, May 27, 2026 – Borr Drilling Limited (N | https://www.sec.gov/Archives/edgar/data/1715497/000114036126023043/ |
| 2026-05-28 | 0001140361-26-023042 | Exhibit 99.1 Borr Drilling Limited – Announces Pricing and Upsize of $2.035 billion of Senior Secured Notes due 2032 and 2034 Hamilton, Bermuda, May 2 | https://www.sec.gov/Archives/edgar/data/1715497/000114036126023042/ |
| 2026-05-26 | 0001140361-26-022831 | Exhibit 99.1 Borr Drilling Limited – Announces Launch of Senior Secured Notes Offering Hamilton, Bermuda, May 26, 2026 – Borr Drilling Limited (NYSE a | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022831/ |
| 2026-05-26 | 0001140361-26-022817 | Exhibit 99.1 Borr Drilling Limited – Investor Presentation Hamilton, Bermuda, May 26, 2026 – Borr Drilling Limited (NYSE and OSE: BORR) (“Borr Drillin | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022817/ |
| 2026-05-26 | 0001140361-26-022807 | Exhibit 99.1 Borr Drilling Limited – Announces Any and All Cash Tender Offer for Notes Due 2028 and Partial Cash Tender Offer for Notes Due 2030 and C | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022807/ |
| 2026-05-21 | 0001140361-26-022412 | Exhibit 99.1 Borr Drilling Limited Announces First Quarter 2026 Results Hamilton, Bermuda, May 20, 2026: Borr Drilling Limited (NYSE: BORR) (“Borr”, “ | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022412/ |
| 2026-05-21 | 0001140361-26-022385 | Exhibit 99.1 Borr Drilling Limited – Commencement of Trading on Euronext Oslo Børs and Publication of Prospectus Hamilton, Bermuda, May 20, 2026 – Ref | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022385/ |
| 2026-05-21 | 0001140361-26-022384 | Exhibit 99.1 Borr Drilling Limited – Q1 2026 Presentation Please find enclosed the presentation of Borr Drilling Limited’s first quarter 2026 results  | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022384/ |
| 2026-05-21 | 0001628280-26-036988 | EX-4.1 2 exhibit41indentureagreem.htm EX-4.1 exhibit41indentureagreem Execution version BORR DRILLING LIMITED as Company BNY MELLON CORPORATE TRUSTEE  | https://www.sec.gov/Archives/edgar/data/1715497/000162828026036988/ |
| 2026-05-20 | 0001140361-26-022199 | Exhibit 99.1 Borr Drilling Limited – 2026 AGM Results Notification Borr Drilling Limited (NYSE and Euronext Growth Oslo: BORR) (the “Company”) advises | https://www.sec.gov/Archives/edgar/data/1715497/000114036126022199/ |
| 2026-04-20 | 0001140361-26-015520 | Exhibit 99.1 Borr Drilling Limited – Invitation to Webcast and Conference Call for Q1 2026 Results Hamilton, Bermuda, April 20, 2026 – Borr Drilling L | https://www.sec.gov/Archives/edgar/data/1715497/000114036126015520/ |
| 2026-04-17 | 0001140361-26-015344 | Exhibit 99.1 Borr Drilling Limited - Completes Offering of Convertible Senior Notes due 2033 Hamilton, Bermuda, April 17, 2026 – Borr Drilling Limited | https://www.sec.gov/Archives/edgar/data/1715497/000114036126015344/ |
| 2026-04-15 | 0001140361-26-014721 | Exhibit 99.1 Borr Drilling Limited – Announces Pricing of $260 million of 3.50% Convertible Senior Notes due 2033 Hamilton, Bermuda, April 15, 2026 –  | https://www.sec.gov/Archives/edgar/data/1715497/000114036126014721/ |
| 2026-04-14 | 0001140361-26-014611 | Exhibit 99.1 Borr Drilling Announces Proposed Offering of $250 million of Convertible Senior Notes due 2033 Hamilton, Bermuda, April 14, 2026 – Borr D | https://www.sec.gov/Archives/edgar/data/1715497/000114036126014611/ |
| 2026-04-13 | 0001140361-26-014354 | Exhibit 99.1 Borr Drilling Limited – Operational and Contracting Updates Hamilton, Bermuda, April 13, 2026 – Borr Drilling Limited (NYSE and Euronext  | https://www.sec.gov/Archives/edgar/data/1715497/000114036126014354/ |
| 2026-04-08 | 0001140361-26-013729 | Exhibit 99.1 Borr Drilling Limited - Notice of Annual General Meeting The Annual General Meeting of Shareholders of Borr Drilling Limited (NYSE and Eu | https://www.sec.gov/Archives/edgar/data/1715497/000114036126013729/ |
| 2026-04-01 | 0001140361-26-012778 | Exhibit 99.1 Borr Drilling Limited – Contracting Updates Hamilton, Bermuda, April 1, 2026 – Borr Drilling Limited (NYSE and Euronext Growth Oslo: BORR | https://www.sec.gov/Archives/edgar/data/1715497/000114036126012778/ |
| 2026-03-25 | 0001140361-26-011142 | Exhibit 99.1 Borr Drilling Limited - Notice of Annual General Meeting The Annual General Meeting of Shareholders of Borr Drilling Limited (NYSE and Eu | https://www.sec.gov/Archives/edgar/data/1715497/000114036126011142/ |
| 2026-03-24 | 0001140361-26-010837 | Exhibit 99.1 Borr Drilling Limited – Acquisition of Five Premium Jack‑Up Rigs through New Joint Venture Hamilton, Bermuda, March 23, 2026 – Borr Drill | https://www.sec.gov/Archives/edgar/data/1715497/000114036126010837/ |
| 2026-03-09 | 0001140361-26-008345 | Exhibit 99.1 Borr Drilling Provides Operational Update on Arabian Gulf Operations Hamilton, Bermuda, March 9, 2026 – Borr Drilling Limited (NYSE and E | https://www.sec.gov/Archives/edgar/data/1715497/000114036126008345/ |
| 2026-02-20 | 0001140361-26-006222 | Exhibit 99.1 Borr Drilling Limited – Q4 2025 Presentation Please find enclosed the presentation of Borr Drilling Limited’s fourth quarter 2025 results | https://www.sec.gov/Archives/edgar/data/1715497/000114036126006222/ |
| 2026-02-19 | 0001140361-26-006137 | Exhibit 99.1 Borr Drilling Limited Announces Fourth Quarter 2025 Results Hamilton, Bermuda, February 18, 2026: Borr Drilling Limited (NYSE: BORR) (“Bo | https://www.sec.gov/Archives/edgar/data/1715497/000114036126006137/ |
| 2026-01-30 | 0001140361-26-002941 | Exhibit 99.1 Borr Drilling Limited – Invitation to Webcast and Conference Call for Q4 2025 Results Hamilton, Bermuda, January 30, 2026 – Borr Drilling | https://www.sec.gov/Archives/edgar/data/1715497/000114036126002941/ |
| 2026-01-29 | 0001140361-26-002719 | Exhibit 99.1 Borr Drilling Completes Acquisition of Five Premium Jack-Up Rigs Hamilton, Bermuda, January 28, 2026 – Borr Drilling Limited (NYSE and Eu | https://www.sec.gov/Archives/edgar/data/1715497/000114036126002719/ |
| 2026-01-06 | 0001140361-26-000350 | Exhibit 99.1 Borr Drilling Limited – Contracting Updates Hamilton, Bermuda, January 6, 2026 – Borr Drilling Limited (NYSE and Euronext Growth Oslo: “B | https://www.sec.gov/Archives/edgar/data/1715497/000114036126000350/ |
| 2025-12-10 | 0001140361-25-045097 | Exhibit 99.1 Borr Drilling Announces Settlement of Offering of Common Shares Hamilton, Bermuda, December 10, 2025 – Borr Drilling Limited (NYSE: BORR) | https://www.sec.gov/Archives/edgar/data/1715497/000114036125045097/ |
| 2025-12-09 | 0001140361-25-045009 | Exhibit 99.1 Borr Drilling Limited – Announces Pricing of Additional Senior Secured Notes Offering Hamilton, Bermuda, December 9, 2025 – Borr Drilling | https://www.sec.gov/Archives/edgar/data/1715497/000114036125045009/ |
| 2025-12-09 | 0001140361-25-045003 | Exhibits 99.1 Press Release SIGNATURES Pursuant to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused this report | https://www.sec.gov/Archives/edgar/data/1715497/000114036125045003/ |
| 2025-12-09 | 0001140361-25-044932 | Exhibit 99.1 Borr Drilling Limited Announces Public Offering of Common Shares Hamilton, Bermuda, December 8, 2025. Borr Drilling Limited (NYSE: BORR)  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125044932/ |
| 2025-12-09 | 0001140361-25-044912 | Exhibit 99.1 Borr Drilling Announces Agreement to Acquire Five Premium Jack-Up Rigs Hamilton, Bermuda, December 8, 2025: Borr Drilling Limited (NYSE:  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125044912/ |
| 2025-11-07 | 0001140361-25-040869 | Exhibit 99.1 Borr Drilling Limited – Q3 2025 Presentation Please find enclosed the presentation of Borr Drilling Limited’s third quarter 2025 results  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125040869/ |
| 2025-11-06 | 0001140361-25-040727 | Exhibit 99.1 Borr Drilling Limited Announces Third Quarter 2025 Results Hamilton, Bermuda, November 5, 2025: Borr Drilling Limited (NYSE: BORR) (“Borr | https://www.sec.gov/Archives/edgar/data/1715497/000114036125040727/ |
| 2025-11-05 | 0001628280-25-049534 | EX-4.1 2 exhibit41-sscfamendmenta.htm EX-4.1 exhibit41-sscfamendmenta 4910-0705-9804 AMENDMENT AGREEMENT dated ______________ 2025 relating to the sup | https://www.sec.gov/Archives/edgar/data/1715497/000162828025049534/ |
| 2025-10-27 | 0001140361-25-039420 | Exhibit 99.1 Borr Drilling Limited – Contracting and Collections Update Hamilton, Bermuda, October 27, 2025 – Borr Drilling Limited (NYSE: BORR) (the  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125039420/ |
| 2025-10-27 | 0001140361-25-039376 | Exhibit 99.1 Borr Drilling Limited – Contract Terminations Hamilton, Bermuda, October 24, 2025 – Borr Drilling Limited (NYSE: “BORR”) (the “Company”)  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125039376/ |
| 2025-10-15 | 0001140361-25-038179 | Exhibit 99.1 Borr Drilling Limited – Invitation to Webcast and Conference Call for Q3 2025 Results Borr Drilling Limited (NYSE: BORR) plans to release | https://www.sec.gov/Archives/edgar/data/1715497/000114036125038179/ |
| 2025-08-27 | 0001140361-25-032941 | Exhibit 99.1 Borr Drilling Limited – Contracting Updates Hamilton, Bermuda, August 27, 2025: Borr Drilling Limited (the “Company”) (NYSE: "BORR") is p | https://www.sec.gov/Archives/edgar/data/1715497/000114036125032941/ |
| 2025-08-15 | 0001140361-25-031411 | Exhibit 99.1 Borr Drilling Limited Announces Second Quarter 2025 Results Hamilton, Bermuda, August 13, 2025: Borr Drilling Limited (NYSE: BORR) (“Borr | https://www.sec.gov/Archives/edgar/data/1715497/000114036125031411/ |
| 2025-08-14 | 0001140361-25-031264 | Exhibit 99.1 Borr Drilling Limited – Q2 2025 Presentation Please find enclosed the presentation of Borr Drilling Limited’s second quarter 2025 results | https://www.sec.gov/Archives/edgar/data/1715497/000114036125031264/ |
| 2025-08-13 | 0001628280-25-040141 | Exhibits 99.1 Unaudited Interim Financial Report as of and for the six months ended June 30, 2025 SIGNATURES Pursuant to the requirements of the Secur | https://www.sec.gov/Archives/edgar/data/1715497/000162828025040141/ |
| 2025-08-07 | 0001140361-25-029584 | Exhibit 99.1 Borr Drilling Announces Second and Final Settlement of the Offering of Common Shares Hamilton, Bermuda, August 7, 2025. Borr Drilling Lim | https://www.sec.gov/Archives/edgar/data/1715497/000114036125029584/ |
| 2025-08-06 | 0001140361-25-029113 | Exhibit 99.1 Borr Drilling Limited – Results of 2025 Special General Meeting Borr Drilling Limited (NYSE: “BORR” or the “Company”) announces the resul | https://www.sec.gov/Archives/edgar/data/1715497/000114036125029113/ |
| 2025-07-24 | 0001140361-25-027041 | Exhibit 99.1 Borr Drilling Limited – Invitation to webcast and conference call Q2 2025 results Borr Drilling Limited (NYSE: BORR) plans to release its | https://www.sec.gov/Archives/edgar/data/1715497/000114036125027041/ |
| 2025-07-14 | 0001140361-25-025701 | Exhibit 99.1 Borr Drilling Limited- Notice of Special General Meeting Borr Drilling Limited (the “ Company ”) (NYSE “ BORR ”) advises that the Company | https://www.sec.gov/Archives/edgar/data/1715497/000114036125025701/ |
| 2025-07-07 | 0001140361-25-024999 | EX-99.1 4 ny20050864x2_ex99-1.htm EX-99.1 Exhibit 99.1 Borr Drilling Announces First Settlement of the Offering of Common Shares Hamilton, Bermuda, Ju | https://www.sec.gov/Archives/edgar/data/1715497/000114036125024999/ |
| 2025-07-03 | 0001140361-25-024757 | Exhibit 99.1 Borr Drilling Announces Pricing of Public Offering of Common Shares Hamilton, Bermuda, July 3, 2025. Borr Drilling Limited (the “Company” | https://www.sec.gov/Archives/edgar/data/1715497/000114036125024757/ |
| 2025-07-03 | 0001140361-25-024721 | Exhibit 99.1 Borr Drilling Limited plans to strengthen the balance sheet for continued growth and announces CEO succession plan Highlights o Borr fina | https://www.sec.gov/Archives/edgar/data/1715497/000114036125024721/ |
| 2025-07-03 | 0001140361-25-024684 | Exhibit 99.1 Borr Drilling Announces Public Offering of Common Shares Hamilton, Bermuda, July 2, 2025. Borr Drilling Limited (the “Company” ) (NYSE: B | https://www.sec.gov/Archives/edgar/data/1715497/000114036125024684/ |
| 2025-07-02 | 0001140361-25-024523 | Exhibit 99.1 Borr Drilling Limited – Contracting Updates Hamilton, Bermuda, July 2, 2025: Borr Drilling Limited (NYSE: “BORR”) is pleased to announce  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125024523/ |
| 2025-05-22 | 0001140361-25-020192 | Exhibit 99.1 Borr Drilling Limited Announces First Quarter 2025 Results Hamilton, Bermuda, May 21, 2025: Borr Drilling Limited (“Borr”, “Borr Drilling | https://www.sec.gov/Archives/edgar/data/1715497/000114036125020192/ |
| 2025-05-22 | 0001140361-25-020110 | Exhibit 99.1 Borr Drilling Limited – Q1 2025 Presentation Please find enclosed the presentation of Borr Drilling Limited’s first quarter 2025 results  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125020110/ |
| 2025-05-21 | 0001628280-25-027064 | Exhibits 99.1 Unaudited Interim Financial Report as of and for the three months ended March 31, 2025 SIGNATURES Pursuant to the requirements of the Se | https://www.sec.gov/Archives/edgar/data/1715497/000162828025027064/ |
| 2025-05-21 | 0001140361-25-020013 | Exhibit 99.1 Borr Drilling Limited: 2025 AGM Results Notification Borr Drilling Limited (the “ Company ”) advises that the 2025 Annual General Meeting | https://www.sec.gov/Archives/edgar/data/1715497/000114036125020013/ |
| 2025-04-24 | 0001140361-25-015259 | Exhibit 99.1 Borr Drilling Limited – Invitation to webcast and conference call Q1 2025 results Borr Drilling Limited (NYSE: BORR) plans to release its | https://www.sec.gov/Archives/edgar/data/1715497/000114036125015259/ |
| 2025-04-11 | 0001140361-25-013537 | Exhibit 5.1. Exhibits 5.1 and 23.1 to this Report on Form 6-K are incorporated by reference into the Company's Registration Statement on Form F-3 (Reg | https://www.sec.gov/Archives/edgar/data/1715497/000114036125013537/ |
| 2025-04-08 | 0001140361-25-012714 | Exhibit 99.1 Borr Drilling Limited – Contracting and Fleet Updates Borr Drilling Limited (the “Company”) (NYSE: "BORR") is pleased to announce new con | https://www.sec.gov/Archives/edgar/data/1715497/000114036125012714/ |
| 2025-03-18 | 0001140361-25-009121 | Exhibit 99.1 Borr Drilling Limited - Notice of Annual General Meeting The Annual General Meeting of Shareholders of Borr Drilling Limited (the “ Compa | https://www.sec.gov/Archives/edgar/data/1715497/000114036125009121/ |
| 2025-02-20 | 0001140361-25-005208 | Exhibit 99.1 Borr Drilling Limited – Q4 2024 Presentation Please find enclosed the presentation of Borr Drilling Limited’s fourth quarter 2024 results | https://www.sec.gov/Archives/edgar/data/1715497/000114036125005208/ |
| 2025-02-20 | 0001140361-25-005175 | Exhibit 99.1 Borr Drilling Limited Announces Fourth Quarter 2024 Results Hamilton, Bermuda, February 19, 2025: Borr Drilling Limited (“Borr”, “Borr Dr | https://www.sec.gov/Archives/edgar/data/1715497/000114036125005175/ |
| 2025-02-20 | 0001140361-25-005174 | Exhibit 99.1 Borr Drilling Limited – Dividend declaration and key information relating to the cash distribution for the fourth quarter 2024 Hamilton,  | https://www.sec.gov/Archives/edgar/data/1715497/000114036125005174/ |
| 2025-01-31 | 0001140361-25-002656 | Exhibit 99.1 Borr Drilling Limited – Collections update Mexico Borr Drilling Limited (NYSE: “BORR”) (the “Company”) is pleased to announce that it has | https://www.sec.gov/Archives/edgar/data/1715497/000114036125002656/ |
| 2025-01-21 | 0001140361-25-001448 | Exhibit 99.1 Borr Drilling Limited – Invitation to webcast and conference call Q4 2024 results Borr Drilling Limited (NYSE: BORR) plans to release its | https://www.sec.gov/Archives/edgar/data/1715497/000114036125001448/ |
| 2025-01-16 | 0001140361-25-001256 | Exhibit 99.1 Borr Drilling Limited – Temporary Suspension Mexico Borr Drilling Limited (NYSE: “BORR”) has received a notice of temporary suspension of | https://www.sec.gov/Archives/edgar/data/1715497/000114036125001256/ |
| 2025-01-15 | 0001140361-25-001127 | Exhibit 99.1 Borr Drilling Limited to Present at the Fearnley Securities' Annual Offshore Drilling Seminar Borr Drilling Limited (the “Company”) (NYSE | https://www.sec.gov/Archives/edgar/data/1715497/000114036125001127/ |
| 2024-12-26 | 0001140361-24-050325 | Exhibit 99.1 Borr Drilling - Update on Share Repurchase Program Hamilton, Bermuda, December 23, 2024 – Borr Drilling Limited (“Borr Drilling” or the “ | https://www.sec.gov/Archives/edgar/data/1715497/000114036124050325/ |
| 2024-12-12 | 0001140361-24-049147 | Exhibit 99.1 Borr Drilling Limited - Update on Share Repurchase Program Hamilton, Bermuda, December 12, 2024. Borr Drilling Limited (“Borr Drilling” o | https://www.sec.gov/Archives/edgar/data/1715497/000114036124049147/ |
| 2024-12-09 | 0001140361-24-048816 | Exhibit 99.1 Borr Drilling Limited – Contracting update Borr Drilling Limited (NYSE and OSE: "BORR") is pleased to announce a new contract commitment  | https://www.sec.gov/Archives/edgar/data/1715497/000114036124048816/ |
| 2024-12-02 | 0001140361-24-048192 | Exhibit 5.1. Exhibits No. Description 5.1 Opinion of Walkers 23.1 Consent of Walkers (included in Exhibit 5.1) SIGNATURES Pursuant to the requirements | https://www.sec.gov/Archives/edgar/data/1715497/000114036124048192/ |
| 2024-11-20 | 0001140361-24-047350 | Exhibit 99.1 Borr Drilling - Update on Share Repurchase Program Hamilton, Bermuda, November 20, 2024 – Borr Drilling Limited (“Borr Drilling” or the “ | https://www.sec.gov/Archives/edgar/data/1715497/000114036124047350/ |
| 2024-11-19 | 0001140361-24-047313 | Exhibit 99.1 Borr Drilling Limited – Temporary Suspension Notice Borr Drilling Limited (the “Company”) (NYSE and OSE: “BORR”) has received a notice of | https://www.sec.gov/Archives/edgar/data/1715497/000114036124047313/ |
| 2024-11-13 | 0001140361-24-046249 | Exhibit 99.1 Borr Drilling Limited - Update on Share Repurchase Program Hamilton, Bermuda, November 12, 2024. Borr Drilling Limited (“Borr Drilling” o | https://www.sec.gov/Archives/edgar/data/1715497/000114036124046249/ |
| 2024-11-12 | 0001140361-24-045946 | Exhibit 99.1 Borr Drilling Limited – Notification of PDMR transaction Drew Holdings Ltd., a close associate of Mr. Tor Olav Trøim, has on 8 November,  | https://www.sec.gov/Archives/edgar/data/1715497/000114036124045946/ |
| 2024-11-07 | 0001140361-24-045692 | Exhibit 99.1 Borr Drilling Limited – Q3 2024 Presentation Please find enclosed the presentation of Borr Drilling Limited’s third quarter 2024 results  | https://www.sec.gov/Archives/edgar/data/1715497/000114036124045692/ |
| 2024-11-07 | 0001140361-24-045531 | Exhibit 99.1 Borr Drilling Limited Announces Third Quarter 2024 Results Hamilton, Bermuda, November 6, 2024: Borr Drilling Limited ("Borr", "Borr Dril | https://www.sec.gov/Archives/edgar/data/1715497/000114036124045531/ |
| 2024-11-06 | 0001628280-24-045717 | Exhibits 99.1 Unaudited Interim Financial Report as of and for the nine months ended September 30, 2024 SIGNATURES Pursuant to the requirements of the | https://www.sec.gov/Archives/edgar/data/1715497/000162828024045717/ |
| 2024-11-04 | 0001140361-24-045027 | Exhibit 99.1 Borr Drilling Limited – Announcing Voluntary Delisting from Oslo Stock Exchange, Following Oslo Bors Approval Borr Drilling Limited (the  | https://www.sec.gov/Archives/edgar/data/1715497/000114036124045027/ |
| 2024-10-28 | 0001140361-24-044323 | Exhibit 99.1 Borr Drilling Limited – Announces Pricing of Offering of Additional 10.375% Senior Secured Notes due 2030 For Gross Proceeds of $175 mill | https://www.sec.gov/Archives/edgar/data/1715497/000114036124044323/ |
| 2024-10-28 | 0001140361-24-044322 | Exhibit 99.1 Borr Drilling Limited Announces Certain Preliminary Results for the Quarter Ended September 30, 2024 Bermuda, October 25, 2024 Borr Drill | https://www.sec.gov/Archives/edgar/data/1715497/000114036124044322/ |
| 2024-10-17 | 0001140361-24-043588 | Exhibits 99.1 Press Release SIGNATURES Pursuant to the requirements of the Securities Exchange Act of 1934, the registrant has duly caused this report | https://www.sec.gov/Archives/edgar/data/1715497/000114036124043588/ |
| 2024-10-02 | 0001140361-24-042547 | Exhibit 99.1 Borr Drilling Limited - Summons for a written resolution – Senior Unsecured Convertible Bond Loan 2023/2028 Borr Drilling Limited (the "C | https://www.sec.gov/Archives/edgar/data/1715497/000114036124042547/ |
| 2024-10-01 | 0001140361-24-042485 | Exhibit 99.1 Borr Drilling Limited - SGM Results Notification Borr Drilling Limited (the "Company", NYSE and OSE: BORR) advises that a Special General | https://www.sec.gov/Archives/edgar/data/1715497/000114036124042485/ |
| 2024-10-01 | 0001140361-24-042420 | Exhibit 99.1 Borr Drilling Limited – Invitation to webcast and conference call Q3 2024 results Borr Drilling Limited (NYSE and OSE: BORR) plans to rel | https://www.sec.gov/Archives/edgar/data/1715497/000114036124042420/ |

Most used: interim report Q3 2026 (6-K 2026-11-18, q320266-k.htm: statements, notes 4-22 incl. debt, Perfomex sale, BC Ventures, insurance, factoring); Q3 2026 release and fleet status report 18 Nov 2026 (6-K 2026-11-20); Q3 2026 presentation (6-K 2026-11-20, 0001140361-26-044996); Q2/Q1 2026, Q4-Q1 2025 and Q4 2024 releases and interim reports (quarters, guidance); amended SSRCF and 2032/2034 notes indenture (6-K 2026-08-12 Ex 4.2/4.1); convertible notes pricing (2026-04-15) and completion (2026-04-17); notes offering and tender releases (May-Jun 2026); Noble five-rig acquisition (2025-12-09, 2026-01-29); Fontis/BC Ventures (2026-03-24, 2026-07-29); Mexico streamlining (2026-09-15); Prospector 5 updates (2026-10-26, 10-30, 11-02); Mexico collections and suspensions (2025-01-16, 2025-01-31, 2025-10-27); contract terminations (2025-10-27); Arabian Gulf update (2026-03-09); equity offerings (2025-07-03/07, 2025-12-09/10); distribution declaration (2025-02-20); Oslo delisting (2024-11-04) and Oslo main-list transfer (2026-05-21).

## 3. Ownership filings (SEC)

| Filed | Form | Filer | What was taken | File |
|---|---|---|---|---|
| 2024-11-25 | SCHEDULE 13G | Granular Capital Ltd | 45165830.00 shares, 18.2% | kilder/edgar13/2024-11-25_SCHEDULE_13G_000204415124000001.xml |
| 2025-02-04 | SCHEDULE 13GA | Drew Holdings Ltd. | 17744941 shares, 6.72% | kilder/edgar13/2025-02-04_SCHEDULE_13GA_000095017025012937.xml |
| 2025-02-05 | SCHEDULE 13GA | BlackRock, Inc. | 13777147 shares, 5.4% | kilder/edgar13/2025-02-05_SCHEDULE_13GA_000201238325001163.xml |
| 2025-02-07 | SCHEDULE 13GA | Folketrygdfondet | 0 shares, 0% | kilder/edgar13/2025-02-07_SCHEDULE_13GA_000095017025016225.xml |
| 2025-02-14 | SCHEDULE 13GA | Orbis Investment Management Limited | 14345123 shares, 5.4% | kilder/edgar13/2025-02-14_SCHEDULE_13GA_000108514625001427.xml |
| 2025-03-10 | SCHEDULE 13G | cobas asset management, sgiic, s.a. | 12573101.00 shares, 5.1% | kilder/edgar13/2025-03-10_SCHEDULE_13G_000170593125000002.xml |
| 2025-05-15 | SCHEDULE 13GA | ORBIS INVESTMENT MANAGEMENT LTD | 9751003 shares, 3.9% | kilder/edgar13/2025-05-15_SCHEDULE_13GA_000108514625003256.xml |
| 2025-08-13 | SCHEDULE 13GA | Capital International Investors | 2919627 shares, 1.2% | kilder/edgar13/2025-08-13_SCHEDULE_13GA_000156223025000091.xml |
| 2025-10-17 | SCHEDULE 13GA | BlackRock, Inc. | 12215250 shares, 4.4% | kilder/edgar13/2025-10-17_SCHEDULE_13GA_000201238325001741.xml |
| 2025-10-22 | SCHEDULE 13GA | Drew Holdings Ltd. | 22622941 shares, 7.9% | kilder/edgar13/2025-10-22_SCHEDULE_13GA_000119312525246172.xml |
| 2025-11-25 | SCHEDULE 13G | AZVALOR ASSET MANAGEMENT SGIIC SA | 28606167.00 shares, 10.0% | kilder/edgar13/2025-11-25_SCHEDULE_13G_000171125225000002.xml |
| 2026-02-17 | SCHEDULE 13GA | Drew Holdings Ltd. | 25122941 shares, 8.2% | kilder/edgar13/2026-02-17_SCHEDULE_13GA_000119312526052739.xml |
| 2026-08-05 | SCHEDULE 13GA | Drew Holdings Ltd. | 27185941 shares, 8.8% | kilder/edgar13/2026-08-05_SCHEDULE_13GA_000119312526334276.xml |
| 2026-08-14 | SCHEDULE 13GA | Granular Capital Ltd | n.d. shares, 13.01%% | kilder/edgar13/2026-08-14_SCHEDULE_13GA_000204415126000003.xml |
| 2026-08-17 | SCHEDULE 13G | cobas asset management, sgiic, s.a. | 31331960.00 shares, 10.2% | kilder/edgar13/2026-08-17_SCHEDULE_13G_000170593126000001.xml |
| 2026-10-13 | SCHEDULE 13D | Drew Holdings Ltd. | 0 shares, 12.2% | kilder/edgar13/2026-10-13_SCHEDULE_13D_000119312526420407.xml |
| 2026-10-15 | SCHEDULE 13DA | Drew Holdings Ltd. | 0 shares, 13.1% | kilder/edgar13/2026-10-15_SCHEDULE_13DA_000119312526423089.xml |
| 2026-11-23 | SCHEDULE 13DA | Drew Holdings Ltd. | 0 shares, 15.9% | kilder/edgar13/2026-11-23_SCHEDULE_13DA_000119312526472360.xml |
| 2026-11-23 | Form 4 | Tor Olav Trøim (Drew Holdings) | P 9,000,000 at 3.3835 on 2026-11-20; owned after: 49,117,808 indirect + 44,709 RSUs | https://www.sec.gov/Archives/edgar/data/1715497/000162828026075382/ |
| 2026-11-25 | Form 4 | Tor Olav Trøim (Drew Holdings) | P 1,000,000 at 3.9373 on 2026-11-24; owned after: 50,117,808 indirect + 44,709 RSUs | https://www.sec.gov/Archives/edgar/data/1715497/000162828026075874/ |

## 4. Oslo Børs NewsWeb (issuer BORR, Dec 2025 – 25 Nov 2026)

URL pattern: https://newsweb.oslobors.no/message/<id>. Lists read through the NewsWeb API on 27 Nov and 29 Nov 2026 (no BORR message after 25 Nov). Attachments (PDMR and flagging forms) in `kilder/newsweb/att/`, extracted text in `att_text.txt`.

| Id | Published | Title | Used for |
|---|---|---|---|
| 687330 | 2026-11-25 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 1,000,000 shares at an average price of USD 3.94 per share |
| 687156 | 2026-11-23 | Major Holdings Notification | insider / holdings |
| 687122 | 2026-11-23 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 9,000,000 shares at an average price of USD 3.38 per share |
| 686881 | 2026-11-19 | Borr Drilling Limited - Notification of PDMR Transactions | insider / holdings |
| 684831 | 2026-10-26 | NOTIFICATION OF MAJOR HOLDINGS | insider / holdings |
| 684686 | 2026-10-23 | NOTIFICATION OF MAJOR HOLDINGS | insider / holdings |
| 684192 | 2026-10-16 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 500,000 shares at an average price of USD 4.60 per share |
| 684112 | 2026-10-15 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 750,000 shares at an average price of USD 4.72 per share |
| 684042 | 2026-10-14 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 1,500,000 shares at an average price of USD 4.93 per share |
| 683924 | 2026-10-12 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 2,500,000 shares at an average price of USD 4.7374 per share |
| 683740 | 2026-10-08 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 1,250,000 shares at an average price of USD 4.3122 per share |
| 683664 | 2026-10-07 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 1,500,000 shares at an average price of USD 4.2428 per share |
| 683652 | 2026-10-06 | Disclosure of Major Shareholdings | insider / holdings |
| 683610 | 2026-10-06 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 1,500,000 shares at an average price of USD 4.1314 per share |
| 683515 | 2026-10-02 | Borr Drilling Limited – Notification of PDMR Transactions | insider / holdings |
| 683464 | 2026-10-02 | Borr Drilling Limited – Notification of PDMR Transactions | insider / holdings |
| 682741 | 2026-09-21 | Borr Drilling Limited – Notification of PDMR Transaction | has purchased 45,500 shares at an average price of USD 4.40 per share |
| 682666 | 2026-09-18 | Borr Drilling Limited – Notification of PDMR Transaction | has purchased 150,000 shares at an average price of USD 4.3795 per share |
| 682516 | 2026-09-17 | Borr Drilling Limited – Notification of PDMR Transaction | has purchased 1,000,000 shares at an average price of USD 4.2995 per share |
| 681810 | 2026-09-08 | NOTIFICATION OF MAJOR HOLDINGS | insider / holdings |
| 681647 | 2026-09-04 | The Goldman Sachs Group, Inc. Disclosure in BORR DRILLING LI | insider / holdings |
| 681639 | 2026-09-03 | Borr Drilling Limited – Notification of PDMR Transactions | insider / holdings |
| 681234 | 2026-08-31 | The Goldman Sachs Group, Inc. Disclosure in BORR DRILLING LI | insider / holdings |
| 680758 | 2026-08-25 | Borr Drilling Limited - Notification of PDMR Transaction | insider / holdings |
| 680638 | 2026-08-25 | Borr Drilling Limited - Notification of PDMR Transaction | has purchased 200,000 shares at an average price of USD 4.3731 per share |
| 679929 | 2026-08-17 | Borr Drilling Limited – Notification of PDMR Transaction | has purchased 500,000 shares at an average price of USD 4.3868 per share |
| 679812 | 2026-08-14 | Borr Drilling Limited – Notification of PDMR Transactions | has purchased 1,500,000 shares at an average price of USD 4.0245 per share |
| 679754 | 2026-08-13 | Borr Drilling Limited – Notification of PDMR Transaction | insider / holdings |
| 678229 | 2026-07-15 | Financial calendar | calendar |
| 676879 | 2026-06-24 | The Goldman Sachs Group, Inc. Disclosure in BORR DRILLING LI | insider / holdings |
| 676652 | 2026-06-19 | Borr Drilling Limited – Notification of PDMR Transactions | insider / holdings |
| 676271 | 2026-06-16 | NOTIFICATION OF MAJOR HOLDINGS | insider / holdings |
| 676046 | 2026-06-12 | The Goldman Sachs Group, Inc. Disclosure in BORR DRILLING LI | insider / holdings |
| 675861 | 2026-06-10 | Major Shareholding Notification | insider / holdings |
| 675783 | 2026-06-10 | Borr Drilling Limited – Notification of PDMR Transactions | insider / holdings |
| 675578 | 2026-06-08 | NOTIFICATION OF MAJOR HOLDINGS | insider / holdings |
| 675349 | 2026-06-04 | The Goldman Sachs Group, Inc. Disclosure in BORR DRILLING LI | insider / holdings |
| 674047 | 2026-05-20 | Borr Drilling Limited - Commencement of Trading on Euronext | listing / AGM |
| 674026 | 2026-05-20 | Borr Drilling Limited - 2026 AGM Results Notification | listing / AGM |
| 670944 | 2026-04-20 | Financial calendar | calendar |
| 670841 | 2026-04-17 | Borr Drilling Limited – Notification of PDMR Transaction | insider / holdings |
| 669986 | 2026-04-02 | Borr Drilling Limited – Notification of PDMR Transaction | insider / holdings |
| 669259 | 2026-03-25 | Borr Drilling Limited – Notification of PDMR Transaction | has purchased 500,000 shares at an average price of USD 5.1958 per share |
| 662763 | 2025-12-22 | Borr Drilling Limited – Mandatory notification of trade | insider / holdings |
| 662496 | 2025-12-19 | Borr Drilling Limited - First Day of Trading on Euronext Gro | listing / AGM |
| 661938 | 2025-12-12 | Financial calendar | calendar |

## 5. Other sources

| Code | Source | Date read | URL | Used for |
|---|---|---|---|---|
| FT-SSR | Finanstilsynet short-selling register, JSON export | 27 and 29 Nov 2026 | https://ssr.finanstilsynet.no/api/v2/instruments/export-json | Net short positions in BORR (ISIN BMG1466R1732), latest event 24 Nov 2026: 7.91% |
| YF | Yahoo Finance (yfinance): BORR, BORR.OL, NOK=X daily history; BORR estimates, targets, recommendations | 27 Nov (consensus) and 29 Nov 2026 (prices) | https://finance.yahoo.com/quote/BORR | Closes 27 Nov 2026, 52-week ranges, USD/NOK, consensus |
| CO | borrdrilling.com investor pages / financial calendar | 27 and 29 Nov 2026 | https://borrdrilling.com/investors/ | Calendar shows only the annual report 2026 (24 Mar 2027); Q4 2026 date not published |
| XBRL | SEC companyfacts API | 27 Nov 2026 | https://data.sec.gov/api/xbrl/companyfacts/CIK0001715497.json | Cross-check only |
| COLL | Colleague page FORSTAAELSE.md (this folder) | 29 Nov 2026 | local | Open questions only; none of its secondary-source numbers is used |

## 6. Not found

- Confirmation of receipt of the Prospector 5 H&M proceeds (none by 29 Nov 2026)
- The document implementing the temporary covenant relief (only described in the Q3 2026 release)
- Company-published consensus (none; broker research not used)
- NYSE short interest from the exchange
- Q4 2026 reporting date

## 7. Added by the model build (29 Nov 2026)

| Source | What it gives the case | Access, date | Primary? |
|---|---|---|---|
| U.S. Treasury, Daily Treasury Par Yield Curve Rates 2026 (CSV): https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv | 10-year 4.94 % and 3-month bill 4.35 % on 27 Nov 2026; average of the daily 10-year yields 27 Aug-27 Nov 2026 = 5.018 % (63 days) | read 29 Nov 2026 | yes |
| EIA, Europe Brent Spot Price FOB (RBRTE), daily: https://www.eia.gov/dnav/pet/hist/RBRTED.htm | Spot 16-24 Nov 2026 (92.90 … 91.80); October 2026 average 123.93; March 2026 average 103.13 | release 25 Nov 2026 | yes |
| EIA, Short-Term Energy Outlook, 10 Nov 2026: https://www.eia.gov/outlooks/steo/ (STEO_m.xlsx, table 2) | Brent 2026 97, 2027 86, Q4 2027 77 (quarters Q1-Q3 2027 derived from the monthly table); the forecast ends Dec 2027 | read 29 Nov 2026 | yes |
| Yahoo Finance via yfinance: NYMEX Brent (BZ) contracts BZG27.NYM, BZH27.NYM, BZM27.NYM, BZZ27.NYM, BZM28.NYM, BZZ28.NYM, BZZ29.NYM, BZZ30.NYM | Closes 27 Nov 2026: 90.84 / 88.05 / 82.95 / 77.02 / 73.81 / 72.08 / 70.20 / 68.83 (a short post-Thanksgiving session; ICE settlements could not be read without a script; Jan-27 close 95.44 looks wrong near expiry and is not used) | read 29 Nov 2026 | exchange-derived |
| Yahoo Finance via yfinance: weekly closes 22 Nov 2024-27 Nov 2026 for BORR, BORR.OL, VAL, NE, RIG, SDRL, 2382.SR, 2381.SR, 2883.HK, ODL.OL and ^GSPC, OSEBX.OL, ^HSI, KSA (iShares MSCI Saudi Arabia ETF – Yahoo has no TASI history) | Our beta regressions (105 weeks; BORR.OL 56); raw betas and standard errors in borr_data.BETAS | read 29 Nov 2026 | data vendor |
| Yahoo Finance via yfinance: `info` for the eight peers (market cap, total debt, cash, trailing EBITDA, revenue, margins) and FX USDNOK=X 9.7562, SARUSD 0.27529, HKDUSD 0.12761, CNYUSD 0.15006, NOKUSD 0.1025 (27 Nov 2026) | Peer EV/EBITDA computed in each company's reporting currency (borr_data.PEERS) | read 27-29 Nov 2026 | data vendor |
| Borr Drilling Form 20-F 2024 (filed 25 Mar 2025): https://www.sec.gov/Archives/edgar/data/1715497/000162828025014602/borr-20241231.htm | Vali and Var final delivery payments USD 159.9m per rig incl. a 12.5m acceleration fee (an old, pre-2017 contract) – the newbuild anchor | read 29 Nov 2026 | yes |
| Borr Drilling Form 20-F 2025, note 2 (p F-14) and note on share options (p F-36) | Jack-ups depreciated over 30 years; options outstanding 11.9m at a weighted average strike of USD 4.45 (YE2025) | read 29 Nov 2026 | yes |
| Borr Q3 2026 earnings call, transcript by Investing.com (19 Nov 2026): https://www.investing.com/news/transcripts/earnings-call-transcript-borr-drilling-misses-q3-2026-estimates-as-ops-improve-93CH-5039423 | Checked line by line: opex ~USD 55-60k per operating rig-day; warm stacking 25-35k, longer-term ~15k; capex ~50 (2026), ~90 (2027), 60-70 normal; ~USD 200m of interest payments in 2027 plus the July amortisation; 2027 coverage at ~USD 137k; West Africa 140-160k; two rigs idle in the Middle East; Aramco tender ongoing; insurance proceeds to be applied within 365 days; Hild mobilisation fee 7-10m | read 29 Nov 2026 | secondary (third-party transcript of management's words) |
| Headlines only (replacing the Wikipedia chronology): Semafor 28 Feb 2026 https://www.semafor.com/article/02/28/2026/us-israel-launch-strikes-on-iran-as-nuclear-talks-falter ; Al Jazeera 4 Mar 2026 https://www.aljazeera.com/news/2026/3/4/irgc-says-iran-in-complete-control-of-strait-of-hormuz-amid-trump-threats ; AP via boston.com 8 Mar 2026 https://www.boston.com/news/politics/2026/03/08/crude-oil-prices-surpass-100-a-barrel-as-the-iran-war-impedes-production-and-shipping/ ; Al Jazeera 8 Apr 2026 https://aljazeera.com/news/2026/4/8/us-iran-ceasefire-deal-what-are-the-terms-and-whats-next | Dates of the Gulf war, the Hormuz closure, Brent above USD 100 and the ceasefire | read 29 Nov 2026 | news (headline + link only) |
| Valaris Fleet Status Report 2 Nov 2026 and 10-K 2025 (as listed in FORSTAAELSE.md K1-K2) | North Sea benign fixture rates 115-125k; global fleet 494, 29 % older than 40; VALARIS 247 sale USD 103.9m | read 27 Nov 2026 | yes |

Removed after the check: the secondary Brent market brief (CMB News), the Wikipedia Hormuz chronology, the Westwood newbuild-cost range (2023, secondary) and the
insider aggregators (Mitrade, EarningsWhispers) – see FORSTAAELSE.md, "Rettelser".

## 8. Added after review 1 (30 Nov 2026)

| Source | What it gives the case | Access, date | Primary? |
|---|---|---|---|
| Borr Q3 2026 interim report (6-K 18 Nov 2026), cash flow statement and note 5 | Amortisation of deferred (mobilisation/contract-preparation) costs 9M 37.5, Q3 15.4; credit-loss provisions 8.4 / 11.5 / 0.7; deferred costs roll-forward | read 30 Nov 2026 | yes |
| Borr Q2 2026 earnings release (Ex 99.2 to 6-K 13 Aug 2026) | "the Odin, which incurred $22.5 million of costs during the quarter, an increase of $11.1 million" – the one-off removed from the opex reconciliation | read 30 Nov 2026 | yes |
| Borr Q3 2026 interim report note 20 | Level-2 fair values of the debt: 2032 notes 1 034.1 (94.0 %), 2034 notes 869.6 (93.0 %), 2033 converts 265 – Kd and debt value on one basis | read 30 Nov 2026 | yes |
| Yahoo Finance BORR daily closes (kilder/yahoo/BORR_daily_20261129.csv) | Equity volatility 56.4 % (252 daily log returns, 25 Nov 2025-27 Nov 2026) for the Merton cross-check | read 30 Nov 2026 | data vendor |
