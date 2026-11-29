# Borr Drilling – forståelse før modellen (27. november 2026)

Skrevet før `borr_data.py` bygges, parallelt med at regnskapstallene samles inn (`KILDER.md` skrives av kollegaen). Denne siden
har sin egen kildeliste nederst. **F** står for Borrs egne dokumenter, **K** for konkurrenter og riggmarkedet, **T** for
transaksjoner, **M** for makro og olje og **N** for nyhetsoverskrifter (bare tittel, lenke og dato). Alle kilder ble lest
27. nov 2026. **EST** betyr at jeg har regnet det selv, med inputene oppgitt. Betalte riggdatabaser (Westwood/RigLogix, Esgian,
Clarksons, S&P Petrodata) er ikke brukt direkte; tall derfra står bare der et selskap eller en publikasjon siterer dem, og da er
dokumentet oppgitt. Det er en analyse for et case-studium, ikke personlig investeringsrådgivning. Oscar har sett på aksjen i en
annen sammenheng (studentkonkurranse); det har ikke styrt utvalget her, og begge sider av debatten er lagt fram like grundig.

## Rettelser etter kontroll mot primærkildene (29. nov 2026)

Siden ble kontrollert mot tallpakken (`tallpakke.md`) og selskapets egne dokumenter før modellen ble bygget. Der de to sprikte, vinner
selskapets dokument. Rettet nedenfor (den opprinnelige teksten ligger i `_work/FORSTAAELSE_orig_20261127.md` i analysemappen):

1. **Covenanten er «springing».** Gjeldsgradstesten (maks 7,0x til 2027, 6,0x fra 2028; midlertidig 8,0x til 31. mar 2028) testes bare
   når RCF-lån fratrukket kontanter overstiger 40 % av rammen (amended SSRCF, Ex 4.2 til 6-K 12. aug 2026, klausul 26.2). RCF-en var
   ubenyttet 30. sep 2026, så den ble ikke testet. Det som alltid testes: rentedekning (1,5x, midlertidig 1,2x), likviditet ≥ USD 30 mill.,
   bokført egenkapitalandel ≥ 20 % (25,0 % per 30. sep) og sikkerhetsverdi ≥ 500 % av RCF-rammen.
2. **Innsidekjøpene er større enn først oppgitt.** Drew Holdings (Trøim) kjøpte 22 850 000 aksjer for USD 91,5 mill. mellom 13. aug og
   24. nov 2026 (snitt 4,004), blant annet **9 000 000 aksjer à USD 3,3835 den 20. nov** (USD 30,5 mill.); beholdning 50 117 808 aksjer ≈ 16,2 %
   (Form 4, 25. nov 2026; NewsWeb 687122/687330). Kildene er børsmeldingene og SEC-skjemaene, ikke aggregatorsidene (F12 er fjernet).
3. **Svake kilder kontrollert:** Brent-kurven fra en sekundær markedsrapport (M4) er erstattet med sluttkurser for NYMEX Brent-kontraktene
   27. nov 2026 (Yahoo Finance, børsavledet) og EIA (spot RBRTE og STEO 10. nov 2026). Wikipedia-kronologien (M5) er erstattet med
   overskrift + lenke fra store nyhetskilder der datoen kunne bekreftes (28. feb, 2.-4. mar, 8. mar, 8. apr 2026); resten er tatt ut.
   Westwood-tallene for nybyggkost (USD 250-300 mill., 200-230 tusen/dag; sekundær, 2023) er tatt ut: den siste nybyggprisen i en
   primærkilde er Vali/Var, USD 159,9 mill. per rigg i sluttbetaling (Borr 20-F 2024; en gammel kontrakt). Kostnadstallene fra Q3-samtalen
   (F2) er bekreftet mot transkripsjonen (Investing.com, 19. nov 2026) – den er en sekundær gjengivelse av ledelsens ord.
4. **Konverteringskursene er kjent:** 2033-konvertibelen ~USD 8,00 (37,5 mill. aksjer), 2028-konvertibelen USD 6,9376 (6,4 mill. aksjer)
   (Q3 2026 note 17; 6-K 15. apr 2026).

## 0. Selskapet i én setning, og hva som er nytt

Borr Drilling er en ren jack-up-borekontraktør (grunt vann, typisk < 400 fot) med **28 heleide moderne rigger, alle bygget etter
2008**, pluss **fem rigger eid 50/50** i BC Ventures i Mexico. Selskapet rapporterer i USD, er notert på NYSE (primær) og ble
oppgradert fra Euronext Growth til hovedlisten på Oslo Børs 21. mai 2026 [F1; F3 s. 4]. 2026 har endret selskapet mer enn noe år
siden newbuild-programmet:

| Dato | Hendelse | Kilde |
|---|---|---|
| Jan 2026 | Kjøpte fem rigger fra Noble for USD 360 mill. (≈210 kontant + 150 selgerkreditt); flåten fra 24 til 29 | F6; T1 |
| 23. mar / 29. jul 2026 | BC Ventures (50/50 med den meksikanske partneren) kjøpte fem rigger fra Fontis (Paratus) for USD 287 mill., finansiert med 237 mill. ikke-regress selgerkreditt (forfall jan 2029) og 25 mill. fra hver partner | F3 s. 4; T2 |
| Apr 2026 | USD 300 mill. 3,50 % konvertibel 2033; 195,2 mill. av 2028-konvertibelen kjøpt tilbake | F3 s. 4 |
| Jun 2026 | USD 2 035 mill. nye sikrede obligasjoner (1 100 à 8,75 % 2032 og 935 à 9,00 % 2034) erstattet 10,0 % 2028 og 10,375 % 2030; tap ved innfrielse USD 176,3 mill. i Q2; RCF økt til 250 mill. | F3 s. 1, 4 |
| 21. mai 2026 | Hovedliste Oslo Børs | F3 s. 4 |
| Sep 2026 | Solgte 51 % i Perfomex-JV-ene til den lokale partneren mot en fordring på USD 8,7 mill. (fire kvartalsvise avdrag fra 31. mar 2028, 9 % rente); Galar, Gersemi og Njord går nå på bareboat til Pemex-siden | F1 (ex99-2) |
| 24. okt 2026 | **Prospector 5 sank utenfor Gabon** under forlasting for BW Energy; 115 om bord, fire omkom og én er savnet; erklært totalhavari. Forsikret verdi (H&M) USD 200 mill., betaling forfalt 24. nov 2026; bokført verdi ~USD 95 mill.; ikke loss-of-hire-forsikring; kontrakt (rest ~USD 45 mill.) bortfalt | F1; F2 |
| 18. nov 2026 | Q3: inntekter 263,1, justert EBITDA 78,9 (+80 % k/k), nettotap 38,7. Veiledning: Q4 «broadly in line» med Q3, 2027 omtrent som 2026, Q1 2027 lavere og «strong ramp-up» i Q4 2027 | F1 |
| 20. og 24. nov 2026 | Drew Holdings (Trøim) kjøpte 9 000 000 aksjer à USD 3,3835 og 1 000 000 à 3,94; 22,85 mill. aksjer siden 13. aug, nå ~16,2 % | NewsWeb 687122/687330; Form 4 25. nov |

Konsekvensen for analysen: 2026 er et **overgangsår** (rigger mellom kontrakter, Odin-oppstart i USA, Midtøsten-krigen,
refinansiering). LTM-EBITDA er USD 316 mill. (EST: Q4 25 105,2 + Q1 88,5 + Q2 43,8 + Q3 78,9 [F5; F4; F3; F1]); 2026E er ~USD 290
mill. (EST, Q4 = Q3 etter veiledningen). 2025 (USD 470 mill. justert EBITDA [F5]) er nærmere et normalår for flåten før kjøpene.
Modellen bør bygge på **riggdager × dagrate** per rigg, ikke på 2026-tallet som base.

## 1. Forretningsmodellen – hva en jack-up-kontraktør selger

