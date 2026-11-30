# Lærdom fra Elkem – første case utenfor konsum (3. november 2026)

Spørsmålet var om rapportmalen og sektorsjekklisten holder for et syklisk industriselskap. Svaret: malen holder
(alle elleve seksjoner fylles, porten passeres), men seks ting måtte endres eller omgås, og fire ting bør bygges før
neste industricase. Det som overrasket mest, var ikke sektoren, men at selskapet var et annet enn oppdraget beskrev.

## 1. Det som ikke passet – og hva som ble gjort

| # | Problem | Hva som ble gjort | Bør endres i malen |
|---|---|---|---|
| 1 | **Historikken finnes ikke på dagens omfang.** Elkem solgte Silicones og la Iceland til salgs i 2026; bare 2025 er omregnet. Arbeidsboken vil ha sju år; sju år med Silicones ville gitt en «omsetning» som falt fra 46 til 15 mrd. | `HIST_START = 6` (ett år). Divisjonsserien 2021–2025 fra Capital Markets Update ligger i `DIVISION_HISTORY` og brukes i dypdykk og makro. Revisjonssjekken A8 (syklisk topp) kjøres på CMU-serien i `META['reasons']`. | En `PERIMETER_HISTORY`-blokk som rapporten tegner som «historikk på dagens omfang, selskapets egne tall» – malen bør skille mellom *regnskapshistorikk* og *proforma-historikk*. |
| 2 | **Kostnader i prosent av inntekter undervurderer driftsgiringen i en råvareprodusent.** Råvarer og energi koster per tonn, ikke per krone solgt; en prisoppgang faller rett gjennom. | `_unit_cost_build()` i datamodulen regner enhetskostnad × volum og mater arbeidsboken med den avledede prosentbanen per år. Transparent, men utenfor Excel. | En «kostnad per enhet»-modus i Drivers (COGS = volum × enhetskostnad × (1+inflasjon)) ved siden av prosentmodusen. |
| 3 | **Ingen segmentkostnader i arbeidsboken.** Oppdraget ba om pris-, volum- og kostnadsdrivere per segment; arbeidsboken har pris og volum per segment, kostnader på konsernnivå. | Divisjonsøkonomien (marginer, ROCE, EBITDA per kvartal) står i dypdykkene; SOTP per divisjon er en tabell med EST-multipler, ikke `sotp_runs.py` (som bygger på lokasjoner). | Segment-EBITDA som egne rader (volum × pris − volum × enhetskostnad − faste kostnader per segment) og en SOTP-kjøring som leser dem. |
| 4 | **Finansieringshendelser etter balansedagen.** Emisjonen på NOK 1,8 mrd i mai–juni 2026 lå ikke i modellen, som ruller netto gjeld fra 31.12.2025; 2026E-gjeldsgraden brøt kill-kriteriet. | Ny Inputs-celle `eq_issue` (seksjon 7) som reduserer netto gjeld og øker egenkapitalen i første prognoseår. Generell endring, nullverdi for eldre case. | Ferdig. Neste: en rad for oppkjøp/salg av virksomhet i første prognoseår (Iceland og Roussillon). |
| 5 | **Peer-tabellen i WACC-arket var låst til åtte rader.** Tolv peers skrev over median-raden og Blume-cellen; Python og Excel ga ulik WACC. | Tabellen bruker `len(PEERS)`; medianer og notatrader flyttes med. Identisk layout for åtte peers (SATS/eksempel uendret, testene grønne). | Ferdig. |
| 6 | **Etiketter fra treningsstudio.** «Clubs», «members», «ARPM», «country EBITDA before IFRS 16», «revenue per unit (NOK/month)». | `QUARTERS['kpis']`, `seg_ebitda_label`, `seg_volume_label`, `MARKET['loc_label'/'rpu_label']`, `competition[...]['headers']` – med de gamle tekstene som standard. | Ferdig; resten av malen er allerede nøytral. |

Andre observasjoner:

- **Kvartalsserien skifter basis to ganger** (Silicones ut fra Q1 2026, Iceland ut fra Q2 2026, nye divisjoner fra Q3 2026).
  Sju kvartaler på dagens omfang lot seg avlede fra halvårs-, nimåneders- og årstall; divisjonstall finnes bare for tre av dem.
  Malen tåler hull (viser «–»), men sesongsplitten i kvartalsforhåndsvisningen hviler da på ett år.
- **Konsensus finnes ikke fra selskapet.** Yahoo gir omsetning (5–6 analytikere) og EPS (3), ikke EBITDA. Variant-tabellen
  måtte formuleres mot omsetningsvekst og EPS, og «EBITDA mot konsensus» står som ikke tilgjengelig.
