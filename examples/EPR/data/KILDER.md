# Europris ASA (EPR) – kilder og råmateriale

Samlet 27. november 2026 for caset i `examples/EPR/`. Alt er offentlig og fra Europris selv (årsrapporter, kvartalsrapporter,
presentasjoner, selskapets regneark med kvartalstall, børsmeldinger på NewsWeb), unntatt kurs og konsensus (Yahoo Finance).
Tall er NOK millioner der ikke annet står. Hver tabell i tallpakken oppgir dokument (kortkoden under) og side.
«Avledet» (DERIVED) = regnet ut fra rapporterte tall (regnestykket vises). «n.d.» = ikke publisert.
Tallpakken selv (tabeller + JSON) ligger utenfor repoet: `analyse-2026-11-27/europris/tallpakke.md` og `tallpakke.json`;
nedlastede PDF-er i `analyse-2026-11-27/europris/kilder/` (ikke i git).

## 0. Det viktigste først

| Forhold | Hva tallene viser | Kilde |
|---|---|---|
| ÖoB eid 20 % siden juni 2018 (tilknyttet selskap; kjøpesummen oppgjort i 4 349 695 egne aksjer 13. des 2019, AR19 s. 12/15), resterende 80 % kjøpt 2. mai 2024 for NOK 200,5 mill. (187,5 i egne aksjer + 13 kontant); konsolidert fra 2. mai 2024 | 2024 har 8 måneder Sverige; 2019–2023 er bare Norge (Europris + nettselskapene). Ingen omarbeidet proforma-konsern publisert – bare ÖoBs egne tall i SEK (100 %) | AR25 note 15 s. 159; AR19 note 15 s. 87; XLS «Sweden (ÖoB) historical» |
| Revidert 2025 avviker fra Q4-rapporten | Resultat 808,6 (AR25) mot 815,0 (Q4-25-rapporten); finansposter 6,6 mer negative. Regnearket har fortsatt de urevidert kvartalene. 2024: 838,0 mot 839,8 | AR25 s. 135; Q4-25-rapport s. 7; XLS «Profit & Loss» |
| Sverige taper penger | EBIT −157 (2025) og −157 (9M 2026); ledelsen guider 2026 på linje med 2025 og holder fast ved SEK 5 mrd / 5 % EBIT innen utgangen av 2028 | Q3-26-rapport s. 9–11; Q4-25-rapport s. 12 |
| Leieinteresser ligger i kontantstrøm fra drift | «Interest paid» (206 i 2025) inkluderer leierente 134; bare avdrag (891) i finansiering | AR25 s. 139 og note 14 s. 158 |
| Utbytte over policy | Policy 50–60 %; DPS 3,75 for 2025 = 76 % av resultat til eiere | AR25 s. 14 og note 2.4 s. 148 |
| Styreleder byttet på GF 2026 | AR25 signert av Tom Vidar Rygh; Q3-26 signert av Per Arthur Sørlie (leder) og ny styremedlem Terje Andersen. GF-protokollen er skannet (ingen tekst) og er ikke lest | AR25 s. 137; Q3-26-rapport s. 11; NewsWeb 671876 |

## 1. Selskapets egne dokumenter (primærkilder)

Basis-URL for rapportarkivet: `https://s21.q4cdn.com/815767348/files/doc_financials/<år>/<qN|ar>/...`.