**Produktet.** Borr leier ut en rigg med mannskap og tar betalt per dag («dayrate»). Kontraktene løper typisk fra to måneder til
fire år [F6, risikofaktorer]. Mønsteret i bransjen (Valaris' 10-K beskriver det samme [K1]): full rate når riggen jobber, redusert
rate ved reparasjon/vær/venting innenfor grenser, **null rate** når grensene overskrides; mobilisering betales som engangsbeløp
eller via dagraten og inntektsføres over kontrakten; noen kontrakter har kostnadsjustering. Borr regner «Dayrate Equivalent
Backlog» inkl. mobiliseringsinntekter, bareboat omregnet til dagrateekvivalent og JV-backlog [F3 fotnote 2].

**Kontrakttyper i Borrs bok:**
- **Borekontrakt (operert):** hoveddelen; dagrateinntekt 2025 USD 906,7 mill. av 1 020,8 [F6].
- **Bareboat:** riggen leies ut uten mannskap (Pemex-siden i Mexico via JV-er, Arabia I til Petrobras, Bestla til Noble/Eni):
  USD 78,2 mill. i 2025 og 95,9 mill. i 9M 2026 – lavere inntekt, men nesten ingen driftskostnad hos Borr [F6; F1].
- **Management-kontrakter:** USD 35,9 mill. i 2025 [F6].
- **Opsjoner:** ofte «unpriced» (Hild i Nigeria: 365 dager fra andre halvdel av Q1 2027 + 12 mnd uprisett opsjon; Vali i Libya:
  to 45-dagers uprisede opsjoner) [F1]. Uprisede opsjoner er ikke backlog og gir ingen prisbeskyttelse.
- **Oppsigelsesrett:** kompensasjonen ved førtidig oppsigelse dekker «typisk» 50–100 % av gjenstående dager; noen kontrakter kan
  sies opp uten betaling [F6]. Eksempel: Perfomex' oppsigelse av fem kontrakter i 2024 utløste USD 35,0 mill. (USD 7,0 mill. per
  rigg) [F6]. Suspensjon (Aramco 2024, Midtøsten 2026) er normalt ikke oppsigelse – riggen står uten rate.

**Flåten (20-F per 17. mar 2026 [F6]):** 29 rigger, snittalder 9,4 år; fire var varmstablet (Freyja, Hild, Sif, Var). Etter
Prospector 5 er det 28 heleide. Per Q3-rapporten er 25 av 28 kontrahert eller forpliktet: 6 Sørøst-Asia, 4 Midtøsten/Nord-Afrika,
5 Vest-Afrika, 3 Europa, 7 Amerika [F1].

| Rigg | Bygget | Sted / kunde (mar 2026) |
|---|---|---|
| Arabia I / II / III | 2020 / 2019 / 2013 | Brasil Petrobras (bareboat) / UAE Bunduq / Saudi-Arabia Aramco |
| Bestla, Joro | 2008, 2008 | Nederland Eni (bareboat til Noble) / Tyskland Siemens |
| Forseti, Groa | 2013, 2018 | Qatar (QatarEnergy LNG / QatarEnergy) |
| Galar, Gersemi, Njord | 2017, 2018, 2019 | Mexico, Pemex-siden (bareboat etter Perfomex-salget); Galar og Gersemi forlenget to år til mai 2030 [F3] |
| Gerd, Grid, Natt, Norve | 2018, 2018, 2018, 2011 | Elfenbenskysten Foxtrot / Angola Halliburton / Nigeria SNEPCO / Gabon Vaalco |
| Gunnlod, Thor, Idun, Mist, Skald | 2018, 2019, 2013, 2013, 2018 | Vietnam (HLHV, PVEP) / Thailand (PTTEP, Valeura, Medco) / Malaysia |
| Saga | 2018 | Brunei Shell |
| Odin | 2013 | USA (to brønner, så Cantium) – oppstart forsinket, USD 22,5 mill. opex i Q2 [F3] |
| Prospector 1 | 2013 | Nederland ONE-Dyas til apr 2027 |
| Ran | 2013 | Mexico Eni, forlenget 15 mnd til des 2027 [F1] |
| Vali, Var | 2024, 2024 | Libya Mellitah til sep 2027 / Singapore varmstablet |
| Hild, Freyja, Sif | 2020, 2014, 2013 | Hild fått Nigeria fra Q1 2027 [F1]; Freyja og Sif stablet per mar 2026 |
| ~~Prospector 5~~ | 2014 | Sank 24. okt 2026 |

**Newbuild-historikk.** Mai 2018: avtale med Keppel FELS om fem premium jack-ups for ~USD 742,5 mill. (≈USD 148,5 mill. per rigg,
EST) [T6]. Vali ble levert i aug 2024, ett år før plan, og Var som den femte og siste i 2024 [N1]. **Ingen gjenværende newbuild-
forpliktelser** er nevnt i 20-F eller Q3 [F6; F1]. Største kunder 2025: Eni, PTTEP, Irish Energy Drilling Asset DAC og Saudi Aramco,
til sammen 45 % av dagrateinntektene [F6].

**Kostnaden per riggdag (det selskapet oppgir):**

| Post | Nivå | Kilde |
|---|---|---|
| Opex per opererende rigg | USD 55–60 tusen/dag «going forward» | F2 (Q3-samtalen) |
| Stablet rigg | ~USD 15 tusen/dag kaldstablet, 25–35 tusen varmstablet | F2 |
| G&A | USD 50,4 mill. (2025); 41,3 mill. 9M 2026 → ~55 mill./år (EST) | F6; F1 |
| Vedlikeholds-/SPS-capex | ~USD 50 mill. 2026, ~USD 90 mill. 2027 (flere SPS), eks. flytting, reaktivering og JV | F2 |
| Renter | ~USD 200 mill. i 2027 | F2 |
| Avdrag | 5 % av opprinnelig hovedstol per år på 2032/2034-obligasjonene, à 102,5 %, halvårlig fra juli 2027 (≈USD 104 mill./år, EST) | F3 s. 4 |
| Skatt | USD 40,9 mill. (2025), betalt 28,1 mill. 9M 2026 | F6; F1 |
| Midtøsten-tillegg | Forsikring +USD 2,2 mill. og drivstoff +5,1 mill. i Q2 (k/k); «elevated» fremover | F3 s. 3; F2 |
| Reaktivering | Bransjeanslag USD 5–15 mill., i enkelte tilfeller opp mot 40 mill. (sekundærkilde) | K19 |

**Kontant break-even-dagrate per arbeidende rigg (EST).** Inputs: 28 rigger × 365 = 10 220 riggdager. G&A 55 → 5,4 tusen/dag;
capex 90 → 8,8; skatt 40 → 3,9; renter 200 → 19,6; avdrag 104 → 10,2; opex 57,5 (midtpunkt). Ledige rigger koster 25 tusen/dag.

| Utnyttelse av flåten | Dekker drift, G&A, capex, skatt | + renter | + renter og avdrag |
|---|---|---|---|
| 100 % | ~USD 76 tusen | ~95 tusen | ~105 tusen |
| 90 % | ~80 tusen | ~102 tusen | ~113 tusen |
| 80 % (ledelsens 2027-bilde) | ~86 tusen | ~111 tusen | **~124 tusen** |

Formel: opex + (faste kostnader)/u + 25 × (1 − u)/u. Forenklinger: bareboat-riggene har nesten ingen opex hos Borr (trekker
break-even ned), mobiliseringskostnader og reaktivering er utelatt (trekker opp). Sammenligning: 2027-dekningen (52 %) er prisert
til **~USD 137 tusen/dag**, 2026-dekningen til ~133 tusen [F2]. Marginen over full gjeldsbetjening er altså ~USD 13 tusen/dag
(~10 %) ved 80 % utnyttelse – tynn, og det er hele caset i ett tall.

## 2. Jack-up-markedet

**Flåten og utnyttelsen (dated points):**

| Dato | Tall | Kilde |
|---|---|---|
| 30. sep 2018 | Jack-ups bygget etter 2010: 78 % utnyttelse | N2 (Borr sitert) |
| Mar 2019 | Moderne jack-ups 83 % | N2 |
| Q2 2024 | Moderne ~95 % (før justering for Aramco-suspensjonene) | N3 (Borr Q2 2024-samtalen, sekundær) |
| 31. des 2025 | Global flåte **494 jack-ups**, 29 % eldre enn 40 år; utnyttelse ~89 % | K1 s. 55 |
| 2025 snitt | Markedsført utnyttelse 90,2 % (S&P), des 2025 90,0 % | K13 (sekundær) |
| 18. feb 2026 | Kontrahert markedsført premium ~90,3 % | F5 |
| 31. mar / 30. jun 2026 | Globalt 87,9 % / 87,4 %; moderne (bygget etter 2000) 90,1 % per 30. jun | F3 s. 5 (Petrodata) |
| 30. sep 2026 | Globalt **89,4 %**, moderne **92,5 %**; 93,2 % per 18. nov | F1 (Petrodata) |
| Q3 2026 | ~20 moderne jack-ups «truly available» globalt | F2 (ledelsen) |
| Mar 2026 | Midtøsten har 156 jack-ups = 27 % av verdensmarkedet (VesselsValue) | K15 (sekundær) |

Antall moderne rigger totalt, antall markedsførte og kontraherte i absolutte tall: **ikke tilgjengelig** gratis. Serien 2020–2023
finnes i Borrs kvartalsrapporter, men er ikke hentet i dag.