- **Prisserier er betalt.** Fastmarkets/CRU/Argus-indeksene er ikke åpne; dypdykket bruker daterte punkter (SunSirs, Mysteel,
  Ferroglobes SEC-filinger, Argus sitert i nyheter). Grafen er ærlig merket «points, not a continuous series».
- **Kill-kriterier på modellrader måles mot siste regnskapsår og første prognoseår.** I et bunnår må tersklene settes så
  bunnåret selv ikke bryter dem; de viktigste kriteriene (Silicon-margin under 5 % i to kvartaler, utfallet av EU-revisjonen)
  er divisjons- eller hendelsesbaserte og står i teksten og i forslaget til research book, ikke i arkene.
- **Omvendt DCF med kurs langt under DCF:** terminalvekst-løseren trengte et bredere intervall (−15 %); verifiseringen måtte
  tåle «ikke løst».
- **Ikke-driftsmessige eiendeler avgjør konklusjonen.** Eiendeler holdt for salg (3,4 mrd) og CO2-kvoter (1,2 mrd) er NOK 13
  per aksje. Malen har felter for dem (associates, other_adj), men rapporten bør vise verdien uten dem like tydelig som med –
  det gjøres i what-if-kjøringene og i «flips».

## 2. Sjekkliste for industri og materialer (lagt inn i docs/rapport/skalering.md)

- [ ] Omfang først: hvilke enheter er solgt, holdt for salg eller omklassifisert de siste to årene, og hvilke år finnes omregnet
- [ ] Historikk: regnskapsår på dagens omfang (ofte 1–2) + selskapets egen divisjonsserie (CMD/CMU) med kilde per lysark
- [ ] Åtte kvartaler på dagens omfang; avled Q1/Q4 fra halvår/9M/år og merk avledningene
- [ ] Volum (tonn) og realisert pris per divisjon; indeksprisene som daterte punkter med kilde; futureskurve (GFEX/ZCE/LME) med dato
- [ ] Kostnad per tonn: råvarer, energi (TWh, sikringsgrad, kontraktenes løpetid), CO2 (kvoter mottatt, kompensasjon mottatt per år)
- [ ] ±10 % på den styrende kostnadsvariabelen regnet med oppgitte mengder; si tydelig når prisen ikke er oppgitt
- [ ] Handelstiltak med forordningsnummer og dato (antidumping, safeguard, CBAM, US AD/CVD)
- [ ] Balansen: covenants, forfall, rating, eiendeler holdt for salg med selskapets egen verdivurdering og følsomhet
- [ ] Kill-kriterier: divisjonsmargin under x % i to kvartaler, gjeldsgrad mot covenant, binær hendelse (tollvedtak) med dato
- [ ] Peers i to–tre grupper (samme råvare, samme kundeledd, nordiske materialer); bruk betaer fra alle, multipler bare der valutaene stemmer
- [ ] Scenarioer som prisbaner (bunn vedvarer / sakte normalisering / normalisering + toll), ikke ±pp på marginen
- [ ] Terminalmargin mot syklussnittet (A8) – på selskapets egen serie når regnskapshistorikken er kort

## 3. Hva som bør bygges før neste industricase

1. Enhetskostnadsmodus og segment-EBITDA i arbeidsboken (punkt 2–3 over).
2. En prisdekk-blokk i datamodulen (`PRICE_DECK`: råvare, enhet, kilde, dato, spot, kurve, modellbane) som revisjonen A9 leser
   direkte i stedet for `META['commodity_deck']`, og som rapporten tegner som «spot – kurve – vår bane».
3. En «perimeterhistorikk»-eksponent i selskapsoversikten (punkt 1).
4. Oppkjøp/salg i første prognoseår (Iceland, Roussillon) som kontant- og EV-effekt med dato.

## 4. What the review of 27 Nov found (second edition, 27 November 2026)

Three reviewers read the first edition three weeks after it was built (sell-side, corporate finance, facts since 3 Nov). Their
verdict: well sourced on the facts, not ready for committee. Three errors would have stopped publication, and none of them was a
judgement – each was a number that did not match a document the case itself cited.

