# Elkem – forståelse før modellen (3. november 2026)

Skrevet før `elkem_data.py` ble bygget; avsnitt 6 er fylt inn etter at modellen var ferdig. Kildehenvisningene (D1–D19,
NewsWeb-numre) peker til `KILDER.md`.


> **Second edition, 27 Nov 2026 – what changed in the understanding** (details: `examples/ELKEM/LÆRDOM.md` §4, `DECISIONS.md` 2026-11-27).
> 1. 2025 was not a clean trough: its EBITDA of 2 566 contained NOK 730m of CO2 compensation (28 %) and realised hedges; a third of 9M 2026
>    EBITDA (448 of 1 393) was realised hedge results. The compensation is now its own driver row (730 to 2030, 50 % after – EST).
> 2. Raw materials and energy are a cost per tonne per division in the workbook; ±10 % on the Silicon price is ±NOK 23 a share.
> 3. Bluestar holds nothing since 30 Apr 2026; what is left of the China/Bluestar exposure is commercial (Roussillon's take-or-pay to 2031,
>    silicon sold to the former Silicones plants – size not disclosed). The cost of equity carries no controlling-shareholder premium.
> 4. The balance sheet is worth NOK 8.5 a share to a shareholder (held for sale at a haircut, allowances after tax, minorities at their
>    profit share), not 13.4; the market's operating EV is ~1.2x capital employed, i.e. a perpetual ROIC of ~10 %.

## 0. Selskapet er nytt

Elkem solgte størstedelen av Silicones til Bluestar 30. april 2026. Oppgjøret var innløsning av Bluestars 338 millioner aksjer
(52,9 %), ingen kontanter. Samtidig ble Elkem Iceland (ferrosilisium, 120 kt), Roussillon (oppstrøms silikoner i Frankrike),
Chakan (India) og det nedlagte Yongdeng (Kina) lagt til salgs. Det som er igjen, er et norsk-tungt materialselskap med tre
divisjoner og NOK 15 mrd i omsetning på 2025-basis, mot NOK 31 mrd før. Egenkapitalen falt fra 24,0 til 13,0 mrd gjennom
innløsningen (11,8 mrd) og en emisjon på 1,8 mrd à NOK 27 i mai–juni 2026 [D1 s. 6, 13].

Konsekvensen for analysen: det finnes **ett** historisk år på det nye omfanget (2025 omregnet). Alt før 2025 er enten gammel
struktur med Silicones eller divisjonstall fra Capital Markets Update (D3). Modellen bygger derfor på 2025 som basisår og
divisjonsserien 2021–2025 som sykluskontekst.

## 1. Segmentene – hva de selger, til hvem, og hva som styrer marginen

| Divisjon | Produkter og kunder | Omsetning 2025 (totalt / eksternt) | EBITDA 2025 (margin) | Hva styrer marginen |
|---|---|---|---|---|
| **Elkem Silicon** (55 % av inntektene) | Silisiummetall (kjemi/silikoner, polysilisium, aluminiumslegeringer), ferrosilisium (stål), Microsilica® (betong, refraktorier, olje og gass), Silgrain® (elektronikk, kjemi), kvarts. 8 anlegg: Thamshavn, Salten, Rana, Bremanger, Tana og Erimsa (kvarts); Iceland og Roussillon er til salgs. 1 050 ansatte. | 9 452 / 8 945 | 873 (9 %) | **Indekspriser** på silisium og FeSi (Kina setter gulvet, EU-toll bestemmer avstanden), kraftpris, kull/koks, kvarts. Materials (Microsilica) gir et stabilt bidrag med «attractive margins». Volum 207 kt. |
| **Elkem Foundry Alloys** (25 %) | Inokulanter og FeSiMg til jernstøperier – «low share of customer cost, but essential for iron properties»; >1 300 kunder, >1 000 skreddersydde produkter; 190 kt kapasitet på 7 anlegg (Norge, Canada, Paraguay, Kina, India, UK). 800 ansatte. | 4 181 / 2 642 | 862 (21 %) | **Verdibasert prising** mot et fragmentert kundeledd, teknisk service, volum i støperimarkedet (transport 50 %, maskiner 30 %, infrastruktur 15 %). Råvarer (magnesium, FeSi) og valuta. Margin 18–38 % i 2021–2025, 21–22 % de siste to årene. |
| **Elkem Carbon** (20 %) | Søderberg-elektrodemasse, stampemasse, fôringsmasse og pitch til ferrolegerings-, silisium- og aluminiumsverk; 500 kt kapasitet på 6 anlegg (Norge, Slovakia, Kina, Sør-Afrika, Brasil). 425 ansatte. | 3 272 / 2 976 | 908 (28 %) | **Ovnsaktivitet** hos kundene (forbruksvare) og aluminiumskapasitet; prisene har falt med lav utnyttelse hos kundene siden 2023; råvarer er antrasitt, petrolkoks og tjærebek. Margin 23–31 % i 2021–2025, 23 % siste tolv måneder. |

