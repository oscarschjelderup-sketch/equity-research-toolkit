# Lærdom fra Norwegian Air Shuttle – første flyselskap i verktøykassen (29. november 2026)

Spørsmålet var om malen (et FCFF-arbeidsark med lokasjons- eller segmentmotor, leie som driftskostnad) holder for et flyselskap med en
ordrebok på NOK 43 mrd, et usikret drivstoffår foran seg og et oppkjøp som lukkes etter balansedagen. Svaret: arbeidsboken bygges og
sjekkene går gjennom, men bare fordi selve flyselskapsøkonomien (ASK × enhetsinntekt, drivstoff per tonn, flåten, NLTG) ligger i Python i
`norwegian_data._build()`, og arbeidsboken får konserndriverne den impliserer – samme grep som i Europris. Seks små malendringer var
nødvendige; alle er valgfrie (slår bare inn når casemodulen setter nøkkelen) og SATS, Elkem, Europris og eksempelet er uendret (testene grønne).

## 1. Det som passet

- **Segmentmodus** (volum × pris per segment) passer flyselskap godt når volum = ASK og «pris» = inntekt per ASK. Kostnadslinjene tas som
  andel av omsetningen fra enhetsbyggen (faste andeler = 0), slik at enhetskostnadene ligger i Python og ikke dobbelt i arbeidsboken.
- **Én leiebasis** (FCFF etter leiebetalinger, netto gjeld uten leie, beta avgiret med gjeld uten leie) holdt hele veien – men den er ikke
  nøytral her: med leie som gjeld blir verdien lavere (kryss-sjekk i rapporten). Når leien (IBR 6,9 %) er billigere enn WACC (8,6 %), betyr
  valget av basis og av finansiering (eid vs salg-og-tilbakeleie) mye. Det må stå på verdsettelsessiden.
- **Porten, revisjonen, stresstestene og what-if-filen** fungerte; replikaen i Python treffer arbeidsboken.

## 2. Det som ikke passet – og hva som ble gjort

| # | Problem | Hva som ble gjort | Bør endres i malen |
|---|---|---|---|
| 1 | **Et segment som starter i et prognoseår.** NLTG konsolideres fra 2027E; segmentmodus multipliserer fjorårets omsetning (null) og kan aldri starte. | Malendring: valgfri `MARKET['seg_entry']` → Inputs `seg_entry_c` og omsetningsformelen bruker den i inngangsåret; `verify_dcf.py` håndterer null volum og inngangsåret. | Ferdig (opt-in). |
| 2 | **Oppkjøp som lukkes i første prognoseår** (kontant + aksjer, netto kontanter overtatt). Malen hadde bare «egenkapital hentet». | Malendring: valgfri Inputs `acq_fc1` (vederlag − netto kontanter → goodwill og netto gjeld; aksjedelen motposteres av `eq_issue`), kontantstrømlinjen «Acquisitions». | Ferdig (opt-in). Neste: oppkjøpte leieforpliktelser og NWC som egne linjer. |
| 3 | **Aksjer utstedt ved årsslutt** skal være med i verdien per aksje, men ikke i årets EPS. | Malendring: valgfri `shares_issue_ye1` – 2026E EPS på dagens aksjer, fra 2027E og i verdsettelsen med de 300 mill. | Ferdig (opt-in). |
| 4 | **Spesialposter i prognosen** (ETS-tapet, valutagevinster i 9M 2026) kunne ikke legges inn – 2026E rapportert EBIT ville ikke blitt 9M + Q4E. | Malendring: `BASE['special']` (valgfri) fyller prognoseraden. | Ferdig (opt-in). |
| 5 | **Scenariobryteren endret også 2026E** (9M er rapportert). | Malendring: `ENGINE['adj_from']` – justeringene starter i 2027E. Standard 0 (uendret for andre caser). | Ferdig (opt-in); bør være standard 1 når første prognoseår er 9M + Q4E. |
| 6 | **Leie/avskrivningslinjen** blander RoU-avskrivning, vedlikeholdsavskrivning på leide fly, eide fly, korttidsleie, kjøpsgevinster og forsinkelseskompensasjon. | Splittet fra notene (AR23 s. 87/90, AR25 s. 144/147); vedlikehold på leide fly og RoU-avskrivning over avdrag i driftskostnadene, slik at EBIT adj. = EBIT − spesialposter − leierenter i både historikk og prognose. | En «flyleie»-blokk i Hist: RoU, vedlikehold, eide, korttid, gevinster. |
| 7 | **Sesongbasert netto gjeld:** forskuddsbetalinger (ATSL 5,9 mrd) bygges opp til 30. sep og løses opp i Q4. | Q4-broen fra 30. sep i Python; 2026E NWC løst så arbeidsbokens årsslutt-gjeld = broen; Q4-kontantstrøm minus stubben i EV-broen. | Inputs-felt «kontantstrøm etter balansedagen» (samme ønske som Europris). |
| 8 | **Skattemessig underskudd** gir lav kontantskatt i årevis, mens P&L-skatten er 22 %. | NOPAT til 22 %; nåverdien av underskuddet (bare norsk del, realiserbar verdi) i EV-broen. | Et felt for skatteposisjon i broen med egen linje. |
| 9 | **Terminalmarginen** måtte begrunnes, ikke arves fra siste prognoseår. | Enhetsinntekten 2031–33E konvergerer lineært til en uttalt terminalmargin (6 % IFRS 16 for flyselskapet). | En terminalmargin-driver med kildefelt (overstyringen finnes, men slår ikke ut i scenariobryteren). |
| 10 | **`whatif_runs.py` har SATS-kjøringene hardkodet.** | Egen kjører (`whatif_norwegian.py`) med historiekjøringer som skriver hele driverbaner og sjekker mot replikaen. | Kjøringene som data i casemodulen. |