**Ordrebok og erstatningskost:**
- **11 newbuilds** under bygging, ~2,5 % av den markedsførte flåten (→ markedsført flåte ~440, EST); «few expected to join soon»
  [F1]. Esgian (sep 2026): bare to er reelt under bygging (Kingdom 3 og 4 for ARO/Aramco), ni er nesten ferdige uten kontrakt og
  tre står uferdige [K11].
- **Pris for nybygg:** den siste prisen i en primærkilde er Borrs sluttbetaling for Vali og Var, USD 159,9 mill. per rigg inkl. 12,5 mill.
  for raskere levering (20-F 2024; en kontrakt fra før 2017). Ingen ny verftskontrakt med pris er funnet for 2025–2026 – **ikke
  tilgjengelig**. (Westwood-anslaget på USD 250–300 mill. fra 2023, gjengitt i sekundærkilder, er tatt ut.) Modellen regner selv ut
  dagraten et nybygg til 159,9 mill. trenger for å tjene WACC: ~USD 156 tusen ved 85 % utnyttelse.
- **Referanser:** Borr betalte ~USD 148,5 mill. per rigg i 2018-avtalen (EST) [T6]; ARO/Aramco priser nybyggkontrakter slik at
  byggekostnaden betales tilbake på seks år på EBITDA-basis [K1].
- **Attrition:** åtte jack-ups ble pensjonert i 2025 (per 8. des 2025), og 74 jack-ups hadde vært ledige i ≥ ett år (Westwood) [K12].
  Valaris solgte VALARIS 102 og 145 til opphugging i des 2025 [K1].

**Dagrater 2019–2026 (offentlige utsagn):**

| Tidspunkt | Datapunkt | Kilde |
|---|---|---|
| 2019–2021 | Ikke hentet (finnes i Borrs kvartalsrapporter) | – |
| Q1 2022 | Borrs tildelinger hittil i 2022: 4 232 dager, USD 487,4 mill. → ~USD 115 tusen/dag (EST) | F11 |
| Q3 2023 | Tolv nye forpliktelser i 2023 til implisitt snitt USD 161,5 tusen; Skald 15 mnd à 165 tusen; 2024-dekning ~132 tusen | F10 |
| 2024 / 2025 | Valaris' jack-ups: snitt daglig inntekt USD 121 / 138 tusen; ARO 104 / 113 tusen | K1 s. 58 |
| Q2 2025 | Shelf Drilling (eldre flåte): snitt USD 96,7 tusen, effektiv utnyttelse 78 % | K9 |
| Q4 2025 | Borr: flere rigger inn på kontrakter til «reduced dayrates» | F5 |
| Mai–nov 2026 | Valaris: INEOS 115/125 tusen (Nordsjøen), Emperor Energy 165 tusen (Australia, én brønn), 135 tusen (aug-rapport) | K2; K3 |
| Q3 2026 | Noble (CJ70, ultra-harsh Norge): snitt 207,7 tusen, «leading edge» 230–300 tusen | K5 |
| Q3 2026 | Borr: Vest-Afrika typisk 140–160 tusen; Sørøst-Asia «competitive pricing pressure»; 2026-dekning ~133 tusen, 2027 ~137 tusen | F2 |

Lesning: moderne benign-rater toppet rundt **USD 160–165 tusen** i 2023, falt tilbake gjennom 2024–2025 (Aramco-rigger som søkte
arbeid andre steder) og ligger nå på **130–160 tusen** avhengig av region. Ingen offentlig indeks («leading edge» per region) er
tilgjengelig uten Petrodata/RigLogix.

**Saudi Aramco-suspensjonene (2024) – hva skjedde med riggene:**
- Aramco suspenderte **over 30** jack-ups fra 2024 (Borr) / 33 rigger = 8 % av markedsført flåte (Valaris) / 36 fra apr 2024
  (MarineLink-sitat) [F6; K1; K14].
- Per mar 2026 regnet Borr at bare **fire** av dem fortsatt var i den moderne konkurranseflåten; resten var absorbert globalt eller
  gjeninnleid av Aramco [F6, via K14-oppsummering]. 21 var redeployert til andre regioner innen Q3 2025 (MarineLink) [K14].
- Valaris fikk VALARIS 143, 147 og 148 tilbake fra ARO i 2024 og stablet dem – de er fortsatt stablet per 2. nov 2026 [K1; K2].
- Aramco kalte tilbake sju tidligere suspenderte rigger for oppstart i 2026 [K1]; Arabian Drilling fikk to tilbake fra Q1 2026
  «at prevailing market dayrates» [K14].
- Fem ARO-eide rigger fikk treårige forlengelser fra okt 2026 [K2].

**Mexico/Pemex:**
- Pemex skyldte leverandører USD 23,2 mrd ved utgangen av sep 2026 mot 24,5 mrd ved utgangen av 2025; et nytt betalingsopplegg
  i likhet med fjorårets (Banobras-fond på MXN 250 mrd) er under utforming; 2025-saldoer kan gjøres opp over inntil åtte år [K17].
- Borr: Q1 2025 inneholdt ~USD 117 mill. kontantoppgjør fra Mexico; i Q4 2025 kom ~USD 46 mill. og i jan 2026 23 mill., og
  utestående falt til USD 90–100 mill. [F4; F5 (samtalen, sekundær)]. Pemex varslet +34 % oppstrøms capex for 2026 [F5].
- Borr har gått fra **51 % JV-eier med kontantinnskuddsplikt** (Perfomex) til **bareboat-utleier** (Galar, Gersemi, Njord) og 50 %
  eier i BC Ventures (tre rigger borer, én på boligoppdrag, én stablet) [F1; F2]. Antall kontraherte rigger i Mexico er +6 siden Q2
  [F2]. Selve betalingsvilkårene i de nye avtalene er **ikke offentliggjort**.

**Midtøsten 2026 (bare daterte fakta):**
- 28. feb 2026: USA og Israel angrep Iran; Iran svarte mot Israel og amerikanske baser i Gulfen [M5].
- 2.–4. mar: Hormuz erklært stengt (Al Jazeera 4. mar); 8. mar Brent over USD 100 for første gang siden 2022 (AP via boston.com 8. mar;
  EIAs mars-snitt 103,13) [M5].
- Operatører i Saudi-Arabia, UAE og Qatar suspenderte og bemannet ned rigger; QatarEnergy erklærte force majeure; Aramco stengte
  Safaniya og Zuluf og kuttet ~2 mill. fat/d; en saudisk anbudsrunde for ni rigger ble utsatt [K15 (Splash/IndexBox, ~mar–apr 2026)].
- 8. apr: to ukers våpenhvile mellom USA/Israel og Iran (Al Jazeera, military.com 8. apr) [M5]. Senere hendelser i den opprinnelige
  kronologien kunne ikke bekreftes mot primærkilder eller store nyhetskilder og er tatt ut.
- EIA: Midtøsten-nedstengninger toppet på 10,9 mill. fat/d i mai og var 2,5 mill. i okt 2026 [M1].
- ADES (aug 2026): alle suspenderte rigger i Qatar er i drift igjen; gjenopptakelsesvarsel for to offshore-rigger i Saudi-Arabia
  [K6]. Arabian Drilling: aktive offshore-rigger fra fire i Q2 til åtte i Q3 2026 [K8]. Valaris/ARO: alle rigger i Midtøsten
  under kontrakt (2. nov 2026) [K2].
- Borr (19. nov 2026): aktiviteten i regionen er ned **fire rigger** siden konflikten startet (utenom Aramco-suspensjonene); to rigger
  ledige i regionen, en tredje snart; Aramco-anbudet pågår fortsatt [F2]. Borr har fire rigger i MENA (Arabia II, Arabia III,
  Forseti/Groa, Vali) [F1; F6].
- Aramco holdt 2026-capex på USD 50–55 mrd; Zuluf-økningen startet produksjon i okt 2026 [K18].

**Etterspørsel 2027 etter region (det som er offentlig):**
- **Nigeria:** «more than five incremental rigs» i røret, flere rigger trengs innen utgangen av 2027 (Borr) [F2]; ADES vant tre
  multi-årige kontrakter med WAEP og to-årig med Seplat [K6]; Hild starter i Q1 2027 [F1].
- **Kina:** inntil seks ekstra jack-ups, mest fra den internasjonale flåten (bransjekilder sitert av Borr) [F2].
- **Sørøst-Asia:** Vietnam sterkt, Malaysia og Indonesia etter [F2]; Valaris 106 BP Indonesia fra Q4 2028 [K2].
- **Nordsjøen:** stabil utnyttelse gjennom 2027 (Borr) [F2]; Valaris-tildelinger INEOS, Ithaca, P&A-avtale til 2030 [K2]; Noble
  venter nær full jack-up-utnyttelse i 2027 [K5].