| Kode | Dokument | Dato | URL | Brukt til |
|---|---|---|---|---|
| Q3-26 | Q3 2026 report (24 s.) | styret 28. okt, publisert 29. okt 2026 (NewsWeb 685065) | https://s21.q4cdn.com/815767348/files/content_files/Europris-ASA-Q3-2026-report.pdf | Kvartal og 9M 2026, balanse 30.9.2026 (s. 14), kontantstrøm (s. 16), segmenter (note 4 s. 18), anleggsmidler/RoU-avskrivning (note 5 s. 18), lånefasiliteter, covenant, swapper, sikring av nettoinvestering (note 2 s. 17, note 6 s. 19–20), egne aksjer (note 7 s. 20), ÖoB-ombygging og mål (s. 9–11), utsikter |
| Q3-26P | Q3 2026 presentation (29 s.) | 29. okt 2026 | https://s21.q4cdn.com/815767348/files/content_files/Europris-ASA-Q3-2026-presentation-_1_.pdf | Langsiktige mål (s. 25), salgsdager og butikkprosjekter 2025/2026E (s. 26–27), capex per butikk, påskeeffekt, KPI-regulert husleie (s. 28), LTM-størrelser (s. 3), neste rapportdato (s. 22), konsolideringsdatoer (s. 21) |
| XLS | Spreadsheet quarterly figures Q3 2026 (Excel, 9 ark) | 29. okt 2026 | https://s21.q4cdn.com/815767348/files/content_files/Spreadsheet-quarterly-figures-Q3_2026-WEB.xlsx | Kvartalsvis resultat 2014–Q3 2026 («Profit & Loss», NOK 1 000), nøkkeltall og kjedetall 2020–2026 («Key figures»), segment Norge/Sverige Q1 2024–Q3 2026, ÖoB i SEK Q1 2023–Q3 2026 («Sweden (ÖoB) historical», Q2 2024 eks. engangseffekter), engangseffekt av franchiseovertakelser 2015–2026, gamle nøkkeltall 2014–2020 med justert EBITDA/EBIT og ikke-gjentakende poster |
| Q2-26 | Q2 2026 report + presentation | styret 8. jul, publisert 9. jul 2026 (NewsWeb 677868) | .../2026/q2/Europris-ASA-Q2-2026-report.pdf ; .../2026/q2/Europris-ASA-Q2-2026-presentation.pdf | Urealisert valuta/swap Q2 2026 og Q2 2025, gevinst på avsluttet sikring (13), RoU-avskrivning H1, kontantstrøm Q2 |
| Q1-26 | Q1 2026 report + presentation | styret 22. apr, publisert 23. apr 2026 (NewsWeb 671239) | .../2026/q1/Europris-ASA-Q1-2026-report.pdf ; .../2026/q1/Europris-ASA-Q1-2026-presentation.pdf | Påskeeffekt (~6 pp), urealisert valuta Q1 2026/Q1 2025, kontantstrøm Q1 2026/Q1 2025, RoU-avskrivning Q1 |
| Q4-25 | Q4 2025 report + presentation | styret 28. jan, publisert 29. jan 2026 (NewsWeb 664387) | .../2025/q4/Europris-ASA-Q4-2025-report.pdf ; .../2025/q4/Europris-ASA-Q4-2025-presentation.pdf | Urevidert 2025 (815,0), urealisert valuta 2025 (−8) og Q4, segmenter Q4/år, ÖoB-guiding 2026 (s. 12), ombyggingsøkonomi per butikk (presentasjon s. 11–12), kontantstrøm Q4 |
| Q3-25 | Q3 2025 report + presentation | 29.–30. okt 2025 | .../2025/q3/Europris-ASA-Q3-2025-report.pdf ; .../2025/q3/Europris-ASA-Q3-2025-presentation.pdf | SEK 300 mill. capex-behov for 2028-målet (s. 11), ny ÖoB-sjef, engangskostnader Sverige 2024 (SEK 13 mill.), kontantstrøm og RoU-avskrivning 9M 2025 |
| Q2-25 | Q2 2025 report + presentation | 9.–10. jul 2025 | .../2025/q2/Europris-ASA-Q2-2025-report.pdf ; .../2025/q2/Europris-ASA-Q2-2025-presentation.pdf | ÖoB-regnskapseffekter Q2/H1 2024 (45/34), swapper Q2 2025, kontantstrøm og RoU H1 2025 |
| Q1-25P | Q1 2025 presentation (rapport-PDF gir 404 på mønster-URL-en) | 10. apr 2025 | .../2025/q1/Europris-ASA-Q1-2025-presentation.pdf | Kun kontroll; Q1 2025-tall tatt fra sammenligningstallene i Q1-26 og XLS |
| Q4-24 | Q4 2024 report + presentation | styret 28. jan, publisert 29. jan 2025 | .../2024/q4/Europris-ASA-Q4-2024-report.pdf ; .../2024/q4/Europris-ASA-Q4-2024-presentation.pdf | Q4 2024 kontantstrøm, RoU 2024, butikker/pure play 2024, swapper Q4 2024 |
| Q4-23 … Q4-19 | Q4 reports + presentations 2019–2023 | 29. jan 2020, 3. feb 2021, 2. feb 2022, 1. feb 2023, 31. jan 2024 (styredatoer) | .../<år>/q4/Europris-ASA-Q4-<år>-report.pdf (og -presentation.pdf) | Butikkåpninger, flyttinger, franchise, netthandel/pure play, Lekekassen- og Strikkemekka-kjøp (Q4-21 s. 21, Q4-22 s. 21), netto gjeld APM, mål («five new stores net», Q4-20 s. 14) |
| AR25 | Annual report 2025 (192 s.) | styret 18. mar, publisert 19. mar 2026 (NewsWeb 668777) | https://s21.q4cdn.com/815767348/files/doc_financials/2025/ar/Europris-ASA-Annual-report-2025.pdf | Resultat, balanse, egenkapital, kontantstrøm 2025 og 2024 (s. 135–139); finansiell risiko og sensitiviteter (note 2 s. 147–148); segment (note 4 s. 150); ansatte/FTE, lederlønn, aksjeprogram (note 6–7 s. 151–152); andre driftskostnader (note 9); finansposter (note 10 s. 153); skatt og utsatt skattefordel Sverige (note 11 s. 153–155); immaterielle eiendeler og nedskrivningstest, WACC (note 12 s. 155–156); varige driftsmidler (note 13); leie (note 14 s. 158–159); ÖoB-oppkjøpet (note 15 s. 159); minoritet, EPS (note 16–17 s. 160); varelager og valutaeffekt i varekost (note 19 s. 162); aksjonærer topp 20 per 31.12.2025, innsideres aksjer, egne aksjer (note 21 s. 163–164); banklån, fasiliteter, covenant, forfall, effektiv rente (note 22 s. 164–165); derivater og terminkontrakter (note 23 s. 165–166); finansieringsavstemming (note 25 s. 168); utbytte 3,75 (note 28 s. 168); ledelse (s. 20); styrets beretning og utsikter (s. 14–17); aksjonærinformasjon, kurs, analytikerdekning, finanskalender 2026 (s. 189) |
| AR24 | Annual report 2024 («updated 280425», 204 s.) | styret 20. mar 2025 | https://s21.q4cdn.com/815767348/files/doc_financials/2024/ar/Annual-report-2024-updated-280425.pdf | 2023-tall som sammenligning (s. 145–149), leienote 2023/2024 (s. 168), FTE (s. 162), urealisert valuta 2024 (s. 15), butikker 2024 (s. 12), utbytte 3,50 (s. 179), kurs (s. 202), effektiv rente |
| AR23 | Annual report 2023 (176 s.) | styret 19. mar 2024 | https://s21.q4cdn.com/815767348/files/doc_financials/2023/ar/europris-asa-annual-report-2023.pdf | 2022-tall som sammenligning (s. 115–119), ÖoB som tilknyttet, opsjon 101,8, nedskrivning 43,2, voldgift (note 16 s. 139–140), Lekekassen 33 % (note 15 s. 139), leienote (s. 138), lagerautomatisering (s. 12), butikker 2023 (s. 16), utbytte 3,25 |
| AR22 | Annual report 2022 (144 s.) | styret 23. mar 2023 | https://s21.q4cdn.com/815767348/files/doc_financials/2022/ar/europris-asa-annual-report-2022.pdf | 2021-tall som sammenligning (s. 85–89), leienote (s. 108), ÖoB SEK-tall (s. 111), FTE (s. 101), utvidelse Moss (s. 13), utbytte 2,75 + 1,00 |
| AR21 | Annual report 2021 (128 s.) | styret 24. mar 2022 | https://s21.q4cdn.com/815767348/files/doc_financials/2021/ar/Europris-ASA-annual-report-2021.pdf | 2020-tall som sammenligning (s. 67–71), leienote (s. 90), låneavtalen fra 2019 (note 23 s. 98–99), ÖoB SEK-tall (s. 93), utbytte 2,50 + 1,50 |
| AR20 | Annual report 2020 (norsk filnavn «2020-Årsrapport_samlet_low.pdf», engelsk innhold) | styret 26. mar 2021 | https://s21.q4cdn.com/815767348/files/doc_financials/2020/ar/2020-Årsrapport_samlet_low.pdf (Å må sendes dekomponert, `A%CC%8A`) | 2019-tall som sammenligning (s. 63–67), leienote 2019/2020 (s. 86), tilbakekjøp 5 mill. aksjer (s. 66–67, note 20 s. 92), butikker og mål 2020, utbytte 2,20 + 0,50 |
| AR19 | Annual report 2019 (120 s.) | styret 25. mar 2020 | https://s21.q4cdn.com/815767348/files/doc_financials/2019/ar/Europris-ASA-annual-report-2019.pdf | IFRS 16-overgang og diskonteringsrente 2,84 % (s. 65–66), ÖoB 20 %-kjøpet (note 15 s. 87), sentrallager Moss (s. 12), urealisert valuta og ikke-gjentakende poster 2019 (s. 6–7), egne aksjer (note 20 s. 92), utbytte 1,95 |