| 11 | **Porten avviser en HOLD nær virkelig verdi.** «Case gate» krever minst 10 % mellom DCF og kurs; her er DCF 13,9 mot 13,24 (+4,9 %). Husregelen sier «ingen case» – riktig, men da finnes ingen rapport å diskutere. | Ingen justering. Malendring: `build_report.py --draft` bygger rapporten likevel med et rødt «gate failed – draft»-banner på side 1 og skriver gate.json som vanlig. | Avgjør om en HOLD-case uten avstand skal kunne publiseres som «ingen case»-notat. |
| 12 | **Rapportens tabeller var låst til lokasjonsmotoren** («new locations», «like-for-like», «capex per new location»). | Valgfrie nøkler i rapporten: `growth_labels`, `driver_rows`; `QUARTERS['report_date']` når andre hendelser kommer før kvartalsrapporten. | Etiketter etter `rev_mode` som standard. |
| 13 | **Selskapets EPS trekker fra renter på evigvarende obligasjoner** (egenkapital). Å legge dem på minoritetslinjen utløste revisjonens B24 (minoritet uten fradrag). | Vektet aksjeantall i historikken; arbeidsbokens EPS er 1–8 % over rapportert, notert. | En linje for hybridrenter i Hist. |

| 14 | **Stresstesten bytter alltid til den andre inntektsmotoren** – for et flyselskap i segmentmodus gir lokasjonsmodus en utnyttelsesfeil (ASK per fly mot historisk topp) som ikke betyr noe for caset. | Rapportert som feil i gate.json, ikke skjult. | La casen markere at den andre motoren ikke gjelder (f.eks. `ENGINE['modes']=(1,)`). |

## 3. Andre observasjoner

- **Peer-betaer:** åtte peers regressert ukentlig mot hjemmeindeksen (n = 260) gir rå beta 1,17–1,78; Norwegians egen beta er 0,38 med R² 1 % – ubrukelig, vist ved siden av.
- **Peer-multipler:** Yahoos trailing-tall er ujevne for flyselskaper (easyJet 73x EV/EBIT på sesongbasert EBIT, Jet2 med kundekontanter i «cash»): et tydelig fornuftsintervall (2–25x, P/E 0–50x) trengs.
- **Ti års marginhistorikk for peers** finnes ikke gratis i en tabell – den ble samlet fra årsrapportene (examples/NAS/data/peer_margins.json).
- **Finansieringsvalget for flyene** (50 % eid / 50 % salg-og-tilbakeleie) flytter verdien mer enn WACC ±1pp. Det er en vurdering for Oscar, ikke et faktum.
- **Prospektet for NLTG** kunne ikke hentes (norwegian.com svarer 403); proformatall er ikke brukt.

## 4. Hva malen bør få før neste flyselskapscase

1. En flåte- og ordrebokblokk i arbeidsboken (leveranser, eid/leaset, avskrivningsliv, leierate) i stedet for at alt ligger i Python.
2. Drivstoffdekk som egen arbeidsbokseksjon (forbruk per ASK, jetpris, sikring, tillegg per tonn) – i dag løses det til en COGS-andel.
3. En terminalmargin-driver som scenariobryteren respekterer.
4. Inputs-felt for kontantstrøm etter balansedagen og for skatteposisjon.
5. Generisk what-if-kjører med kjøringer som data.


## 5. Etter gjennomgangen 30. november 2026

- **Et oppkjøp må måles mot prisen og mot børsmultiplene, ikke bare mot DCF-en.** En DCF med RONIC = WACC kapitaliserer en turoperatørs EBITA til
  ~10x; børsen priser turoperatører til 5–9x inntjening. Rapporten må vise vår verdi, prisen og børsens verdi side om side, og «kjøpsnøytral» verdi.
- **Leie som driftskostnad er ikke finansieringsnøytralt.** Diskonteres husleie (gjeldslik) med WACC, blir salg-og-tilbakeleie «gratis verdi». Malen
  bør få en kapitalisert modus (leie som gjeld, forpliktelser rullet frem kohort for kohort); inntil da må WACC-en ha en beta for selskapets egen
  leiebyrde, og eid/leaset-hva-hvis må kjøres på kapitalisert basis.
- **Sluttmarginen skal opptjenes.** Å tvinge enhetsinntekten mot en mål-margin gjør drivstoff- og kostnadsfølsomhetene meningsløse etter 2030.
- **Scenariobryteren i en arbeidsbok med alle kostnader som andel av omsetningen** kan ikke bruke en prisjustering (kostnadene skaleres med); den må
  bruke en kostnadsandel – merket som løst plugg.
- **Kursmålet nær en linje** må vises urundet med avstanden til linjen.
- **Omvendt DCF utenfor rutenettet.** Når kursen ligger langt over verdien, finnes ingen vekst i Sensitivity-tabell 5 som gir kursen; `case_gate.py`
  krever både margin og vekst og feiler da selv om marginen er løst (+1,5pp avstand). Malen bør godta en eksplisitt uløsbar vekstdriver når marginen er
  løst og avstanden er ≥1pp (samme prinsipp som Elkem fikk for terminalvekst) – ikke endret her.