- **Midtøsten:** etterspørselen er der, timingen uklar [F2]; Khafji Joint Operations ga Arabian Drilling fire rigger (~USD 533 mill.)
  fra slutten av Q4 2026 [K8]; i feb 2026 pågikk anbud for ~13 langsiktige rigger [F5].
- **India:** ONGC annullerte et jack-up-anbud i apr 2026 etter 60 % prisøkning på ni måneder og mistanke om samordning; nytt anbud
  (to eller flere rigger, tre år) åpnet 5. mai 2026, utfall ikke funnet [K16].
- **Mexico:** Pemex-capex +34 % for 2026, betalingsevnen er bindingen [F5; K17].

## 3. Konkurrentene – driftstall (daterte)

| Selskap (dato) | Jack-ups / moderne | Kontrahert / utnyttelse | Backlog | Snitt dagrate | Netto gjeld / EBITDA | Kilde |
|---|---|---|---|---|---|---|
| **Borr** (18. nov 2026) | 28 heleid + 5 i JV, alle bygget etter 2008 | 25 av 28; økonomisk 97,3 % (Q3); dekning 79 % 2026, 52 % 2027 | DEB USD 1,13 mrd | ~133 tusen (2026), ~137 tusen (2027) | ~7,3x 2026E (EST: 2 131 pro forma / 290) | F1; F2 |
| **Valaris** (2. nov 2026) | 21 eide (9 HE, 10 benign, 2 legacy) + 7 utleid til ARO | 17 kontrahert, 4 stablet; global jack-up ~90 % | ~USD 4,75 mrd (sekundær); ARO 2,2 mrd | 138 tusen (2025, alle jack-ups) | Ikke hentet | K1; K2; K3 |
| **ARO Drilling** (JV Valaris/Aramco) | 9 eide + 7 leide; Kingdom 3–4 under bygging | Alle i kontrakt med Aramco | USD 2,2 mrd | 113 tusen (2025) | Ikke hentet | K1; K2 |
| **Noble** (26. okt 2026) | 5 CJ70 ultra-harsh (etter salget til Borr) | 86 % (Q3), fire av fem i Norge | USD 6,7 mrd (hele selskapet) | 207,7 tusen (Q3) | Ikke hentet | K5 |
| **ADES** (inkl. Shelf, 30. jun 2026) | 81 offshore jack-ups, 46 premium (88/51 etter Saipem) | 97,6 % (1H 2026) | SAR 34,67 mrd (jun); SAR 37,69 mrd (sep, sekundær) | Ikke oppgitt | ~3,9x (EST: SAR 18,1 mrd / guidet SAR 4,5–4,87 mrd) | K6; K7 |
| **Arabian Drilling** (Q3 2026) | Offshore-flåte ikke hentet; 8 aktive offshore | «100 % utilization» offshore (CEO) | ~USD 4,8 mrd | Ikke oppgitt | Ikke hentet | K8 |
| **ADNOC Drilling** (okt 2025) | 34 (konkurranseflåte, Esgian-rangering) | Ikke hentet | Ikke hentet | Ikke hentet | Ikke hentet | K13 |
| **COSL** (okt 2025) | 33 (Esgian-rangering) | Blant de største økningene i kontraherte dager for 2026 (Westwood) | Ikke hentet | Ikke hentet | Ikke hentet | K13 |
| **Shelf Drilling** (Q2 2025, siste før ADES) | 33 jack-ups, mange eldre | 78 % effektiv | Ikke funnet | 96,7 tusen | EV ~USD 1,7 mrd ved bud (aug 2025) | K9; K10 |
| **Seadrill** | Ute av jack-ups (solgte siste til GDI 2024) | – | – | – | – | T4; N4 |

**Konsolideringen (med datoer og multipler):**

| Dato | Hendelse | Verdi | Multippel / per rigg | Kilde |
|---|---|---|---|---|
| Kunngjort aug 2025, fullført ~1. des 2025 | ADES kjøpte Shelf Drilling (33 jack-ups); bud hevet fra NOK 14 til 18,50 | Egenkapital ~USD 520 mill.; EV ~USD 1,7 mrd ved første bud (inkl. 1,2 mrd obligasjoner), +~6 % etter budøkning | ~USD 55 mill. per rigg (EST: ~1,8 mrd / 33); ~4,8x EV/EBITDA (EST: Q2 2025 EBITDA 94 × 4) | K10 |
| Sep 2024 | Noble–Diamond (floaters, ikke jack-ups) | – | Ikke relevant for jack-up-verdien | – |
| Des 2025 / jan 2026 | Noble solgte fem jack-ups til Borr | USD 360 mill. | **USD 72 mill. per rigg** | T1 |
| 9. feb 2026; lukking ventet ~1. des 2026 | Transocean kjøper Valaris (15,235 RIG per VAL, 31,6 % premie) | Valaris ~USD 5,8 mrd egenkapital; pro forma EV ~USD 17 mrd; 73 rigger hvorav 31 jack-ups | Ikke jack-up-spesifikk | K4; K3 |
| 23. mar / 29. jul 2026 | Paratus (Fontis) solgte fem rigger til Borrs JV | USD 287 mill. (237 selgerkreditt) | **USD 57 mill. per rigg** (2 F&G JU-2000E + 3 LeTourneau Super 116-C) | T2 |
| Jun 2026 | ADES kjøpte Saipems saudiske grunnvannsvirksomhet: 3 eide + 2 leide premium jack-ups, backlog SAR 3,8 mrd | ~USD 285 mill. | ~USD 95 mill. per eid rigg inkl. backlog (EST, øvre grense) | K6 |

## 4. Annenhåndstransaksjoner og verdier (til NAV-sjekken)

**Megler-/flåteverdier fra Clarksons, VesselsValue, Fearnley e.l. er ikke tilgjengelige.** Det som finnes offentlig:

| Dato | Rigg(er) | Pris (USD mill.) | Per rigg | Merknad | Kilde |
|---|---|---|---|---|---|
| Mai 2018 | 5 Keppel-nybygg (Borr) | 742,5 | ~148,5 (EST) | Nybyggpris i bunnen av forrige syklus | T6 |
| 2022 | 7 Seadrill-rigger i Saudi-Arabia → ADES | 628 | ~90 (EST); Seadrill: ~100 «ready to drill» for de tre stablede | Kontrakter fulgte med | T3 |
| Mai 2024 | West Castor, West Telesto, West Tucana → GDI | 338 | ~113 (EST) | Inkl. 50 % i Qatar-JV | T4 |
| Jan 2025 | VALARIS 75 (legacy) | 23,8 netto | 23,8 | Eldre rigg | K1 |
| Aug 2025 | VALARIS 247 (harsh-env) | 103,9 netto | 103,9 | Gevinst 88,4 | K1 |
| Des 2025 | VALARIS 102 og 145 til opphugging | 0,5 netto | ~0,25 | Skrapverdi | K1 |
| Jan 2026 | 5 Noble-rigger → Borr | 360 | 72 | Tre på bareboat tilbake til Noble ut 2026 | T1 |
| Jul 2026 | 5 Fontis-rigger → BC Ventures | 287 | 57 | 82 % selgerfinansiert | T2 |
| Jun 2026 | Saipem (3 eide + 2 leide) → ADES | ~285 | se over | Inkl. backlog | K6 |
| Sep 2026 | Kingdom 3/4 (nybygg, 350–374 fot) – Esgian-verdi | 93–109 | – | Verdi sitert i Offshore-magasinet, ikke transaksjon | K11 |
| Sep 2026 | Essar Y-308/Y-309 (strandede skrog) – Esgian-verdi | 59–69 | – | Uferdige | K11 |
| Okt 2026 | Prospector 5 (2014) – forsikret H&M-verdi | 200 | 200 | Bokført ~95 | F1; F2 |

**NAV-følsomhet (EST, før JV-verdier og arbeidskapital):** 28 rigger × verdi per rigg − pro forma netto gjeld USD 2 131 mill.
(2 534,4 brutto − 203,5 kontanter per 30. sep − 200 forsikring) [F1], delt på 309,1 mill. aksjer:

| Verdi per rigg | 57 (Fontis) | 72 (Noble) | 104 (VALARIS 247) | 148,5 (2018-nybygg) | 200 (forsikret) |
|---|---|---|---|---|---|
| NAV per aksje (USD) | −1,7 | −0,4 | 2,5 | 6,6 | 11,2 |

Mot en kurs på ~USD 3,94 (Drew-kjøpet 25. nov [F7]) priser markedet **~USD 120 mill. per rigg** i EV (EST: markedsverdi ~1,22 mrd +
pro forma netto gjeld 2,13 mrd = EV ~3,35 mrd / 28). Det er under den siste nybyggprisen i en primærkilde (Vali/Var 159,9) og over de to siste
flåtekjøpene (57–72). Bokført riggverdi er USD 3 005 mill. inkl. Prospector 5 (~107 per rigg) og bokført egenkapital 925,7 mill. [F1].

