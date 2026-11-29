# Lærdom fra Europris – første case med to segmenter med helt ulik økonomi (27. november 2026)

Spørsmålet var om malen holder for en detaljhandler der det ene segmentet (Norge, ~14 % EBIT-margin) bærer hele resultatet og det
andre (ÖoB i Sverige) taper penger, og om lærdommene fra Elkem-gjennomgangen kunne innføres fra første dag. Svaret: rapporten bygges
gjennom porten (36 sider, alle sjekker grønne), men bare fordi segmentøkonomien ligger i Python i datamodulen og ikke i arbeidsboken.
To små malendringer var nødvendige; begge er generelle og bakoverkompatible (SATS- og eksempelrapportene er uendret, testene grønne).

## 1. Det som passet

- **Lokasjonsmotoren** (butikker × salg per butikk) passer Europris godt, når like-for-like (som selskapet rapporterer i verdi) legges i
  pris/miks og volum per butikk holdes fast. Det finnes ikke salgsareal eller trafikk per butikk, så butikker er den eneste volumenheten.
- **Én leiebasis** (FCFF etter leiebetalinger, netto gjeld uten leie) holdt hele veien; leieforpliktelsene (3 352) står som memo i SOTP-en.
- **Porten, revisjonen og stresstestene** fungerte uendret og fanget det de skulle (A2-begrunnelse, B18 capex under avskrivninger før
  justeringen, Excel-feil i vekstradene).
- **Peer-tabellen**: åtte peers holdt (Comps-arket har fortsatt åtte rader – se punkt 3).

## 2. Det som ikke passet – og hva som ble gjort

| # | Problem | Hva som ble gjort | Bør endres i malen |
|---|---|---|---|
| 1 | **Kostnader og bruttomargin per segment.** Arbeidsboken har én COGS-andel og én kostnadsbase for konsernet; Norge (45 % brutto) og ÖoB (33 %) kan ikke drives hver for seg. | En segmentbygg i `europris_data._build()` (Norge og ÖoB: omsetning, bruttomargin, opex, husleie, avskrivninger, capex, skatt). Arbeidsboken får de konserndriverne bygget impliserer: pris/miks per segment, COGS-andel fra miksen, variable kostnadsandeler løst mot total opex, «cpi» løst mot husleiebanen. En Python-kopi av Model-arket (`_wb_forecast`) bekrefter at arbeidsboken treffer byggen (FCFF lik til 0,5). | Segment-EBITDA som egne rader i Drivers/Model (bruttomargin og faste kostnader per segment). Samme ønske som i Elkem-lærdommen punkt 3. |
| 2 | **2026E = 9M + Q4E.** Kvartalsforhåndsvisningen deler årstallet med sesongandelen, så Q4 i rapporten ble ikke den Q4-en modellen og teksten bygger på. | Malendring (opt-in): `QUARTERS['q4_residual']` – Q4 = årsmodellen minus rapportert Q1–Q3 – og `QUARTERS['preview_lines']` (EBIT rapportert vises). Modellens 2026E treffer 9M + Q4E på omsetning, EBIT og resultat via driverne. | Ferdig (opt-in). Neste: et eget `Q4E`-felt i rapportens forsideboks. |
| 3 | **Segmenter som starter på null.** ÖoB er konsolidert fra mai 2024 og nettbutikkene fra 2021; vekstradene i Hist/Model ga #DIV/0! (sjekk 13 = ERROR). | Malendring: vekstradene returnerer blank når forrige års verdi er null (`IFERROR(…,"")`). Verdiene der de finnes er uendret. | Ferdig. |
| 4 | **Sesongnetto gjeld.** Balansen 30. sep viser netto gjeld 1 402 (arbeidskapital bygget før jul); stubben verdsetter bare 9,6 % av 2026-kontantstrømmen, så Q4-frigjøringen ville falt bort (~NOK 4–5 per aksje). | Q4E-kontantstrøm minus stubben legges i EV-broen (`other_adj`, EST) og vises i en egen bro fra 30. sep til årsslutt; what-if uten den. | Et felt «kontantstrøm etter balansedagen» i Inputs, med egen linje i broen og forklaring. |
| 5 | **Interimsavsetningen.** «Provisions» 203,5 (39,8 ved årsskiftet) er ikke forklart; økningen er lik ni måneders skattekostnad. | Behandlet som kortsiktig gjeld i Q4-broen, oppført som ukjent. | – |
| 6 | **Scenarioene er historier per segment** (ÖoB legges ned i bjørnen), men scenariobryteren legger like store justeringer på alle segmenter og ville åpnet butikker i alle segmenter. | Historiene kjøres som what-if med fulle driverbaner (`whatif_europris.py`); bryterens pris/miks-justering er løst slik at den gir samme DCF-verdi som historien. | Scenariojustering per segment, og en «avvikling»-mekanikk (exit-kostnad som spesialpost i et prognoseår). |
| 7 | **`whatif_runs.py` har SATS-kjøringene hardkodet** (Elkems fil har fortsatt «No new clubs»). | Egen kjører for caset (`model_builder/whatif_europris.py`). | Kjøringene som data i casemodulen (`WHATIF`), slik at kjøreren er generisk. |
| 8 | **SOTP-tabellen i verdsettelsesdelen leser et format `sotp_runs.py` ikke skriver.** | SOTP-en vises i et eget dypdykk; `sotp_runs.py` sin fil heter `sotp_runs_europris.json` så den generiske tabellen ikke leser den. | Rett `rb_sections.valuation` til å lese `steps`. |
| 9 | **Lange verdier i nøkkeltabellene (kv) skalerte hele PDF-en ned.** `white-space: nowrap` på verdiene gjorde dokumentet bredere enn siden, og Chrome krympet alt (26 sider med liten skrift → 36 sider normal skrift da tekstene ble kortet ned). | Kortere `free_float` og `data_note`. | Tillat linjeskift i kv-verdier i disclosures og forsidens høyrekolonne; sjekk sidebredden i porten. |
| 10 | **Comps-arket har åtte faste peer-rader** (WACC-tabellen ble generalisert for Elkem, Comps ikke). | Åtte peers; Outlet, Pepco og Dollar Tree nevnt i teksten. | Comps-arket størrelse etter `len(PEERS)`. |