Kilder: D1 note 2 s. 15–16, D3 lysark 23–50. Eksternt salg summerer til konsernets 14 966; divisjonenes totale driftsinntekter
inkluderer internsalg (Foundry Alloys selger 1 539 via Silicons salgskontorer).

Lesningen: Foundry Alloys og Carbon er **spesialforretningene** med strukturelt høye marginer og ROCE (18 % og 43 % i 2025);
Silicon er **råvareforretningen** der ROCE var 6 % i 2025 og −2 % siste tolv måneder. 77 % av konsernets EBITDA kom fra de to
små divisjonene i de ni første månedene av 2026 (Foundry Alloys 699 + Carbon 519 av 1 393).

## 2. Syklusen – hvor er vi

- **Silisium:** Kinesiske spotpriser (553#) ligger på 9 300–9 400 CNY/t (26. okt 2026) mot ~13 650 i juni 2023 og en bunn på
  6 990 i GFEX-futures i juni 2025. Ferroglobes realiserte pris falt fra USD 5 332/t (2022) til 2 924 (2025) og 2 592 (Q2 2026).
  Europeiske priser (Argus) var EUR 2 500–2 650/t i januar 2024 og 1 475–1 600 i juni 2026. Elkem beskriver Q3 2026 som «historic
  lows» med en moderat oppgang i Q3 som fortsatte i Q4 [D2 lysark 14–15; KILDER 9a].
- **Ferrosilisium:** EU 75 % FeSi ~EUR 1 240–1 280/t (juni 2026); Kina 5 658 CNY/t (aug 2026, opp 7 % fra bunnen i juni 2025).
  Beskyttelsestiltakene fra 18. nov 2025 har «not yet had the intended effect» [D1 s. 4].
- **Divisjonsmarginer gjennom syklusen (D3):** Silicon 23 / 38 / 13 / 16 / 9 / 4 % (2021–LTM); konsern 24 / 39 / 20 / 21 / 17 / 13 %.
  Snittet 2021–2025 er nær 20 %, som også er selskapets nye mål «over the cycle».
- **Hvor vi er:** i bunnen for silisium og ferrosilisium, med to strukturelle motkrefter: kinesisk overkapasitet (sosialt lager 458 kt
  i september 2026, eksport +4 %) og europeisk handelsvern som strammes (registrering av kinesisk import fra 27. okt 2026,
  antidumpingrevisjon med konklusjon innen 1. sep–1. des 2027, FeSi-toll fornyet). Caset handler om *tempoet* i normaliseringen,
  ikke om det blir en ny 2022-topp.

## 3. Kostnadsbildet

Råvarer og energi var NOK 6 469 mill. i 2025 (43 % av inntektene) og 48,9 % de ni første månedene av 2026 (lavere priser på
samme kostnader). Lønn 2 604 (17 %), andre driftskostnader 3 592 (24 %) [D1 s. 9]. Kostnadsprogrammet fra mars 2026 tar ut
NOK 600 mill. per år fra Q3 2026 (~400 årsverk); ni måneders lønn + andre kostnader er ned 6 % [D4 s. 4; D1 s. 9].

**Kraft:** forbruk ~3,5 TWh/år [D7]. Norge: «long-term contracts in liquid market, 85 % short/medium term hedging ratio» [D3
lysark 12]; «30-øringen» til 31. des 2030, Axpo 2027–2035, NTE/Salten 2028–2037, Statkraft/Bjølvefossen 2031–2037. Spotprisene
der Elkem står: NO3 25 øre/kWh og NO4 10 øre i 2025, men NO3 105 øre i Q1 2026 (høyeste kvartal noensinne) og 81 i Q2 [NVE].
Elkem oppgir ikke gjennomsnittlig kontraktspris, så kraftkostnaden kan ikke isoleres fra regnskapet («ikke tilgjengelig»).

**±10 % kraftpris – regnestykket med oppgitte størrelser:** 3,5 TWh × NO3-snittet 2025 (NOK 250/MWh) = NOK 875 mill. til
spotpris; ±10 % = ±NOK 25/MWh.
- På den usikrede delen (15 %): 0,15 × 3,5 TWh × 25 NOK/MWh = **±NOK 13 mill. EBITDA** per år – lite i dag.
- Hvis hele volumet var eksponert: **±NOK 88 mill.** (3,5 % av 2025-EBITDA).
- På Q1 2026-nivået for NO3 (NOK 1 050/MWh) er ±10 % = ±NOK 105/MWh, dvs. ±NOK 55 mill. på den usikrede delen og ±NOK 368 mill.
  på hele volumet. Den egentlige risikoen er derfor **reprising når kontraktene løper ut** (2030/31), ikke årets spot. Modellen
  legger +4 % enhetskostnad i 2031 (EST) for dette.

**CO2:** Elkem mottok CO2-kompensasjon på NOK 730 mill. (2025), 593 (2024) og 549 (2023), ført som fradrag i råvarer og energi
[D7 note 9]. Ordningen har tak på NOK 7 mrd/år med 40 % bundet til klimatiltak; utbetalingen for 2024 ble avkortet 43 %.
I september 2026 fikk Elkem 1,3 mill. ekstra gratiskvoter for 2021–2025 (verdi ~NOK 1,2 mrd, bokført til null) og lik
tildeling som EU-produsenter for 2026–2030 [D1 note 1]. EUA-prisen er ~EUR 91/t (3. nov 2026) mot 74 i snitt 2025.

Kvarts kommer fra egne brudd (Tana, Erimsa); karbon (kull/koks) og elektroder kjøpes eksternt og delvis fra Carbon-divisjonen.
Salgsprisene er indeksert, kostnadene er per tonn: **prisoppgang faller nesten rett gjennom til EBITDA.** Det er derfor modellen
bygger råvare- og energikostnaden per tonn og lar andelen av inntektene falle når prisene stiger, i stedet for en fast prosent.

## 4. Kina og Bluestar

- **Bluestar eier ingenting lenger.** Innløsningen 30. april 2026 fjernet majoritetseieren; styret ble byttet ut samme dag
  (NewsWeb 672053, 672147). Største eiere er nå Folketrygdfondet 8,8 %, Must Invest 6,8 %, Pareto Aksje Norge 5,5 %, ODIN 4,1 %
  [D14]. Det som gjenstår mot Bluestar er en take-or-pay-avtale på 50 kt siloksan/år fra Roussillon til 2031 [D2 lysark 10].
- **Kina som konkurrent:** overkapasitet i silisium og FeSi presser eksportprisene; EU-tollen (16,8 % silisium, 31,2 % FeSi) er
  avstanden mellom kinesisk gulv og europeisk pris. >75 % av salget fra Norge og Island går til EU [D2 lysark 16].
- **Kina som produksjonsland:** Shizuishan (Foundry Alloys 30 kt, Carbon 70 kt) og Nagpur i India er lokale fabrikker for lokale
  kunder; Yongdeng (silisium) ble stengt i 2025 og er til salgs. Andel av omsetningen fra Kina oppgis ikke per land på nytt omfang
  («ikke tilgjengelig»).
- **For minoritetsaksjonærene** betyr endringen at kontrollrabatten og den kinesiske eierens prioriteringer (Silicones-ekspansjon)
  er borte, mot at selskapet er mindre, mer syklisk og har fått to norske finansielle ankerinvestorer og et BBB−-rating med
  negative utsikter.

## 5. Kapitalallokering

- **Gjeld:** NIBD NOK 6 459 mill. (inkl. leie) per 30. sep 2026, 3,3x siste tolv måneders EBITDA (1 944); covenant ≤ 4,75x til
  31. mar 2027, deretter 4,25x; egenkapitalandel ≥ 30 % (45 % nå). Kontanter 5 459 og ubenyttet 4 500. Forfall: NOK 500 mill. feb
  2027, 400 mill. sep 2027, 1 000 mill. aug 2028; EUR 600 mill. banklån til juni 2031 [D1 note 6; D18].
- **Investeringer:** tak NOK 1,0 mrd i 2026 (510 etter ni måneder); mål ~100 % av avskrivninger (~NOK 900 mill./år); Rana-ovn
  NOK 260 mill. i 2027 [D3 lysark 56; D1 s. 4].
- **Utbytte:** 30–50 % av EPS, ingenting for 2025; NOK 12,7/aksje er betalt siden 2018 [D3 lysark 60].
- **Mål:** EBITDA-margin > 20 % over syklusen, gjeldsgrad < 2,5x «at all times», investment grade [D3 lysark 56].
- **Skjulte poster:** eiendeler holdt for salg netto 3 423 (Iceland ~1,3 mrd, Roussillon 1,7 mrd), 1,3 mill. CO2-kvoter (~1,2 mrd)
  og en Vianode-fordring (765 mill. per 31.12.2025, milepælsavhengig). Til sammen opp mot NOK 15 per aksje mot en kurs på 31.
- **Arbeidskapital:** 42 % av inntektene ved årsskiftet 2025, 36 % i september 2026; programmet har frigjort 841 av målet
  1 000 mill. Historisk nivå etter selskapets definisjon er 23 % [D10 s. 11].

## 6. Hva markedet priser inn

Kurs NOK 30,92 (2. nov 2026), 362,5 mill. aksjer → markedsverdi 11,2 mrd; EV uten leie 17,3 mrd (NIBD 6,1 + minoritet 0,1 +
pensjon 0,2). På LTM-EBITDA 1 944 er det 8,9x; på 2026E 1 892 (vår) 9,2x; på 2027E 2 603 (vår) 6,7x; på 2028E 3 039 (vår) 5,7x.
Yahoo-konsensus (3 analyster) har EPS 2027E på 3,63 → P/E 8,5x; snitt kursmål 38,4 [YF].

Lett case i dashbordet (oslo-quant, 2. nov 2026): dagens avkastning på kapitalen 5 % er under en antatt kapitalkostnad på
9 % (EST), og EV ligger 59 % over verdien uten vekst – markedet betaler for *høyere marginer*, ikke for vekst.

Omvendt DCF fra arbeidsboken (etter byggingen 3. nov 2026; verify_dcf.py og rapportens verdsettelsesside):
- Kursen 30,92 tilsvarer en **EBIT-adj.-margin i 2033 på 7,4 %** mot vår 10,6 % og 10,7 % i bunnåret 2025 – markedet priser inn
  at marginen aldri kommer tilbake til 2025-nivået, med våre kontantstrømmer ellers.
- Løst på vekst i stedet: **1,6 % årlig inntektsvekst** mot vår 3,1 % (under inflasjon).
- Løst på avkastningskrav: **WACC 11,0 %** mot vår 8,1 %.
- Terminalvekst lar seg ikke løse: med verdidriver-terminalverdien (reinvestering = g/RONIC) finnes ingen vekstrate som
  trekker DCF-en ned til kursen; det står i rapporten som «not solvable».
- Vår DCF er NOK 47,0 per aksje, hvorav NOK 12,8 er eiendeler holdt for salg og CO2-kvoter. Uten dem: NOK 34 – da er kursen
  en HOLD, ikke en BUY. Det er den ene forutsetningen leseren må ta stilling til.

## 7. Det vi ikke vet (og som avgjør caset)

1. Elkems **realiserte priser** per produkt og kontraktsstruktur mot indeks – oppgis ikke.
2. **Kraftkostnaden** per MWh i kontraktsporteføljen og hva som skjer i 2030/31.
3. Hva **Iceland og Roussillon** faktisk selges for (0–3,0 mrd for Iceland etter selskapets egen følsomhet).
4. Utfallet av **EU-revisjonen** av antidumpingtollen – binært, med registrering som gjør tilbakevirkende toll mulig.
5. Hvor mye av Carbons marginfall som er **syklisk** (kundenes ovnsaktivitet) og hvor mye som er pris-/markedsandelstap.