## 5. Olje og makro (daterte punkter)

| Dato | Datapunkt | Kilde |
|---|---|---|
| Okt 2026 | Brent snitt **USD 124/fat**, høyeste siden juli 2022 | M1 |
| 2. nov 2026 | Brent settlement 104,77 (−7,6 %) og WTI 96,46 på fredsforhandlingssignaler | M2 |
| 4. nov 2026 | Brent under USD 100 | M1 |
| 10. nov 2026 | EIA STEO: ~USD 100 i nov–des, under 90 i Q2 2027, **snitt 2027 USD 86**, Q4 2027 USD 77; lager bygger 3,5 mill. fat/d i 1H 2027 | M1 |
| 24. nov 2026 | Brent 89,37, WTI 80,17 | M3 |
| 27. nov 2026 | Brent-kontrakter (NYMEX BZ, sluttkurs): feb-27 90,84; mar-27 88,05; jun-27 82,95; des-27 77,02; des-28 72,08; des-29 70,20; des-30 68,83 – bratt backwardation. Kort sesjon etter Thanksgiving; ICE-settlement kunne ikke leses | M4 |
| 1. nov 2026 | OPEC+ (sju kjerneland) holdt desember-kvotene uendret (Saudi 10,5 mill. fat/d); de fleste produserer under kvote pga. krigen | M6 |
| 29. nov 2026 | OPEC+-ministermøte om 2027-rammeverket (utfall ikke kjent i dag) | M6 |
| Nov 2026 | USA–Iran: samtaler via Qatar; Iran krever sanksjonslettelse, frigitte midler og slutt på blokaden; USA krever atomkonsesjoner; Trump avsto fra nye angrep før mellomvalget | M2; M3 |
| 28. okt 2026 | Fed holdt 3,75–4,00 % (10–2; to ville heve) etter en heving i sep; 10-årig statsrente ~5,03 % | M7 |
| Jun 2026 | Borrs nye obligasjoner: 8,75 % og 9,00 % mot 10,0 og 10,375 % tidligere; konvertibel 3,50 % | F3 |
| 9. mar 2026 | Krigsrisikopremier for skip 4–6x | M5 |
| Q2–Q3 2026 | Borr: forsikringskostnader +2,2 mill. k/k i Q2, ventet «elevated» | F3; F2 |

**Lesning for modellen.** Spotprisen (~90–97) ligger langt over 2027-forwardene (fallende mot 70-tallet) og EIAs 2027-snitt på 86.
Jack-up-etterspørselen er drevet av NOC-er med lange planer (Aramco, ADNOC, Pemex, Petronas, ONGC) og reagerer mer på 3–5 års
oljeprisforventning enn på spot. Huset skal bruke **forwardkurven** som pris-deck (A9-kontrollen), ikke spot. Kreditten er det
som er rentesensitiv: Borrs gjeld er fastrente, men refinansieringen i 2032/2034 og eventuell ny egenkapital prises mot et
rentenivå der 10-årig er ~5 %.

## 6. Borr-spesifikke hendelser 2025–2026

| Dato | Hendelse | Kilde |
|---|---|---|
| 2025 | Suspensjonsvarsler for fire rigger; én endte i oppsigelse, tre gjenopptok | F6 |
| Jun 2025 | En management-kontraktrigg mistet inntekt etter oppsigelse | F4 |
| 1. sep 2025 | Bruno Morand ny CEO; Patrick Schorn ble Executive Chair | F6 |
| Q3 2025 | Emisjon 50 mill. aksjer à USD 2,05 (102,5 mill.) | F6 |
| Nov 2025 | Sanksjonsrelatert oppsigelse av en rigg i Amerika (kunde ikke navngitt) | F4; F5 |
| Des 2025 | Emisjon 21 mill. aksjer à USD 4,00 (84,0 mill.); 2030-obligasjonen tappet 165 mill. | F6 |
| Feb 2026 | Lime Petroleum (kunde for Gerd i Benin) startet strategisk gjennomgang; tap på fordringer mot en tidligere vest-afrikansk kunde: 6,0 mill. Q1 og 10,8 mill. Q2 – fullt avsatt per 30. jun | F6; F3 |
| 18. feb 2026 | Q4 2025: justert EBITDA 2025 USD 470,1 mill., «top end» av veiledningen; «bottom is now behind us» | F5 |
| Apr–jun 2026 | Refinansiering (se avsnitt 0) | F3 |
| Q2 2026 | Odin-forsinkelse i USA (regulatoriske godkjenninger mottatt midt i juli) | F3 |
| 24. okt 2026 | Prospector 5-ulykken (se avsnitt 0). Årsak ikke fastslått; tidlig punch-through-teori ikke bekreftet av ROV; DNV gransker | F1; F2 |
| 19. nov 2026 | Forsikringsutbetalingen må brukes etter gjeldsvilkårene innen 365 dager: avdrag (inkl. ~50 mill. i juli 2027), capex, og ~25 % til generelle formål | F2 |
| 24. nov 2026 | Forfallsdato for USD 200 mill.; **bekreftelse på mottak ikke funnet per 27. nov** | F1 |
| 2026 | Innsidekjøp (børsmeldinger og Form 4): Drew Holdings (Trøim) 22,85 mill. aksjer for USD 91,5 mill. 13. aug–24. nov (snitt 4,004), største enkeltkjøp 9 mill. à 3,3835 20. nov; CEO Morand 45 500 à 4,40 18. sep; Granular solgte 8 mill. à 4,70 9. jun | F7; NewsWeb 675783–687330 |
| 25. nov 2026 | Drew Holdings kjøpte 1 000 000 aksjer à USD 3,94 (børsmelding) | F7 |

**Veiledningsendringer.** Q2: Q3 ventet «improve significantly» → leverte +80 % k/k [F3; F1]. Q3: Q4 ≈ Q3 tross Prospector 5;
2027 ≈ 2026 med svak Q1 og sterk Q4 [F1]. Ingen tallfestet EBITDA-veiledning for 2026 er funnet. Utbytte: siste var USD 0,02 for
Q4 2024; ingen for 2025 [F6].

**Gjeld og covenants (30. sep 2026) [F1; F3]:** 2032-obligasjoner 1 100; 2034-obligasjoner 935; konvertibel 2033 300; konvertibel
2028 44,2; selgerkreditt Noble 155,2 (2032, inkl. PIK) = **2 534,4**. Kontanter 202,6 + ubenyttet RCF 250 = likviditet 452,6.
Covenants lettet til 31. mar 2028: rentedekning ≥ 1,2x og netto gjeldsgrad ≤ **8,0x** – men gjeldsgradstesten er «springing» og testes
bare når RCF-en er trukket over 40 % netto (se rettelse 1). EST: 2026E EBITDA 290 / renter ~200 = 1,45x (den som faktisk binder);
pro forma netto gjeld 2 131 / 290 = 7,3x (covenantdefinisjonen er ikke offentlig, så tallene er indikative). BC Ventures'
selgerkreditt (237, jan 2029) er uten regress mot Borr [F1]. Lån til nærstående økte med 40,9 mill. i Q3 [F1].

## 7. Debatten – det som avgjør caset

**Oksene:**
- Den moderne flåten er nesten utsolgt: 93,2 % utnyttelse, ~20 rigger reelt ledige globalt, 11 newbuilds (2,5 %), og nybygg koster
  ~160 mill. (Vali/Var, 20-F 2024) mot ~120 mill. per rigg som markedet priser Borr til [F1; F2].
- Ingen ny tilbudsbølge: et nybygg til 159,9 mill. trenger ~USD 156 tusen/dag ved 85 % utnyttelse for å tjene WACC (modellens beregning), over dagens 120–150 tusen. (Westwood-tallene er tatt ut, se rettelse 3.)
- Gjelden er refinansiert til 2032–2034 med lavere kupong; covenantlettelse til 2028 [F3].
- Lagrene er tappet etter Hormuz; Borr argumenterer for at gjenoppbyggingen krever «sustained production drilling» [F3].
- Konsolidering (ADES–Shelf, Transocean–Valaris, Seadrill og Paratus ute) gir færre og mer disiplinerte tilbydere [K4; K10; T2].
- Nigeria, Kina, Vietnam og Mexico vokser; Midtøsten-rigger kommer tilbake (Qatar, ARO-forlengelser, KJO) [F2; K2; K6; K8].
- Innsidekjøp: Drew Holdings (Trøim) har kjøpt 22,85 mill. aksjer for USD 91,5 mill. siden 13. aug, sist 9 mill. 20. nov og 1 mill. 24. nov [F7; Form 4].