## 3. Andre observasjoner

- **Basisscenarioet for ÖoB lander på ~1 % EBIT, ikke ~3 %.** Pilottallene (+12,5 % salg, +2,5 pp bruttomargin) gir rundt 3 % bare hvis
  kostnadene står stille reelt. 2026 viste opex +6 % i SEK. Dette er den viktigste vurderingen i caset og står i case.md for Oscar.
- **Skatt:** selskapet har en balanseført skattefordel på NOK 113 mill. for svenske underskudd (AR25 note 11), men inntektsfører ikke nye.
  Den operative skattesatsen per år (22 % på Norge, ingen på Sverige) er løst i byggen; i bjørneåret med avviklingskostnader blir den
  negativ (Norge betaler skatt mens konsernet har negativ EBIT) – riktig, men uvant i en driverrad.
- **Tre segmenter for to rapporterte:** nettbutikkene er lagt som segment C (Norge – pure play) for å få en egen linje i SOTP; selskapets
  segment Norge = A + C.
- **Konsensus:** Yahoo har omsetning og EPS (5 analytikere); selskapet publiserer ingen. EBITDA/EBIT/utbytte «not available».

## 4. Hva malen bør få før neste detaljhandelscase (Kid)

1. Segment-EBITDA i arbeidsboken (punkt 1) – fjerner behovet for løste konserndrivere.
2. Inputs-felt for kontantstrømmen etter balansedagen (punkt 4) – alle sesongselskaper trenger det.
3. Generisk what-if-kjører med kjøringer som data (punkt 7) og scenario per segment (punkt 6).
4. Comps etter `len(PEERS)` og kv-tabeller som bryter linjer (punkt 9–10).

## 5. Etter komitégjennomgangen (29. november 2026)

Red-team-gjennomgangen (0 fatale, 9 store, 17 små funn) traff der den første versjonen var svakest: **oppsiden var diskonteringsrenten**,
ikke driften. Det som ble endret, og hva malen bør lære av det:

| Funn | Endring | Lærdom for malen |
|---|---|---|
| M1/M2 WACC | Beta fra de nordiske peerne regressert mot egne hjemmeindekser (median ugearet 0,855, mot 0,744 fra Yahoo-betaer for åtte peers); egen beta (0,62 / 0,42, R² < 0,1) vist som kryssjekk; internasjonale lavpriskjeder som memo. WACC 7,81 % → 8,35 %. | Malen tar Yahoo-betaer rått. Den bør ha en regresjonsrutine (indeks per land, vindu, SE) og vise Blume-justert ugearet kolonne (lagt inn som opt-in `beta_blume_column`). |
| M1 tesen | Forsiden sier nå at inntjeningen er under konsensus og at oppsiden er kapitalkostnaden; verdsettelsessammendraget har egne rader for egen handelshistorikk 2019–25 og DCF over WACC-valgene (opt-in `valuation_extra_rows`). | Porten bør flagge når DCF-oppsiden forsvinner ved +1 pp WACC samtidig som estimatene er under konsensus. |
| M3 peer-verdi | EV/EBIT LTM × 2026E og forward P/E × 2027E, nordisk sett; Clas Ohlsons EV gjenoppbygd med leie. 106,5 → 98,0. | Comps hadde ett år for alle multipler; opt-in `peer_year_by` lar P/E bruke forward. Rapportens peer-tabell og -diagram leser nå samme kolonner. |
| M4 inkonsistens | LFL-, bruttomargin- og opex-kjøringene går på segmentbyggen (ikke på arbeidsbokens faste/variable andeler). | En generisk what-if-kjører som tar driverbaner fra casemodulen (som `WHATIF_STORY`). |
| M5 RONIC | 12 % → 10 % (inkrementell avkastning negativ 2021–25). | – |
| M6 scenarier | Scenariobryteren starter i 2027E (opt-in `scenario_from_year2`) og er løst slik at den gir historiens DCF og 2027E-EPS – ett bjørne- og ett okse-kursmål. | Bryteren bør kunne starte etter første prognoseår som standard når 2026E er 9M + Q4E. |
| M7 drepekriterium | «ÖoB 2026 under −157» (5 mill. fra vårt eget estimat) erstattet med «under −180» og «H1 2027 dårligere enn H1 2026». | Porten kan sjekke at en terskel ikke ligger innen støy av eget estimat. |
| M8 ÖoB-opex | Riktig tall er ÖoBs egne +5,6 % i SEK (Q3 +9,7 %), ikke Norges +6,4 %. Q4E-opex +7 %; ÖoB lander fortsatt på ~1 % EBIT. | – |
| M9 / layout | Klipt sammendragsboks, «Source: Source:», desimalkomma, sidetall i kilder, lenker (opt-in `[tekst](url)` i md). | kv-tabeller med `nowrap` bør bryte linjer; diagrammenes snittetiketter overlapper siste søyle (ikke rettet – mal). |

Revisjonene viser første bygg (27. nov, ikke publisert) mot den gjennomgåtte utgaven (29. nov).
