# Lærdom fra Borr Drilling – første oljeservice-case og første case i USD (29. november 2026)

Spørsmålet var om malen holder for en gjeldstung riggeier som rapporterer i USD etter US GAAP, der verdien avgjøres av dagrater på
ledige riggdager, gjeldsbetjening og hva riggene er verdt – ikke av marginer og butikker. Svaret: rapporten bygges gjennom porten, men
bare fordi rigg-for-rigg-modellen, gjeldsplanen, covenant-testene, break-even og NAV ligger i Python i datamodulen (`borr_data.py`),
og fordi malen fikk ti små, generelle og bakoverkompatible endringer (lista i DECISIONS.md 2026-11-29). SATS-, EPR- og eksempeltestene
er uendret og grønne.

## 1. Det som passet

- **Segmentmodus** (volum × pris) passer når volumet er riggdager: segment A = dagrateinntekt (operative riggdager × inntekt per
  riggdag), B = bareboat og C = managementkontrakter som rene inntektslinjer (volum null). Rigg-opex i «COGS», G&A som fast kostnad.
- **Python-kopien av arbeidsboken** (Europris-mønsteret) gjorde at rigg-byggen, gjeldsplanen og arbeidsboken viser samme tall: verify_dcf
  og Python-kopien treffer Excel på tolv desimaler, og hver what-if lagrer kopiens verdi ved siden av Excels.
- **Porten, revisjonen og stresstestene** fanget det de skulle: B27 (gjeld > 4x krever et stressscenario), B20 (D/V-mål mot modellert),
  B18 (capex under avskrivninger i en ung flåte), A10 (veiledningen er EBITDA, ikke EBIT-margin – kan ikke testes).

## 2. Det som ikke passet – og hva som ble gjort

| # | Problem | Hva som ble gjort | Bør endres i malen |
|---|---|---|---|
| 1 | **«NOK» står hardkodet i ~400 celler og ~30 rapportetiketter.** | Én parameter: `MARKET['currency']`. `mb_core.put()` bytter «NOK» med valutaen i alle tekster og formler; rapportens siste pass (`rb_core.last_pass`) gjør det samme, og `[[NOK]]` i casetekst betyr ekte kroner (Oslo-kursen). | Ferdig (generelt). Neste: valuta i etikettene fra start, ikke som erstatning. |
| 2 | **Skatt på PBT passer ikke en kontraktør** som betaler skatt på omsetning/«deemed profit» der riggene jobber; renter på konsernnivå skjermer ingen skatt. Med PBT negativ ga malen skatteinntekt. | `ENGINE['tax_base']='ebit'`: skatt = EBIT adj. × sats, netto gjeld ruller uten rente-skatteskjold. Skattesatsen per år er løst som 4,2 % av omsetning / EBIT. | En egen «skatt i % av omsetning»-driver ville vært renere (bjørnehistorien gir urimelige satser når EBIT er nær null). |
| 3 | **Scenariobryteren slo også inn i 2026E** (som er 9M rapportert + Q4E). | `ENGINE['scen_from']=1`: justeringene starter i 2027E. | Ferdig. |
| 4 | **Endelig levetid.** Malens terminalverdi er en evig verdi-driver-formel; en riggflåte pensjoneres. | Valg: avvikling (run-off) – hver rigg til 35 år, ingen erstatning, RONIC = WACC. Den går inn som terminal-NOPAT (g = 0) gjennom en «økonomisk avskrivning» i 2033E som gjør NOPAT/WACC = nåverdien av avviklingen; kontantstrømmen 2033E er uendret. Kryssjekk: erstatning til nybyggpris gir USD ~1 per aksje. | En egen terminalmetode «finite life» i DCF-arket (antall år igjen, restverdi) i stedet for kalibrert avskrivning. |
| 5 | **Negativ egenkapitalverdi.** Bjørnescenarioet gav negativ verdi per aksje i bryteren og i sensitivitetstabellen. | `DCF!dcf_ps` = MAX(0, egenkapital)/aksjer, det samme i sensitivitetsformelen og verify_dcf (begrenset ansvar). Emisjonen i bjørnen er modellert eksplisitt (USD 200 mill. à -15 %). | Ferdig. |
| 6 | **Kursmål avrundet til nærmeste hele «krone»** – for en aksje på USD 4 gir det 2 eller 3. | `MARKET['round_to']` (0,1 her) og `MARKET['px_decimals']` for rapportens per-aksje-tall. | Ferdig. |
| 7 | **Spesialposter i prognosen** (Prospector 5-forsikringen over bokført verdi) hadde ingen inngang. | `BASE['special']` fyller de gule cellene. | Ferdig. |
| 8 | **Størrelsespremien i revisjonen** brukte markedsverdien i rapporteringsvalutaen mot NOK-tabellen (USD 1,3 mrd ble «NOK 1,3 mrd» → 2 %). | `audit.py` regner om med `META['fx']['nok_per_unit']`. | Ferdig. |
| 9 | **verify_dcf delte på null** for segmenter uten lokasjoner/volum (bareboat, management), og Checks-raden for utnyttelse i lokasjonsmodus ga #DIV/0! i stresstesten. | Samme IF som Model-arket; IFERROR i sjekken. | Ferdig. |
| 10 | **Rf-etiketten sa «Norwegian government bond».** | `WACC_INPUTS['rf_label'/'rf_note'/'erp_note']`. | Ferdig. |
| 11 | **Leie-etiketter** («EBITDA after leases», «pre-IFRS 16», «like-for-like», «new locations») i en US GAAP-case uten leie og butikker. | Casens `report['relabel']`-liste i rapportens siste pass. | Etiketter som følger `peer_lease`/`leases_q = 0` og `rev_mode = 1` automatisk. |
| 12 | **Gjeld, covenants, break-even, NAV** finnes ikke i arbeidsboken. | Alt i `borr_data.py` (`_debt`, `breakeven`, `NAV`, `returns`) og vist som tabeller i dypdykkene. | Et gjeldsark (instrument for instrument, amortisering, covenant-tester) og et NAV-ark for kapitalintensive caser. |
| 13 | **Fagfellemultipler på bunnårets EBITDA** gir en verdi nær null for en så belånt egenkapital (median 7,9x × 290). | Holdt på husregelen (70 % DCF / 30 % fagfeller); NAV er kryssjekk; «100 % DCF» er en what-if (fortsatt SELL). | Vurder NAV som eget ben for eiendels-tunge caser, og «mid-cycle EBITDA» som input til fagfelleverdien. |
| 14 | **What-if-kjøreren** er fortsatt per case. | `whatif_borr.py`; rigg-byggens driverbaner skrives inn, og kopiens verdi lagres ved siden av. | Kjøringene som data i casemodulen (samme ønske som Europris). |