| # | Fatal error | Why the gate did not catch it | What catches it now |
|---|---|---|---|
| F1 | **2026E did not match the nine months already reported**: net profit 306 against 645 already earned (FX gains of 664 not in the model), Q4 EBITDA 407 from a seasonality split against a "stable" guide on 554 | The workbook has no notion of "year to date"; the first forecast year was a full forecast | `YTD` block in the data module; Inputs 7 `netfin_fc1` / `special_fc1` for what is already booked; audit **C1** compares the year with the year to date (FLAG if the rest of the year is negative or far from the run-rate, WARN if the balance sheet is inside the forecast year and no YTD is given); the quarter preview is FY − reported quarters |
| F2 | **The forecast balance sheet still contained Silicones**: 2026E equity 26.0bn against 13.0bn reported, BVPS 71.6, P/B 0.4x on one page and 0.9x on another | `other_nca` and `deftax` are held flat; the 11 826 capital decrease was nowhere | Inputs 7 `eq_other_fc1`, `other_cf_fc1`, `ncl_chg_fc1` (other non-current assets absorb the balance); `MARKET['equity_q']`; audit **C2** (FLAG if the forecast equity is more than 15 % from the reported equity plus the rest-of-year profit) |
| F3 | **Scenarios were ±pp on every division with COGS in % of revenue** – the case's own per-tonne thesis was not in the bear or the bull, and the bear ended at a 0 % margin valued as a going concern | `_unit_cost_build()` sat outside Excel and fed a fixed % path; SCENARIO_ADJ is scalar and common to all segments | COGS basis 2 in the workbook (cost per unit per segment × volume, with a `grant` row for the CO2 compensation) and `SCENARIO_PATHS` (Drivers G: per-year bear/bull paths for any driver) |

Majors and the rest, in one line each (implemented unless marked):

- **The what-if file was SATS's** (four fitness-club runs, identical to base): `WHATIF_RUNS` in the data module; the file carries a `_meta` case tag; gate check **C3** fails a file from another case or a cited run that is missing, and flags runs that change nothing.
- **A kill criterion was breached before publication** (Silicon margin < 5 % in H1 2026) and two were unmeasurable (missing values printed as 0 %): KILL rows take a dated latest observation (7th element); `KILL_OBS` gives the audit the division observations; audit **C4** flags a criterion already breached and warns on a 0 that is probably missing.
- Leases (E1: 172 was consolidated, 96 continuing), historical multiples on the pre-redemption share count (E2: blanked), equity-accounted 243 double counted (E7), allowances pre-tax (E5), minorities at book (E6), held for sale at book (M2), current debt 1.9bn not 0.9bn (E4/M12), site count (E15), grants receivable 774 (E16), free float (E17), RONIC labelled as a Silicon-recovery assumption (E18), "controlling shareholder" language removed (M8), peers no longer weighted (E9/M11), CO2 compensation as its own row (M4).
- **Rejected or changed by the source:** review 1 proposed Silicon volume −8 % (accepted) but unit costs ≥3 % "from 9M COGS per tonne +3.8 %" – on the full year 2026E the group's cost per tonne before the grant rises 1.5 % and per division it falls 1.2 % (mix: Silicon sold more tonnes); +3 % is used for 2027 on the cost evidence of November, not on 9M. Review 2's NCI of 680 and review 1's 900 are both capitalised-earnings guesses; the model uses the minorities' 8 % profit share at the group's own DCF (810). Allowances "sheltered by tax losses" is rejected: the Norwegian losses (gross 5 722) are a recognised deferred tax asset that would otherwise shelter operating profit, which the model taxes in full (AR-25 note 16).
- **Not done:** a liquidation or closure floor for the bear (the bear keeps Elkem at the trough margin in real terms instead – see `SCENARIO_PATHS`); Silicon sales to the former Silicones plants (not disclosed); the "loan agreements other than bank" of 1.3bn (not described); a verified GFEX quote (the automated read was refused – review 3's figure is used and marked).

What it teaches, for the next case:

1. **Reconcile the first forecast year to the year to date before anything else.** A Q3 report is nine months of the forecast year; a model that cannot say "9M + Q4" will contradict the report it cites.
2. **A balance sheet that is held flat must be rebased after a restructuring.** The DCF did not care (invested capital excludes the lines), so nothing failed – the reader did.
3. **Costs must be per unit in the scenarios too, or the scenarios contradict the thesis.** The per-tonne build has to live in the workbook, not in a Python function that feeds a percentage.
4. **Template files carried over from another case must be tagged.** A what-if file is code output; it needs its case written into it.
5. **Kill criteria are written at a trough; check them against the trough.** A threshold the last two quarters already breach is not a kill criterion.
6. **Policy money is not margin.** 28 % of 2025 EBITDA was CO2 compensation; the reverse DCF called 2025 a trough margin. A grant gets its own row and its own what-ifs.
7. **The case gate can fail for an honest reason.** With everything corrected, the second edition's final-year margin sits within about 1pp of what the price implies (see DECISIONS.md 2026-11-27): the view that remains is about the discount rate, the balance sheet and the CO2 compensation, not the margin.