**Bjørnene:**
- Gjelden er stor mot inntjeningen: ~7,3x 2026E (EST; gjeldsgradstesten er «springing», rentedekningen på 1,2x er den som binder); break-even etter full gjeldsbetjening ~USD 124 tusen/dag
  ved 80 % utnyttelse mot ~137 tusen i bok [F1; F2].
- 48 % av 2027 er ikke kontrahert, og ledelsen venter ikke vekst i 2027-EBITDA; Sørøst-Asia har prispress [F1; F2].
- Midtøsten-krigen: fire rigger mindre aktivitet, tre Borr-rigger ledige/snart ledige i regionen, Aramco-anbudet ikke avgjort,
  høyere forsikring [F2].
- Pemex skylder fortsatt USD 23 mrd til leverandører; betalingsvilkårene i Borrs nye Mexico-struktur er ikke offentlige [K17].
- De to siste flåtekjøpene (57–72 per rigg) sier at den faktiske markedsverdien av rigger er langt under erstatningskost – og på
  de verdiene er egenkapitalen null (EST, avsnitt 4).
- Ulykken: fire døde, uavklart årsak, ansvar og omdømme hos kunder; ikke loss-of-hire [F1; F2].
- Utvanning: to emisjoner i 2025 (à 2,05 og 4,00), konvertibler (2028 og 2033), og børskurs under siste emisjonspris [F6; F3].
- Oljeprisen i forwardkurven faller mot 70-tallet; EIA venter lageroppbygging i 1H 2027 [M1; M4].

**De fire spørsmålene:**

| # | Spørsmål | Bevis for | Bevis mot | Når det kommer |
|---|---|---|---|---|
| 1 | Går dagratene for moderne jack-ups opp i 2027? | Utnyttelse 93 %, ~20 ledige rigger, tilbudet låst; Vest-Afrika 140–160 tusen; Noble/Valaris-tildelinger | Borrs 2027-snitt 137 tusen ≈ 2026; Sørøst-Asia prispress; Midtøsten-rigger søker arbeid; ONGC avviser prisøkninger | Borr Q4 2026 (feb 2027, dato ikke annonsert; fjorårets 18. feb); Aramco-anbudet; Petrodata-utnyttelsen i hver kvartalsrapport |
| 2 | Hvor mye av 2027 blir kontrahert – og til hvilken rate? | 30 forpliktelser hittil i 2026 (6 300 dager, 810 mill.); Hild, Ran, Vali, Gunnlod forlenget | 52 % dekning; Q1 2027 svakere; Freyja/Sif/Var historisk stablet | Q4 2026-rapporten (dekning 2027); kontraktsmeldinger løpende |
| 3 | Kommer kontantene fra Mexico, og hva er den nye strukturen verdt? | Utestående ned til 90–100 mill. ved årsskiftet; Perfomex-plikten borte; +6 rigger i Mexico; Pemex-capex +34 % | Pemex' leverandørgjeld 23,2 mrd; 2024-regninger fortsatt ubetalt hos bransjen; BC Ventures har 237 mill. selgerkreditt | Pemex Q4 (feb 2027); Borrs fordringer (222,3 trade + 113,7 opptjent per 30. sep) i Q4-rapporten |
| 4 | Tåler balansen et svakt 1H 2027 uten ny egenkapital – og er NAV over kursen? | Likviditet 452,6 + 200 forsikring; ingen forfall før 2028 (44,2) og 2032; covenantlettelse | Netto gjeld ~7,3x mot 8,0x; renter ~200 og avdrag ~104 i 2027; transaksjonsverdier 57–72 per rigg | Rentebetaling jan 2027; første avdrag jul 2027; covenantlettelsen utløper 31. mar 2028 |

**Mulige drepekriterier (forslag til modellbyggeren, målbare og daterte):**
- 2027-dekningen er under **70 %** eller snittraten under **USD 130 tusen/dag** i Q4 2026-rapporten (feb 2027).
- Borrs LTM justert EBITDA under **USD 280 mill.** ved Q1 2027-rapporten (mai 2027) – det setter netto gjeld/EBITDA over ~7,6x (EST)
  og nær covenanten på 8,0x.
- Ny emisjon under **USD 3,50** før utgangen av 2027 (utvanning som fjerner NAV-argumentet).
- Forsikringsbeløpet (USD 200 mill.) ikke bekreftet mottatt i Q4 2026-rapporten, eller ansvar etter Prospector 5 utover
  forsikringsdekningen.
- Fordringer (trade + opptjent) over **USD 400 mill.** eller nytt tap på fordringer > USD 10 mill. i ett kvartal (nå 336 mill.).
- Petrodata-utnyttelsen for moderne flåte (sitert i Borrs rapport) under **88 %** i to kvartalsrapporter på rad.
- Basisrate-sjekken i ANALYSE.md (B27, gjeld > 4x) slår ut med ~7x – modellen **må** ha et refinansierings-/stress-scenario.

**Hva markedet priser inn (grovt, før modellen, EST):**
- Kurs ~USD 3,94 (Drew-kjøpet 25. nov; ikke sluttkurs) × 309,1 mill. aksjer = markedsverdi ~USD 1,22 mrd.
- EV ~USD 3,35 mrd med forsikringen inne → **~11,5x 2026E EBITDA** (290) og ~10,6x LTM (316); ~USD 120 mill. per rigg.
- P/B ~1,3x (bokført egenkapital 925,7) [F1].
- Lesning: på EBITDA ser aksjen dyr ut, på erstatningskost billig. Variantsynet må velge ankeret: enten at 2027–2028-EBITDA blir
  vesentlig høyere enn 2026 (ratene og dekningen), eller at riggverdien er nærmere 57–72 enn 250 per rigg.
- Konsensus og omvendt DCF er ikke hentet; de kjøres i arbeidsboken.

**Katalysatorer (datert):**
- 29. nov 2026: OPEC+-ministermøtet (2027-kvoter).
- ~1. des 2026: Transocean–Valaris lukkes.
- 8. des 2026: EIA STEO. 8.–9. des 2026: FOMC.
- Des 2026: Noble Mick O'Brien og Noble Resolute ut av bareboat til Noble [T1]; bekreftelse av forsikringsutbetalingen.
- Jan 2027: første kupong på 2032/2034-obligasjonene (~USD 90 mill. halvår, EST).
- **Feb 2027: Borr Q4 2026** (dato ikke annonsert) – 2027-dekning, Mexico-fordringer, forsikringsbruk.
- 2. halvdel av Q1 2027: Hild starter i Nigeria (mobiliseringsfee USD 7–10 mill.) [F2].
- 2027: Aramco-anbudet (ni rigger, utsatt); DNV-rapporten om Prospector 5 (ingen dato).
- Jul 2027: første avdrag på de nye obligasjonene (~USD 50 mill.).
- Q4 2027: ledelsens «strong ramp-up».
- Feb 2028: 2028-konvertibelen (44,2) forfaller. 31. mar 2028: covenantlettelsen utløper.
- Jan 2029: BC Ventures' selgerkreditt (237) forfaller.

## 8. Risiko, styring og det vi ikke vet

**Risiko** (Borrs egen liste, F6): syklisk overkapasitet, dagratepress, oljepris og geopolitikk (Midtøsten, Russland–Ukraina),
energiomstillingen, suspensjoner og oppsigelser, sanksjoner og valutarestriksjoner, Mexico-betalinger, gjeldsforfall og covenants,
kursvolatilitet, utvanning, og **PFIC-status** (amerikansk skatterisiko for aksjonærer). Forsikring: årlige grenser, selskapet
selvforsikrer over dem [F6]; ingen loss-of-hire på Prospector 5 [F1].

**Styring og nærstående (Trøim-sfæren):**
- Nærstående parter (Drew Holdings, Granular Capital, Magni Partners) eide 75,8 mill. aksjer ≈ **24,7 %** per 20-F [F6].
- Styremedlemmene Tor Olav Trøim og Thiago Mordehachvili sitter i styrer hos nærstående parter [F6].
- Drew Holdings har levert rådgivning og tidligere «foundational loans», og er koblet til 2028-konvertibelen [F6].
- Mexico-partneren (CME) var 49 % i Perfomex, kjøpte Borrs 51 % i sep 2026 mot en fordring på 8,7 mill. med betaling fra 2028, og
  er 50 % i BC Ventures; Borr har lånt ut 40,9 mill. til nærstående i Q3 [F1; F6]. Prisen i Perfomex-salget og vilkårene for
  JV-lånene er ikke vurdert av noen uavhengig, så vidt kildene viser.
- Ledelsesbytte 2025 (Schorn → Morand), Lead Independent Director Daniel Rabun [F6].
- Innsidekjøpene går i én retning (kjøp); ingen innsidesalg er funnet i 2026.