Hvert år er tatt fra den siste rapporten som viser det (sammenligningskolonnen i neste årsrapport), slik at omarbeidinger er med.

## 2. Børsmeldinger (NewsWeb)

Oslo Børs' API `https://api3.oslo.oslobors.no/v1/newsreader/list?issuer=EPR&fromDate=2025-11-01&toDate=2026-11-27` (25 meldinger i vinduet);
enkeltmeldinger på `https://newsweb.oslobors.no/message/<id>`.

| Id | Tittel | Dato | Brukt til |
|---|---|---|---|
| 687263 | Europris opens a new store in Rørvik | 24. nov 2026 | Tredje åpning i 2026; 291 butikker (272 egendrevne, 19 franchise) |
| 685065 | Q3 2026-rapporten | 29. okt 2026 | Publiseringsdato |
| 684099 | Major Shareholder Disclosure Notification (FMR, vedlegg «EUROPRIS ASA_Form_FMR - TD2026-10-13.pdf») | 14. okt 2026 | FMR 13 529 435 aksjer, 8,10 % (7,77 % av stemmene) 13. okt 2026 |
| 681200 | Share programme 2026 for primary insiders completed | 28. aug 2026 | Bundne aksjer: kurs 86,99, rabatt 16 %, kjøpspris 73,07; 10 263 egne aksjer solgt; 3 309 373 egne aksjer igjen |
| 680666 / 676610 | Nye butikker Høyanger / Alstad (Bodø) | 25. aug / 19. jun 2026 | Åpninger 2026 |
| 676049 | Financial calendar | 12. jun 2026 | Q4 2026 27.01.2027; årsrapport 17.03.2027; Q1 15.04.2027; GF 21.04.2027; H1 09.07.2027; Q3 04.11.2027 |
| 671998 | Ex dividend NOK 3.75 today | 30. apr 2026 | Ex-dato |
| 671876 | Minutes from the annual general meeting (vedlegg skannet, uten tekst) | 29. apr 2026 | Bare dato for GF; innholdet ikke lest |
| 664391 | Key information relating to the cash dividend | 29. jan 2026 | DPS 3,75; ex 30. apr, record 4. mai, betaling 11. mai 2026 |
| 668777 | Annual report 2025 | 19. mar 2026 | Publiseringsdato AR25 |