## 3. Andre observasjoner

- **Veiledning vs bygg:** rigg-byggen med 45 % av ledige dager i arbeid (2026-tempoet) gir 2027-EBITDA ~311 mot veiledet ~290; vi tok det
  laveste. Utnyttelsen av ledige dager ble løst mot veiledningen (41 %). Dette er den viktigste vurderingen, og den står i case.md.
- **Opex per riggdag:** ledelsen sier 55–60 tusen «going forward»; rapportert opex for 2025 og 2026 gir ~64 og ~75 tusen (DERIVED, med
  inaktive rigger, refunderbare kostnader og kredittap trukket ut). Modellen bruker 75 – og what-if ±5 %.
- **Dagrater per rigg finnes ikke offentlig.** Alle rater er EST med begrunnelse; selskapets snitt (128 på nye kontrakter i 2026, ~137 på
  2027-dekningen) er rammen.
- **Prisen ≈ sannsynlighetsvektet verdi:** 25/50/25 gir ~USD 4,1 mot kurs 4,17 – markedet priser oksehalen, basen ligger under.

## 4. Hva malen bør få før neste oljeservice-case (Odfjell Drilling, DOF, TGS)

1. Et gjeldsark med instrumenter, amortisering, covenant-tester og likviditet per scenario (punkt 12).
2. Terminalmetode for endelig levetid (punkt 4) og NAV som valgfritt verdiben (punkt 13).
3. Skatt i % av omsetning som egen driver (punkt 2).
4. Automatiske etiketter for caser uten leie og uten lokasjoner (punkt 11).

## 5. Etter gjennomgang 1 (30. november 2026)

- **Kursmålet bygget på midtscenarioet, ikke forventningen.** For en 7x-belånt egenkapital (en opsjon på flåten) er forventningsverdien noe annet enn
  verdien i midtscenarioet. Malen fikk to opt-in-felt (`MARKET['pw_uplift']`, `MARKET['peer_ext']`) slik at DCF-benet kan være sannsynlighetsvektet og
  fagfellebenet beregnet utenfor Comps-arket; rapporten leser casets egne scenarioverdier (`SCENARIO_VALUES`). **Malen bør få:** sannsynlighetsvektet
  DCF som valgbart mål-ben i selve arbeidsboken, og scenarioverdier fra rigg-/segmentbyggen i stedet for bryteren.
- **Fagfellebenet på feil basis:** etterslepende multipler på et bunnår gir nær null for en belånt egenkapital. Regel: én basis (etterslepende på
  etterslepende, eller fremtidig på fremtidig), undergrupper som faktisk ligner, og NAV som kryssjekk.
- **Skatteskjold i WACC** når casen selv sier at renter ikke skjermer skatt: `WACC_INPUTS['tax_shield']=0`.
- **Opex må avstemmes mot rapportene** kvartal for kvartal (refunderbare kostnader, kredittap, amortisert mobilisering, ledige og bareboat-rigger) før
  et tall brukes – ledelsens tall uten oppgitt grunnlag er ikke en kilde for basen.
- **Scenarier:** symmetriske på driverne, bjørnen skal jobbe færre dager enn basen hvert år, emisjoner prises til scenarioets egen verdi, oksen utvannes.