**Det vi ikke vet (og som avgjør caset):**
1. **Dagrate per rigg** i backlog og den faktiske «leading edge» per region – bare snitt og enkelttildelinger er offentlige.
2. **Megler-/flåteverdier** for Borrs rigger (Clarksons, VesselsValue, Fearnley) – ikke tilgjengelig.
3. **Betalingsvilkår og fordringer i Mexico** etter Perfomex-salget og BC Ventures, og hva JV-andelen er verdt.
4. **Covenantdefinisjonen** av netto gjeldsgrad (EBITDA-justeringer, JV-behandling) – bare grensene er oppgitt.
5. **Prospector 5:** om USD 200 mill. faktisk er mottatt, ansvarsbeløp utover forsikringen, egenandeler, og DNV-funnet.
6. **Hvilke tre rigger** som er ledige, og hva det koster å holde dem varme vs. kalde.
7. Konvertiblenes konverteringskurs – nå kjent: ~USD 8,00 (2033) og USD 6,94 (2028), se rettelse 4.
8. **Midtøsten:** om Aramco-anbudet (ni rigger) tildeles, og om nye suspensjoner kommer hvis våpenhvilen bryter sammen igjen.
9. **Absolutte flåtetall** (moderne, markedsført, kontrahert) og dagrateserien 2019–2021 – i betalte databaser eller eldre
   Borr-rapporter som ikke er hentet.
10. Konsensus (EBITDA 2027E, kursmål) – ikke hentet.

## Kilder (alle lest 27. nov 2026)

**Borr Drilling (F)**
- F1 – Borr Drilling, «Q3 2026 results» pressemelding (ex99-1) og «Q3 2026 Earnings Release» (ex99-2), Form 6-K, 18. nov 2026. https://www.sec.gov/Archives/edgar/data/0001715497/000114036126044994/ef20085971_ex99-1.htm og https://www.sec.gov/Archives/edgar/data/0001715497/000114036126044994/ef20085971_ex99-2.htm
- F2 – «Earnings call transcript: Borr Drilling misses Q3 2026 estimates as ops improve», Investing.com, 19. nov 2026 (transkripsjon av samtalen 19. nov). https://www.investing.com/news/transcripts/earnings-call-transcript-borr-drilling-misses-q3-2026-estimates-as-ops-improve-93CH-5039423
- F3 – Borr Drilling, «Second Quarter 2026 Results», 11. aug 2026 (s. 1–5). https://api.borrdrilling.com/financial_reports/q2-2026-earnings-report/borr-drilling-limited-q2-2026-earnings-release/
- F4 – Borr Drilling, Form 6-K Q1 2026 (kvartal til 31. mar 2026), 20. mai 2026. https://www.sec.gov/Archives/edgar/data/0001715497/000162828026036988/q120266-k.htm
- F5 – Borr Drilling, «Fourth Quarter 2025 Results» (ex99-1), 18. feb 2026. https://www.sec.gov/Archives/edgar/data/1715497/000114036126006137/ef20066099_ex99-1.htm ; Pemex-innbetalinger fra Q4-samtalen via «Borr Drilling Reports Revenue Drop but Improved Outlook», OE Digital, feb 2026. https://www.oedigital.com/news/535873-borr-drilling-reports-revenue-drop-but-improved-outlook
- F6 – Borr Drilling, Form 20-F for 2025 (flåteliste per 17. mar 2026, risikofaktorer, nærstående, gjeld), mars 2026. https://www.sec.gov/Archives/edgar/data/1715497/000162828026021450/borr-20251231.htm
- F7 – Borr Drilling, «Notification of PDMR transaction», 25. nov 2026. https://www.inderes.fi/en/releases/borr-drilling-limited-notification-of-pdmr-transaction-23
- F10 – Borr Drilling, Q3 2023-rapport (Form 6-K), nov 2023. https://www.sec.gov/Archives/edgar/data/1715497/000114036123053813/ef20014849_ex99-2.htm (tall via søkesammendrag; ikke åpnet i dag)
- F11 – Borr Drilling, Q1 2022-rapport (Form 6-K), mai 2022. https://www.sec.gov/Archives/edgar/data/1715497/000114036122021390/brhc10038344_ex99-1.htm (tall via søkesammendrag; ikke åpnet i dag)
- F12 – (FJERNET 29. nov 2026: erstattet av NewsWeb 675783–687330 og Form 4 23./25. nov 2026) Sekundære innsideoversikter: «Borr Drilling Director Tor Olav Troim Buys 500,000 Shares…», Mitrade, 22. aug 2026, https://www.mitrade.com/insights/news/live-news/article-8-2022939-20260822 ; «…Buys 150,000 Shares…», Mitrade, 20. sep 2026, https://www.mitrade.com/insights/news/live-news/article-8-2100331-20260920 ; EarningsWhispers innsideliste, https://earningswhispers.com/whales/BORR/insiders (bør sjekkes mot NewsWeb/SEC Form 6-K)

**Konkurrenter og riggmarked (K)**
- K1 – Valaris Ltd, Form 10-K for 2025 (s. 27, 55, 58; avhendinger; ARO-avtalen), feb 2026. https://s23.q4cdn.com/956522167/files/doc_financials/2025/q4/VAL-2025-12-31-10K-FINAL.pdf
- K2 – Valaris, «Fleet Status Report», 2. nov 2026. https://www.sec.gov/Archives/edgar/data/314808/000031480826000153/fsrex99_2november2026.htm
- K3 – Valaris, Q3 2026 10-Q og pressemelding, 2. nov 2026. https://www.sec.gov/Archives/edgar/data/0000314808/000031480826000155/val-20260930.htm ; backlog via «Valaris 3Q 2026: Revenue $593.6M…», TradingView. https://www.tradingview.com/news/tradingview:aa0af58343c00:0-valaris-3q-2026-revenue-593-6m-eps-0-66-10-q-summary/
- K4 – Valaris, «Transocean to Acquire Valaris», 9. feb 2026. https://www.valaris.com/news/news-details/2026/Transocean-to-Acquire-Valaris/default.aspx ; «Transocean and Valaris to combine in $5.8BN all-share deal», Marine Log. https://www.marinelog.com/offshore/transocean-and-valaris-to-combine-in-5-8bn-all-share-deal/
- K5 – Noble Corporation, «Third Quarter 2026 Results», 26. okt 2026 (siden ga 403; tall via) «Noble (NE) Q3 2026 Earnings Call Transcript», The Motley Fool, 27. okt 2026. https://www.fool.com/earnings/call-transcripts/2026/10/27/noble-ne-q3-2026-earnings-call-transcript/ og https://noble.gcs-web.com/news-releases/news-release-details/noble-corporation-plc-announces-third-quarter-2026-results
- K6 – ADES Holding, «1H-2026 Earnings Release», aug 2026. https://investors.adesgroup.com/wp-content/uploads/2026/08/H1-2026-PRESS-RELEASE.pdf
- K7 – «ADES profit falls 23% in nine months», Oil & Gas Middle East, nov 2026 (sekundær). https://www.oilandgasmiddleeast.com/news/ades-profit-nine-months-2026
- K8 – «Arabian Drilling Swings To $8.4M Q3 Profit…», Forbes Middle East, nov 2026, https://forbesmiddleeast.com/industry/energy/saudi-listed-arabian-drilling-returns-to-profit-in-q3-to-$84m-as-offshore-rigs-resume-operations ; «$533 million lands on Arabian Drilling's backlog for rig quartet deal», Offshore Energy, 7. okt 2026, https://www.offshore-energy.biz/2026/10/07/dollar533-million-lands-on-arabian-drillings-backlog-for-rig-quartet-deal
- K9 – Shelf Drilling, «Shelf Drilling Reports Second Quarter 2025 Results», 7. aug 2025. https://www.energy-pedia.com/news/general/shelf-drilling-reports-second-quarter-2025-results-200792
- K10 – «ADES seals boosted acquisition deal for Shelf Drilling», Splash247, 26. nov 2025, https://splash247.com/ades-seals-boosted-acquisition-deal-for-shelf-drilling/ ; «ADES moves to take over Shelf Drilling in US$379M cash merger», Riviera, aug 2025, https://www.rivieramm.com/news-content-hub/ades-moves-to-take-over-shelf-drilling-in-us379m-cash-merger-85712 ; «SHLF – Update on recommended offer», Euronext, 16. sep 2025, https://live.euronext.com/en/products/equities/company-news/2025-09-16-shlf-update-recommended-offer-ades-international-holding
- K11 – S. Forestieri (Esgian), «MODU construction survey: Much of the newbuild rig supply may never hit the market», Offshore, 16. sep 2026. https://www.offshore-mag.com/rigs/article/55405311/modu-construction-survey-much-of-the-newbuild-rig-supply-may-never-hit-the-market
- K12 – «Westwood Insight – As 2025 challenges fade, offshore rig outlook brightens», Hellenic Shipping News, des 2025. https://www.hellenicshippingnews.com/?p=1118630
- K13 – Esgian-rangering av jack-up-flåter (okt 2025) og S&P-utnyttelse 2025, gjengitt i «M&A activity expected to accelerate amid offshore rig rebound», JPT. https://jpt.spe.org/m-a-activity-expected-to-accelerate-amid-offshore-rig-rebound (sekundær; tall via søkesammendrag)
- K14 – «Saudi Aramco recalls two Arabian Drilling jackups for 2026 restart», Splash247, https://splash247.com/saudi-aramco-recalls-two-arabian-drilling-jackups-for-2026-restart/ ; «Offshore Rig Outlook: As 2025 Challenges Fade, Path Ahead Brightens», MarineLink, https://www.marinelink.com/news/offshore-rig-outlook-challenges-fade-path-533969 (datoer ikke kontrollert)
- K15 – «Strait of Hormuz crisis clouds jackup recovery outlook», Splash247, https://splash247.com/strait-of-hormuz-crisis-clouds-jackup-recovery-outlook/ ; «Strait of Hormuz Closure… Impact on Jackup Rig Demand» (Clarksons-sitat), IndexBox, https://www.indexbox.io/blog/strait-of-hormuz-closure-casts-uncertainty-over-jackup-rig-market-clarksons-reports/ (vår 2026, eksakt dato ikke kontrollert)
- K16 – «ONGC cancels rig tender alleging collusive bidding practices», Maritime Executive, apr 2026, https://maritime-executive.com/article/ongc-cancels-rig-tender-alleging-collusive-bidding-practices ; ONGC-anbud «Charter Hiring of two or more MLT/BMC Jack up Rigs for 03 years», https://www.publicservicesmap.in/tenders/charter-hiring-of-two-or-more-mlt-bmc-jack-up-ri--et-2026-ongc-274451-1
- K17 – «Mexico's Pemex readies supplier payment scheme with US$23bn still owed», BNamericas, nov 2026, https://www.bnamericas.com/en/features/mexicos-pemex-readies-supplier-payment-scheme-with-us23bn-still-owed ; «Pemex Eyes Reviving Fund to Pay Suppliers Amid $573 Million Loss», Bloomberg, 30. okt 2026 (bare overskrift), https://www.bloomberg.com/news/articles/2026-10-30/pemex-posts-573-million-loss-even-as-oil-prices-have-surged
- K18 – Aramco, «Aramco announces third quarter 2026 results», nov 2026. https://www.aramco.com/en/news-media/news/2026/Aramco-announces-third-quarter-2026-results (tall via søkesammendrag)
- K19 – Westwood-anslag for nybyggkost og nødvendig dagrate, gjengitt i «Report: No resurgence seen for newbuild rig construction», Offshore, https://www.offshore-mag.com/rigs/article/14298424/westwood-global-energy-group-report-no-resurgence-seen-for-newbuild-rig-construction og «How much a Jackup Rig Costs?», Crude Truth, https://crudetruth.substack.com/p/how-much-a-jackup-rig-costs (sekundær, i hovedsak 2023-tall)