## 3. Markedsdata og konsensus (sekundærkilde)

| Kode | Kilde | Lest | Brukt til |
|---|---|---|---|
| YF | Yahoo Finance, EPR.OL (via `yfinance`: daglig historikk uten justering, `info`, `earnings_estimate`, `revenue_estimate`, `eps_trend`, `recommendations`, `calendar`) – https://finance.yahoo.com/quote/EPR.OL | 27. nov 2026 | Siste sluttkurs 84,60 (26. nov 2026); 52-ukers sluttkurs 79,60 (30. okt 2026) – 99,80 (28. apr 2026); konsensus 5 analytikere: omsetning 15 125 / 15 891 (2026E/2027E), EPS 5,25 / 6,56, Q4 2026E omsetning 4 658 og EPS 2,98; kursmål snitt 95,2 (85–110); anbefalinger 1 sterk kjøp, 1 kjøp, 3 hold |
| IR | investor.europris.no – sidene «Analyst coverage» og «Events & presentations» | 27. nov 2026 | Ingen konsensus publisert (innholdet lastes dynamisk og viste ingen tall); AR25 s. 189 lister sju meglerhus som dekker aksjen |

## 4. Det som ikke finnes eller ikke ble hentet

| Hva | Status |
|---|---|
| Salgsareal (m²) per butikk/kjede; volum per butikk | Ikke publisert (bare konsernets ~61 mill. transaksjoner LTM, Q3-26P s. 3) |
| Andel innkjøp i USD/EUR, sikringshorisont | Ikke publisert; bare sensitiviteter og åpne terminer ved årsslutt (AR25 note 2 og 23) |
| Gjenværende leietid og dagens diskonteringsrente | Ikke publisert; bare overgangsrenten 2,84 % (1.1.2019) |
| Segmentvis avskrivning, capex og leie | Ikke publisert |
| Omsetning per nettselskap etter 2023 | Ikke publisert (bare samlet «pure play») |
| Endelig forfall for den reviderte låneavtalen (31.3.2026) | Ikke oppgitt i Q3-26 |
| Capital Markets Update 8. des 2022 (presentasjon) | Lenken fra søk (s22.q4cdn.com/579442476/...) gir HTML, ikke PDF; mål er hentet fra Q3-26P s. 25 i stedet |
| GF-protokoll 29. apr 2026 | Skannet PDF uten tekstlag; styresammensetning tatt fra signaturene i Q3-26 |
| Q1 2025-rapporten | 404 på mønster-URL-en; Q1 2025-tall fra sammenligningskolonnene i Q1-26 og XLS |

Lokale kopier (ikke i git): `C:\Users\oscar\OneDrive\Desktop\Oscar\Pareto Equity Research\analyse-2026-11-27\europris\kilder\` –
AR2019–AR2025, Q4-rapporter 2019–2025 med presentasjoner, Q2/Q3 2025, Q1–Q3 2026, XLS, NewsWeb-vedleggene 684099 og 671876.

## 5. Tillegg 27. nov 2026 – brukt i modellen og rapporten

| Kode | Kilde | Lest | Brukt til |
|---|---|---|---|
| NB-10Y | Norges Bank, GOVT_GENERIC_RATES B.10Y.GBON (https://data.norges-bank.no/api/data/GOVT_GENERIC_RATES/B.10Y.GBON) | 27. nov 2026 | Risikofri rente 4,165 % (26. nov 2026) i WACC |
| YF-PEERS | Yahoo Finance via yfinance: Tokmanni (TOKMAN.HE), Rusta (RUSTA.ST), Clas Ohlson (CLAS-B.ST), Kid (KID.OL), B&M (BME.L), Dollarama (DOL.TO), Dollar General (DG), Five Below (FIVE); i tillegg lest, men ikke i tabellen: Outlet Group (OUTLT.OL, bare P/E), Pepco (PCO.WA), Dollar Tree (DLTR) | 27. nov 2026 | Markedsverdi, EV, omsetning og driftsresultat siste tolv måneder, P/E, 5-års månedlig beta, gjeld og leieforpliktelser fra kvartalsbalansen; valutakurser (EURNOK, SEKNOK, GBPNOK, CADNOK, USDNOK) samme dag |
| AR19-ÖoB | Annual report 2019, s. 12, 14–15 og note 15 s. 87 | 27. nov 2026 | Primærkilden for ÖoB-datoene: 20 % kjøpt juni 2018 (kunngjort 18. jun 2018), oppgjort i aksjer 13. des 2019 |
| AR25-n11 | Annual report 2025, note 11 s. 154–155 | 27. nov 2026 | Utsatt skattefordel på svenske underskudd NOK 113,4 mill. (20,6 %), forutsetter snuoperasjonen |
| Q3-26-CF | Q3 2026 report s. 16 (kontantstrøm) | 27. nov 2026 | 9M 2026: endring arbeidskapital −161,6, betalt skatt −280,8, CFO 900,0, avdrag leie −659,3 |

Det som fortsatt mangler, er oppført i rapportens «What we do not know» og i case.md.

## 6. Tillegg 29. nov 2026 – etter komitégjennomgangen

| Kode | Kilde | Lest | Brukt til |
|---|---|---|---|
| BETA-HOME | Egne OLS-regresjoner på Yahoo Finance justerte sluttkurser til 26. nov 2026: Kid mot OSEBX, Clas Ohlson mot OMXSPI, Tokmanni mot OMX Helsinki 25 (5 år, månedlig); Rusta mot OMXSPI (3 år, ukentlig – notert okt 2023); Europris mot OSEBX (5 år månedlig og 2 år ukentlig) | 29. nov 2026 | Beta i WACC (nordisk median, Blume-justert, ugearet med finansiell gjeld uten leie); Europris' egen beta som kryssjekk |
| NB-10Y-3M | Norges Bank B.10Y.GBON, snitt 26. aug–26. nov 2026 (67 handelsdager): 4,4585 % | 27. nov 2026 | Følsomhet for risikofri rente (basis: dagens 4,165 %) |
| Q3-26 s. 8 | Europris-kjeden 9M: «like-for-like footfall increased, and the higher basket value was volume-driven»; Q3: lavere trafikk, større kurv | 29. nov 2026 | Rettet setning om trafikk og kurv |
| Q3-26 s. 10 | ÖoB opex 9M +5,6 % i lokal valuta (Q3 +9,7 %); fjoråret inneholdt ERP-kostnader | 29. nov 2026 | ÖoBs kostnadsbane (rettet fra Norges +6,4 %) |
| Q1-26 s. 5–6 | Påske: ~6 pp av konsernets og ~7 pp av segment Norges salgsvekst i Q1 2026 | 29. nov 2026 | Rettet påskeeffekt |

**Børsmeldinger med overskrift og lenke** (kun overskrift og lenke, ingen tekst gjengitt):
- [Europris opens a new store in Rørvik](https://newsweb.oslobors.no/message/687263) – 24. nov 2026
- [Major Shareholder Disclosure Notification (FMR)](https://newsweb.oslobors.no/message/684099) – 14. okt 2026
- [Share programme 2026 for primary insiders completed](https://newsweb.oslobors.no/message/681200) – 28. aug 2026
- [Financial calendar](https://newsweb.oslobors.no/message/676049) – 12. jun 2026
- [Ex dividend NOK 3.75 today](https://newsweb.oslobors.no/message/671998) – 30. apr 2026
- [Key information relating to the cash dividend](https://newsweb.oslobors.no/message/664391) – 29. jan 2026

**Svake kilder (merket i rapporten):** vekst for Normal, Jula, Biltema og Nille i Norge er tatt fra regnskapsaggregatoren 21st.ai (udatert,
regnskapsår ikke kontrollert); butikktall for Normal og Nille fra stillingsannonser. Ikke verifisert mot Brønnøysundregistrene i denne runden.