**Transaksjoner (T)**
- T1 – «Noble completes $360-million sale of five jackups to Borr Drilling», World Oil, 28. jan 2026. https://www.worldoil.com/news/2026/1/28/noble-completes-360-million-sale-of-five-jackups-to-borr-drilling/
- T2 – «Borr Drilling completes $287M acquisition of five jack-ups through new JV», Marine Log, 29. jul 2026, https://www.marinelog.com/offshore/borr-drilling-completes-287m-acquisition-of-five-jack-ups-through-new-jv/ ; Borr-melding 23. mar 2026, https://live.euronext.com/en/products/equities/company-news/2026-03-23-borr-drilling-limited-acquisition-five-premium-jack-rigs
- T3 – «ADES strikes deal with Seadrill for seven jackup rigs», Offshore, 2022. https://www.offshore-mag.com/rigs-vessels/article/14282150/ades-strikes-deal-with-seadrill-for-seven-jackup-rigs
- T4 – «Seadrill selling three Qatar-based jackups», Offshore, mai 2024. https://offshore-mag.com/rigs/article/55040436/seadrill-selling-three-qatar-based-jackups
- T6 – Borr Drilling, Form 20-F for 2021 (Keppel-avtalen mai 2018, USD 742,5 mill.). https://www.sec.gov/Archives/edgar/data/1715497/000162828022008881/borr-20211231.htm (tall via søkesammendrag)

**Makro og olje (M)**
- M1 – U.S. EIA, «Short-Term Energy Outlook – Global oil markets», 10. nov 2026. https://www.eia.gov/outlooks/steo/report/global_oil.php
- M2 – «Crude oil prices sell off more than 7% on Iran peace talk hopes ahead of U.S. midterms», CNBC, 2. nov 2026. https://www.cnbc.com/2026/11/02/oil-prices-fall-as-iran-us-pursue-diplomacy.html
- M3 – «Oil Price Today, 24 November 2026: Brent Slips Below $90 as US-Iran Negotiations Shape Outlook», Kotak Neo, 24. nov 2026. https://www.kotakneo.com/news/commodities/oil-price-today-24-november-2026-brent-falls-below-90-us-iran-talks-supply-risks/
- M4 – NYMEX Brent (BZ) kontraktsluttkurser 27. nov 2026 via Yahoo Finance (BZG27.NYM … BZZ30.NYM, lest 29. nov 2026; børsavledet); EIA Brent spot RBRTE, https://www.eia.gov/dnav/pet/hist/RBRTED.htm (utgivelse 25. nov 2026). Erstatter den sekundære markedsrapporten fra CMB News.
- M5 – Overskrifter: «US, Israel launch strikes on Iran as nuclear talks falter», Semafor, 28. feb 2026, https://www.semafor.com/article/02/28/2026/us-israel-launch-strikes-on-iran-as-nuclear-talks-falter ; «IRGC says Iran in 'complete control' of Strait of Hormuz amid Trump threats», Al Jazeera, 4. mar 2026, https://www.aljazeera.com/news/2026/3/4/irgc-says-iran-in-complete-control-of-strait-of-hormuz-amid-trump-threats ; «Crude oil prices surpass $100 a barrel as the Iran war impedes production and shipping», AP via boston.com, 8. mar 2026, https://www.boston.com/news/politics/2026/03/08/crude-oil-prices-surpass-100-a-barrel-as-the-iran-war-impedes-production-and-shipping/ ; «US-Iran ceasefire deal: What are the terms, and what's next?», Al Jazeera, 8. apr 2026, https://aljazeera.com/news/2026/4/8/us-iran-ceasefire-deal-what-are-the-terms-and-whats-next (erstatter Wikipedia-siden)
- M6 – OPEC, pressemelding 1. nov 2026, https://www.opec.org/pr-detail/2033620-1-november-2026.html ; «OPEC+ subgroup keeps oil production quotas unchanged for December», World Oil, 1. nov 2026, https://worldoil.com/news/2026/11/1/opec-subgroup-keeps-oil-production-quotas-unchanged-for-december/
- M7 – Federal Reserve, FOMC 28. okt 2026; «Fed holds rates steady at 3.75% to 4.00% in a 10-2 vote», https://stockanalysis.com/news/fed-holds-rates-steady-oct-2026/ ; referat https://federalreserve.gov/monetarypolicy/fomcminutes20261028.htm

**Nyheter (N, bare overskrift)**
- N1 – «Borr Drilling takes delivery of newbuild rig from Seatrium ahead of schedule», Offshore Energy, 2024. https://www.offshore-energy.biz/borr-drilling-takes-delivery-of-newbuild-rig-from-seatrium-ahead-of-schedule/
- N2 – «Borr securing more work for newer jackups», Offshore, mar 2019. https://www.offshore-mag.com/drilling-completion/article/16790309/borr-securing-more-work-for-newer-jackups
- N3 – Borr Q2 2024-samtalen, roic.ai. https://www.roic.ai/quote/BORR/transcripts/2024-year/2-quarter
- N4 – «Seadrill Exits Jackup Market», Rigzone, jan 2025. https://www.rigzone.com/news/seadrill_exits_jackup_market-01-jan-2025-179172-article/
- N5 – «Borr Drilling declares Prospector 5 a total loss, with $200 million insured value», World Oil, 19. nov 2026. https://www.worldoil.com/news/2026/11/19/borr-drilling-declares-prospector-5-a-total-loss-with-200-million-insured-value/
