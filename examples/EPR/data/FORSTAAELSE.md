# Europris – forståelse før modellen (27. november 2026)

Skrevet før `epr_data.py` bygges, parallelt med at regnskapstallene samles inn (`KILDER.md` skrives av kollegaen). Denne siden
har sin egen kildeliste nederst. **F** står for Europris' egne dokumenter, **K** for konkurrenter og markedsdata, **P** for
børsnoterte sammenlignbare selskaper og **M** for makro. Alle kilder ble lest 27. nov 2026. **EST** betyr at jeg har regnet
det selv. Det er en analyse for et case-studium, ikke personlig investeringsrådgivning.

## 0. Selskapet i én setning, og hva som er nytt

Europris er Norges største lavpris-varehus (290 butikker, hvorav 269 egeneide og 21 franchise, 30. sep 2026) og har siden
2. mai 2024 eid hele den svenske kjeden ÖoB (92 butikker, alle egeneide). I tillegg eier konsernet nettbutikkene Lekekassen
(100 %) og Strikkemekka (67 %) [F1 s. 8, 13; F3 s. 11]. De siste tolv månedene til Q3 2026 var omsetningen NOK 15,1 mrd og
EBIT NOK 1,39 mrd (EST: FY25 + 9M26 − 9M25). Kundeklubben har ~4,8 mill. medlemmer, og konsernet har ~61 mill. transaksjoner i året
[F2 lysark 3].

Konsekvensen for analysen er at konsernet består av **to forretninger med helt ulik økonomi**:

| LTM Q3 2026 (EST) | Omsetning NOK mill. | Bruttomargin | EBIT NOK mill. | EBIT-margin | Butikker |
|---|---|---|---|---|---|
| Segment Norge (Europris + nettbutikkene) | 10 882 | 44,8 % (9M) | 1 514 | 13,9 % | 290 + 2 |
| Segment Sverige (ÖoB) | 4 196 | 32,7 % (9M) | −128 | −3,1 % | 92 |
| Konsern | 15 077 | 41,4 % (9M) | 1 387 | 9,2 % | 384 |

Kilde: F1 s. 4, 7, 9 og F3 s. 15–16. Segmentene summerer til konsernets EBIT, så det finnes ingen egen linje for
konsernkostnader. EBIT er etter IFRS 16, altså med avskrivning på bruksretter og uten leierenter.

## 1. Forretningsmodellen – Europris i Norge

**Konseptet.** Europris er en lavpris-generalist. Butikkene er bygget som «shop-in-shop»-kategorier: vask og rengjøring,
godteri og snacks, personlig pleie, hjem og interiør, dyremat og -utstyr, og sesong. Hver kategori skal gi kunden en «reason to go»
[F3 s. 11]. I 2019 oppga selskapet 12 produktkategorier [F6c]. Kampanjer hver uke er motoren. I oktober 2025 kåret Nettavisen
Europris til «clear price leader» mot tre lavpris-dagligvarekjeder på vanlige forbruksvarer [F3 s. 12]. Kategorienes andel av
salget oppgis ikke («ikke tilgjengelig»). Det kvalitative bildet er at forbruksvarer og kampanjer har tatt andeler siden 2022, mens
non-food og sesong er der marginen ligger [F3 s. 12; F6b s. 8; F4b lysark 16].

**Sesong.** Europris er en sesongdestinasjon, og fjerde kvartal er hele året. Q4 2025 hadde en EBIT på NOK 677 mill. av årets 1 319,
altså 51 % [F4b lysark 5]. Påsken flytter NOK 85–110 mill. i omsetning og NOK 7–10 mill. i EBIT mellom kvartalene. Et tidlig
sommerskifte trakk ned Q3 2026 og løftet Q2 [F4b lysark 32; F1 s. 3].

**Egne merker.** I 2023 var andelen egne merker ~44 % av Europris-kjedens salg. EST: avlest fra grafen i årsrapporten 2023, NOK
4,1 mrd av 9,4 mrd; serien er 2,7 / 3,3 / 3,6 / 3,8 / 4,1 mrd for 2019–2023 [F6b s. 8]. Nyere prosenttall er ikke publisert. I Q3 2026
oppgir selskapet at en «higher share of private-label sales» var hoveddriveren bak bruttomarginen i Norge, som steg 1,2 pp til 45,8 %
[F1 s. 7].

**Innkjøp.** De fleste varene kjøpes direkte fra produsent i store volumer. Siden 2013 har Europris et innkjøpssamarbeid med finske
Tokmanni, med et felles innkjøpskontor i Kina (Shanghai). Under 25 % av konsernets innkjøp går gjennom dette kontoret [F3 s. 6, 11].
Tokmanni beskriver det som et joint venture i Shanghai [P1b]. Kjøpene gjøres hovedsakelig i USD og EUR. Asia-andelen av innkjøpene
oppgis ikke («ikke tilgjengelig»). Det nærmeste selskapet sier, er at «the great majority» av høyrisikoleverandørene ligger i Asia
[F3, bærekraftsdelen].
- **En spenning å følge:** Tokmanni eier Dollarstore, som er ÖoBs nærmeste konkurrent i Sverige (avsnitt 3).
- **Ny innkjøpsdirektør hos Tokmanni:** Tokmannis innkjøpsdirektør gikk av i april 2026 [P1c].

**Valutasikring.** Innkjøpsordrer i USD og EUR sikres med terminkontrakter i opptil seks måneder, uten sikringsbokføring. Både
realiserte og urealiserte gevinster og tap føres i varekostnaden [F3 note 2, note 19]. Selskapets egen følsomhet: +10 % i USD/NOK gir
−NOK 49 mill. i resultat etter skatt, +10 % i EUR/NOK gir −15 mill. og ±10 % i NOK/SEK gir ∓26 mill. (2025) [F3 note 2]. Dette er
en **balansefølsomhet** (terminer og leverandørgjeld), ikke den økonomiske eksponeringen. Den er større, og den kommer med
forsinkelse; se avsnitt 5.

**Logistikk.** Sentrallageret i Moss åpnet i 2019 [F6c]. Lav- og høylager ble utvidet i 2022–2023, og høylageret skulle være
automatisert i Q1 2024. Etter en «reise fra fem lagre til ett» ble all drift samlet i Moss i andre halvår 2023 [F6b; F6d]. Utvidelsen
var anslått til ~NOK 100 mill. [F6d]. Hovedkontoret ligger i Fredrikstad. Inngående fjernfrakt til Norge går på en fast avtale
med én logistikkleverandør [F3 s. 31].

**Butikkøkonomi – det selskapet oppgir:**

| Post | Nivå | Kilde |
|---|---|---|
| Capex, ny butikk | NOK 2,4 mill. | F4b lysark 32 |
| Capex, flytting | NOK 1,7 mill. | F4b lysark 32 |
| Capex, modernisering | NOK 1,5–2,5 mill. | F4b lysark 32 |
| Kategoriutvikling | NOK 25–35 mill. i året | F4b lysark 32 |
| IT og vedlikehold | NOK 50 mill. i året | F4b lysark 32 |
| Husleie | For det meste KPI-regulert; IFRS 16 | F4b lysark 32 |
| Kjedeomsetning per butikk 2025 | ~NOK 34,7 mill. (EST: 10 032 / 289) | F3 s. 15 |
| Tilbakebetalingstid for ny butikk | Ikke oppgitt («ikke tilgjengelig») | – |

**Lesning:** capex på NOK 2,4 mill. mot ~NOK 35 mill. i omsetning per butikk betyr at en ny butikk binder lite kapital. Det meste
er varelager og husleieforpliktelse (EST).

**Nettverket.** Målet er netto fem nye Europris-butikker i året i snitt [F2 lysark 25].
- **2025:** åtte åpnet og to stengt [F3 s. 15].
- **2026 (plan):** tre nye, én stengt, ti flyttinger/utvidelser og elleve moderniseringer [F2 lysark 26].
- **Godkjent framover:** styret har godkjent åtte nye butikker for 2026 og senere, hvorav fire venter på regulering [F1 s. 8].
- **Siste åpning:** Rørvik, 24. nov 2026 [F9].

**Franchise.** Antallet franchisebutikker har falt fra 25 (2023) til 23 (2024) og 21 (2025–Q3 2026) etter hvert som Europris har
tatt over butikker [F6b s. 5; F3 s. 15]. Franchisetakerne kjøper engros; det er hovedsaken i linjen «Wholesale sales» på NOK 643 mill.
(2025) [F3 s. 9]. Egeneide butikker gir høyere EBIT i kroner, men også høyere opex. Selskapet forklarer en del av opex-veksten med
«a higher number of directly operated stores» [F1 s. 8].

**Netthandel.** Nettbutikkene Lekekassen og Strikkemekka hadde en omsetning på NOK 828 mill. i 2025, +2,6 % justert for salget av
Lunehjem 1. jan 2025 [F3 s. 15].
- **Q3 2026:** −6,9 %, etter at EU 1. juli 2026 innførte en toll på EUR 3 per varekategori på lavverdisendinger. Fra 1. nov 2026
  kommer et behandlingsgebyr på EUR 2 i tillegg [F1 s. 8].
- **Tiltak:** Strikkemekka flytter lager til Sverige, og Lekekassen justerer frakt og priser.
- **Lesning:** Europris.no er en støtte for butikkene, ikke en kanal i seg selv. Selskapet skriver at mye av sortimentet er
  «low value products less suited for online distribution» [F3 s. 30].

**Kundeklubb (Mer).** Medlemstallet har gått fra 1 mill. (2021) til 1,5 mill. (2023, bare Europris), ~4,0 mill. (2024), ~4,6 mill.
(2025) og ~4,8 mill. (Q3 2026) [F6b s. 4; F6a s. 4; F3 s. 4; F2 lysark 3]. Hoppet fra 2023 til 2024 faller sammen med at ÖoB ble tatt
inn (EST, min tolkning). Selskapet oppgir ikke ÖoBs andel. Klubbens andel av salget er ikke publisert («ikke tilgjengelig»).

**Prisposisjon.** Europris er lavprisleder mot dagligvare på forbruksvarer [F3 s. 12]. Mot Rusta, Jula og Biltema finnes det ingen
publisert prissammenligning. Det er en oppgave for prissporeren (skalering.md).

## 2. ÖoB – avtalen, utviklingen og snuoperasjonen

**Avtalen, steg for steg:**

| Dato | Hendelse | Pris | Kilde |
|---|---|---|---|
| Juni 2018 (kunngjort 18. jun 2018) – oppgjort 13. des 2019 | Europris kjøpte 20 % av Runsvengruppen AB (ÖoB) i juni 2018 og regnskapsførte posten som tilknyttet selskap fra 2018 (resultatandel NOK 6,4 mill. for 2018). Kjøpesummen ble gjort opp 13. des 2019, da selgerreversen ble konvertert til 4 349 695 egne aksjer à NOK 26,48 | NOK 115,2 mill. for 20 % (119,5 med kostnader), dvs. egenkapitalverdi NOK 574 mill. for 100 %; prising på EV/EBITDA 7,7x på justert EBITDA for 2018, justert for netto gjeld og arbeidskapital | F6c (årsrapport 2019 s. 14–15 og note 15 s. 87) |
| 2020–2022 | Opsjonen på de resterende 80 % skulle prises på snittet av EBITDA for 2019 og 2020. Partene ble ikke enige om EBITDA for 2019 og gikk til voldgift. Europris vant i feb 2022 en tvist om retten til å bestride EBITDA for 2020. Opsjonen ble utsatt flere ganger og var «immaterial» i balansen (2022) | – | F6e; F6f; F6g |
| 2023 | Nedskrivning på NOK 43 mill. av 20 %-posten, men opsjonen ble bokført til NOK 102 mill. | – | F6b s. 17 |
| Jan 2024 | Europris erklærte opsjonen | – | F6b |
| 2. mai 2024 | Full eierskap. Steget ble målt til virkelig verdi: gevinst på opsjonen NOK 32 mill. og på 20 %-posten NOK 17 mill. | **NOK 201 mill. for 80 %**, oppgjort med egne aksjer | F6a s. 12, 14 |

**Lesning:** 80 % kostet NOK 201 mill. i 2024 mot NOK 460 mill. (EST: 574 × 0,8) etter 2018-prisingen. ÖoBs svekkelse er altså delvis
betalt av selgeren. Goodwill i segment Sverige er NOK 302 mill. (31. des 2025). Nedskrivningstesten viser «limited headroom», og
«reasonably possible adverse changes» kan gi nedskrivning. Testen bruker en avkastning før skatt på 14,6 %, kontantstrømmer 2026–2032
og 2 % terminalvekst [F3 note 13]. Konsernet balansefører ingen skatteinntekt på de svenske underskuddene i 2026 [F1 s. 5]; ved utgangen av 2025 sto det likevel en utsatt
skattefordel på NOK 113 mill. for svenske fremførbare underskudd, som forutsetter at snuoperasjonen lykkes [F3 note 11 s. 155]. En vellykket
snuoperasjon frigjør derfor også en skatteeiendel for tapene fra 2026 (EST).

**Utgangspunktet.** Selskapet skriver at ÖoB har hatt «flat sales and declining profitability since 2018». I samme periode vokste
flere andre aktører i svensk lavpris-varehandel tosifret [F4a s. 5]. Ved kjøpet hadde ÖoB ~90 butikker og en omsetning på ~SEK 4 mrd
[F6b, CEO-brevet].

**Utviklingen etter kjøpet (segment Sverige, NOK mill.):**

| Periode | Omsetning | Bruttomargin | EBIT | ÖoB LFL (SEK) | Kilde |
|---|---|---|---|---|---|
| Mai–des 2024 (8 mnd.) | 2 873 | 31,4 % | −102 | – | F3 s. 16 |
| 2025 | 4 289 | 31,4 % | −157 | +0,6 % | F3 s. 16 |
| Q1 2026 | – | – | – | +7,7 % (påske) | F5a |
| Q2 2026 | – | – | – | −3,3 % | F5b |
| Q3 2026 | 958 (−6,1 %, +1,3 % i SEK) | 32,0 % | −50 (−37) | +2,1 % | F1 s. 9 |
| 9M 2026 | 2 958 | 32,7 % (+2,4 pp) | −157 (−186) | +1,7 % | F1 s. 9 |

ÖoB-kjedens omsetning var SEK 4 013 mill. i 2025 og SEK 4 054 mill. LTM Q3 2026 (EST) [F1 s. 9].

**Planen.** Målet er SEK 5 mrd i omsetning og 5 % EBIT-margin «by the end of 2028». Selskapet uttrykte det først som +SEK 1 mrd i
omsetning. Målet ble gjentatt 29. okt 2026 [F1 s. 11; F3 s. 12]. Planen har tre spaker [F3 s. 12]:
1. **Kategoriharmonisering og felles innkjøp.** Sortiment, kampanjeplan og konseptelementer er nå harmonisert mellom Norge og
   Sverige [F1 s. 10]. Non-food vokste 10 % i 9M 2026, og andelen steg 2 pp til 28 % [F1 s. 9].
2. **Gjennomføring i verdikjeden.** Kampanjer, butikkdrift og forsyningskjede. Nytt ERP-system ble innført i 2025 [F1 s. 10].
3. **Kundeopplevelse.** Full ombygging av butikkene.
   - **Pilotene (2025):** fire pilotbutikker fikk 5–15 % salgsløft og +2–4 pp bruttomargin [F3 s. 16].
   - **Hva en ombygging koster per butikk:** 2–3 uker stengt, tapt salg SEK 2 mill., tapt bruttofortjeneste SEK 1 mill., ekstra opex
     SEK 1,1 mill. og capex SEK 2,5 mill.
   - **Hva den skal gi:** etter tolv måneders opptrapping +10–15 % salg og +2–3 pp bruttomargin [F4b lysark 12–13].
   - **Leveranse:** 38 av 92 butikker var ombygd 30. sep 2026, og målet er 48 ved årsskiftet. Resten kommer i 2027, men noen blir ikke
     ombygd på grunn av reguleringstillatelser eller flytting [F1 s. 10].
   - **Markedsføring:** nasjonal markedsføring i full skala starter høsten 2027, når ombyggingen er ferdig [F1 s. 10].

**Ledelse.** Anders Lorentzson ble administrerende direktør i ÖoB fra 1. nov 2025. Han var tidligere CEO i Hemtex og har bakgrunn
fra ICA og Expert [F3 s. 16]. Forgjengeren Eva Lundqvist ble utnevnt 15. nov 2021 [F6e].

**Regnestykket bak målet (EST):**
- **Omsetning:** SEK 5 000 mill. ligger 23 % over LTM-nivået på 4 054. Med 9M-vekst på 1,4 % i 2026 må ÖoB vokse ~11 % i året i 2027
  og 2028.
- **EBIT:** 5 % EBIT er SEK 250 mill. ≈ NOK 239 mill. (SEK/NOK 0,9568, 26. nov 2026 [M6]). LTM ligger på −NOK 128 mill. Svingen er
  ~NOK 370 mill., eller **27 % av konsernets LTM-EBIT**.
- **Ombyggingene alene:** 90 butikker × ~SEK 44 mill. i omsetning × (+12,5 % salg; +2,5 pp margin på 32 %) gir ~SEK 3 mill. ekstra
  bruttofortjeneste per butikk og ~SEK 270 mill. totalt, før økt opex (EST).
- **Lesning:** ombyggingene alene kan ta segmentet til rundt +3 % margin (EST). Resten må komme fra nye kundegrupper og
  markedsføring, akkurat det selskapet selv skriver: «store upgrades by themselves will not suffice» [F3 s. 12].
- **Engangskostnad:** ~SEK 4,6 mill. per butikk inkl. capex. Med ~SEK 3 mill. i årlig bruttofortjeneste er tilbakebetalingstiden
  rundt 1,5 år, *hvis* pilotene er representative (EST).

**Hva selskapet sier om det svenske markedet.** Svenske kunder er prisbevisste og tar godt imot det nye non-food-sortimentet [F2
lysark 8]. I Q3-rapporten (skrevet før Riksbankens heving 4. nov) viser selskapet til at begge sentralbankene har oppjustert
rentebanene, og venter reallønnsvekst i 2026–2027 [F1 s. 11]. Det kommenterer ikke konkurrentene ved navn.

## 3. Konkurransen

**Norge** (Europris: 290 butikker, NOK 10 590 mill. i 2025, LFL −0,1 % i Q3 2026 og +3,7 % i 9M) [F1; F3]

| Aktør | Format | Butikker i Norge (dato) | Omsetning i Norge (år) | Vekst (siste) | Prisposisjon | Kilde |
|---|---|---|---|---|---|---|
| Rusta | Lavpris-varehus (hjem, hage, sesong, bygg) | 54 (30. apr 2026); +5 høsten 2026 → ≥59 (EST) | SEK 2 675 mill. (mai 25–apr 26) | +9,7 % i lokal valuta, LFL +6,8 % (FY); Q4 LFL +7,8 % | Lavpris | K1, K2 |
| Jula | Bygg, hjem, hage, fritid (stormarked) | 44 (30. jun 2026) | NOK 3 364 mill. (2025, Jula Norge AS) | +7,0 % | Lavpris | K3, K4 |
| Biltema | Bil, båt, bygg, hjem (stormarked) | 66 (2025) | NOK 5 644 mill. (2025) | +5,8 % | Lavpris | K5, K6 |
| Clas Ohlson | Jernvare, hjem, elektronikk | 103 (4. jun 2026); Fornebu og Haugesund planlagt høsten 2026 | SEK 5 116 mill. (mai 25–apr 26) | FY +9 % i SEK; mai–okt 2026 +19 % (9 % organisk) | Middels / verdi | K7, P3 |
| Normal | Lavpris-drogeri, merkevarer | ~198 (stillingsannonse apr 2026, svak kilde) | NOK 5 313 mill. (2025, regnskapsår ikke kontrollert) | +10,8 % | Lavpris (merkevarer) | K8 |
| Jysk | Møbler, tekstil, hage | Ikke tilgjengelig | NOK 3 344 mill. (år uklart) | Ikke tilgjengelig | Lavpris / middels | K9 |
| Nille | Lavpris-varehus (hjem, sesong, fest) | ~290 (stillingsannonser 2026, svak kilde) | NOK 1 772 mill. (2025) | +6,2 % | Lavpris | K10 |
| Dagligvare (Rema 1000, Kiwi, Coop Obs/Extra) | Dagligvare med non-food og sesong | – | Dagligvaremarkedet NOK 280 mrd (2025); non-food ikke tilgjengelig | – | Lavpris-dagligvare | K11 |
| Action | Non-food hard discount | 0, ingen nordiske planer funnet | – | Konsern: 3 302 butikker i 14 land (des 2025); USA 2027/28 | Hard discount | K12, P5 |
| Temu / Shein | Grenseoverskridende markedsplass | – | Ingen norsk salgstall | 41 % av norske netthandlere har kjøpt på Temu (2025) | Ultralav | K13, K14 |

**Lesninger for Norge:**
- **Kategorikanalen.** «Verdibutikker» (Dollarstore, Europris, Gigaboks, Normal, Rusta) har 6,4 % av dagligvaremarkedet etter
  NIQ-definisjon. Kanalen har vokst ~11 % i året fra 2023 til 2025 (EST, avlest fra figur) [K11]. Dette er den eneste publiserte
  andelsstørrelsen.
- **Rusta i Norge.** Rusta oppgir selv at de tar andeler i Norge og kaller det sitt raskest voksende marked [K1]. En
  markedsandel på ~10 % i Norge finnes bare i en betalingsmurt kommentar og er **ikke verifisert**. Rusta omsetter rundt SEK 50 mill.
  per butikk i Norge, mot Europris' NOK ~35 mill. (EST). Rusta har større butikker og et tyngre hage- og byggsortiment.
- **Europris mot markedet.** Europris-kjeden vokste 7,6 % i 2025, mot 6,7 % for SSBs indeks for varehus (bredt vareutvalg) og 3,9 %
  for kjøpesenterindeksen [F3 s. 12].
- **Ingen norsk Temu-toll.** Norge har ikke vedtatt toll eller gebyr på lavverdipakker. Stortinget ba i juni 2026 regjeringen
  utrede saken, og budsjettet for 2027 har ikke et pakkegebyr [K15; K16; M8].

**Sverige** (ÖoB: 92 butikker, SEK 4 013 mill. i 2025, LFL +2,1 % i Q3 2026)

| Aktør | Format | Butikker i Sverige (dato) | Omsetning i Sverige (år) | Vekst (siste) | Prisposisjon | Kilde |
|---|---|---|---|---|---|---|
| Rusta | Lavpris-varehus | 125 (30. apr 2026); konsern 258 etter 27 åpninger i 2026 | SEK 7 466 mill. (FY 25/26) | +8,8 % (FY); konsern Q1 26/27 LFL +2,2 % | Lavpris | K1, K17, P2 |
| Dollarstore (Tokmanni) | Lavpris-varehus | 143 (+13 Big Dollar i Danmark) (30. sep 2026) | Segment EUR 131 mill. i Q3 2026; Dollarstore AB SEK 4 977 mill. (2024) | Q3 +10,2 %, LFL +3,0 %; 9M LFL −0,1 % | Lavpris | P1, K18 |
| Jula | Bygg, hjem, fritid | 75 (30. jun 2026) | SEK 7 932 mill. (2025, Jula AB, omfang ikke kontrollert) | +8 % | Lavpris | K3, K19 |
| Biltema | Bil, bygg, hjem | 64 (nov 2025) | SEK 7 665 mill. (2025) | Ikke tilgjengelig | Lavpris | K20 |
| Clas Ohlson | Jernvare, hjem, elektronikk | 108 (jun 2026, søkeutdrag) | SEK 3 118 mill. (mai–okt 2026) | +14 % (10 % organisk) | Middels / verdi | K7 |
| Normal | Lavpris-drogeri | 133 (okt 2024) | SEK 3 229 mill. (2025) | +19,8 % | Lavpris | K21 |
| Lidl | Lavpris-dagligvare med ukentlig non-food | 210 (jan 2026), mål 300 | Ikke tilgjengelig | Ikke tilgjengelig | Lavpris | K22 |
| Action | Non-food hard discount | 0, ingen plan funnet | – | – | Hard discount | K12 |
| Temu | Markedsplass | – | ~SEK 3,8 mrd (2024, Affärsvärldens anslag ut fra mva-data) | Andelen svensker som handler hos Temu/Shein falt fra 18 % (jul 2025) til 8 % (jul 2026) etter EUs toll | Ultralav | K23, K24 |

**Lesninger for Sverige:**
- **ÖoB er nummer tre.** ÖoB er mindre enn både Rusta (SEK 7,5 mrd) og Dollarstore (~SEK 5 mrd), og har færre butikker enn begge.
- **Dollarstore varsler at segmentet er tøft.** Tokmanni skrev i 2026 ned EUR 24,3 mill. av goodwill og EUR 12,0 mill. av varelageret i
  Dollarstore. Selskapet sier at nettverket nå dekker hele Sverige, så nye åpninger blir «more careful and selective» [P1; K18].
- **EUs toll hjelper ÖoB.** Tollen har tatt bort noe av Temu-konkurransen i Sverige. Den samme regelen rammer Europris' nettbutikker
  i EU [F1 s. 8].

**Hendelser (datert):**
- **Jul 2026:** Top-Toy (BR) Norge går konkurs, med 56 butikker [K25]. Det er relevant for leketøy, der Europris og Lekekassen er til
  stede.
- **26. aug–11. nov 2026:** Rusta åpner 14 butikker, hvorav 5 i Norge [K2, K17].
- **29. okt 2026:** Normal når mer enn 1 000 butikker i 14 land [K26].
- **6. nov 2026:** Tokmanni kutter prognosen for 2026 og viser til svakere forbrukertillit i Finland og Sverige i oktober [P1].

## 4. Sammenlignbare børsnoterte selskaper – driftstall

| Selskap (ticker) | Periode | LFL | Bruttomargin | EBIT-margin (leiebasis) | Butikker (dato) | Mål | Kilde |
|---|---|---|---|---|---|---|---|
| **Europris (EPR)** | LTM Q3 2026 | Europris 9M +3,7 %, Q3 −0,1 %; ÖoB 9M +1,7 % | 41,4 % (9M); Norge 44,8 %, Sverige 32,7 % | 9,2 % LTM (EST), IFRS 16 | 290 + 92 (30. sep 2026) | LFL over markedet; +5 butikker i året; ÖoB SEK 5 mrd / 5 % i 2028; utbytte 50–60 % | F1, F2 |
| Tokmanni (TOKMAN) | Q3 2026 / 9M | Q3 −0,5 % (Dollarstore +3,0 %) | Justert 35,4 % (9M 34,5 %) | Justert 5,8 % i Q3, 2,6 % i 9M; IFRS 16 | 208 + 143 + 13 + 35 (30. sep 2026) | FY26 justert EBIT EUR 75–90 mill.; nye mål på kapitalmarkedsdagen 27. jan 2027 | P1 |
| Rusta (RUSTA) | Q1 26/27, LTM | +2,2 % i lokal valuta | 44,3 % (LTM 43,9 %) | EBITA LTM 7,8 % IFRS 16; 6,2 % før IFRS 16 (EST) | 244 (31. jul 2026) | Organisk vekst ~8 %, LFL >3 %, EBITA ~8 % | P2 |
| Clas Ohlson (CLAS B) | Q1 26/27, LTM | Sammenlignbare enheter +9 pp | 47,5 % (LTM 48,1 %) | 12,7 % LTM, IFRS 16 | 250 (31. jul 2026) | Organisk vekst 5 %, EBIT ~12 %, ROCE ~30 % | P3 |
| B&M (BME) | H1 FY27 | Storbritannia +0,4 % (Q2 +3,2 %) | 37,2 % | Justert EBITDA før IFRS 16 7,1 %; driftsresultat IFRS 16 6,5 % (EST) | 797 + 339 + 156 (sep 2026) | «Low double-digit» justert EBITDA-margin i Storbritannia | P4 |
| Action (3i, privat) | Hittil i år til okt 2026 | +3,7 % (FY25 +4,9 %) | Ikke publisert | Driftsmessig EBITDA 13,8 % hittil i år, 14,8 % FY25 (leiebasis ikke oppgitt) | ~3 588 (EST) | – | P5 |
| Dollarama (DOL) | Q2 FY27 | Canada +5,4 % | 44,5 % | 25,5 %, IFRS 16 | 1 734 + 414 (aug 2026) | Canada-LFL 4–4,5 % | P6 |
| Dollar General (DG) | Q2 FY26 | +3,5 % | 32,6 % (inkl. tolltilbakebetaling) | 6,8 %, US GAAP (husleie i opex) | 21 148 (jul 2026) | Same-store-vekst +2,5–2,9 % | P7 |
| Kid (KID) | Q3 2026 | +14,6 % | 62,3 % | EBIT ikke tilgjengelig; EBITDA 28,0 % (IFRS 16) | 161 + 133 (sep 2026) | Ikke tilgjengelig | P8 |
| Outlet Group (OUTLT) | Q3 2026 | Sport Outlet +5,2 % | 52,7 % | 19,2 % i Q3, 13,6 % hittil i år; IFRS 16 | 145 (sep 2026) | Ingen i Q3-rapporten | P9 |
| Five Below (FIVE) | Q2 FY26 | +14,1 % | Justert 35,6 % | Justert 9,0 %, US GAAP | 2 022 (aug 2026) | – | P10 |
| Pepco (PCO) | H1 FY26 | +4,6 % ekskl. FMCG | 49,7 % | EBITDA før IFRS 16 13,8 % (EST) | ~4 260 (sep 2026, sekundærkilde) | ≥600 nye butikker i Vest-Europa FY27–30 | P11 |

**Sammenlignbarhet:**
- **Sesong.** Q4 er størst for Europris, Tokmanni og Action. Rusta og Clas Ohlson har regnskapsår som slutter i april, og deres Q1
  er sterkt.
- **Leiebasis.** Under IFRS 16 er EBIT bare litt høyere enn før IFRS 16, mens EBITDA er mye høyere. Sammenlign derfor EBIT-marginer,
  ikke EBITDA-marginer.
- **Tolltilbakebetalinger.** Amerikanske Q2-tall er pyntet med tilbakebetaling av IEEPA-toll.

**Lesning:**
- **Norge er i toppsjiktet.** Segment Norge har 13,9 % EBIT-margin, over Clas Ohlson (12,7 %) og Rusta (~8 %). Action oppgir bare
  EBITDA (14,8 % i FY25), så det er ikke direkte sammenlignbart. Bare Dollarama ligger klart høyere.
- **ÖoBs mål er ikke høyt satt.** 5 % er under Rustas 8 % og på linje med Tokmannis justerte EBIT-margin i et godt kvartal. Det
  ambisiøse er tidslinjen, ikke nivået.

## 5. Makro og forbruker

| Indikator | Norge | Sverige | Kilde | Datadato |
|---|---|---|---|---|
| Styringsrente | 4,50 %; uendret 5. nov, +25 bp 24. sep | 2,00 %; +25 bp 4. nov, uendret 24. sep | M1, M2 | nov 2026 |
| Neste rentemøte | 17. des 2026 (PPR 4/26) | 16. des 2026 | M1, M2 | – |
| KPI / kjerne | KPI 3,6 %, KPI-JAE 2,7 % | KPI 0,9 %, KPIF 1,1 % | M3, M4 | okt 2026 |
| Matpriser | +1,4 % | −7,0 % (midlertidig momskutt på mat; reverseres fra 2027) | M3, M4, M2 | okt 2026 |
| Møbler og husholdningsartikler | −1,4 % | −1,6 % | M3, M4 | okt 2026 |
| Reallønn | 2025: +1,9 % (TBU); 2026E ~+1,1 % (EST: 4,4 − 3,3) | 2026E ~+2,0 % (EST: 3,5 − 1,5 KPIF) | M5, M2 | – |
| Detaljhandelsvolum | Totalt −0,4 % år/år; bredt vareutvalg (47.1) 0,0 %; andre husholdningsvarer +0,5 % | Totalt +5,5 % år/år; utvalgsvarer +5,7 % (sep) | M6a, M6b | okt / sep 2026 |
| Forbrukertillit | Forventningsbarometeret Q4: −22,5, «det høyeste spareønsket noensinne» | KI-hushåll 90,3 (okt 94,2) | M7a, M7b | Q4 / nov 2026 |
| USD/NOK | 9,77 (−4,6 % år/år, NOK sterkere) | USD/SEK 10,21 (+7,1 %, SEK svakere) | M6 | 26. nov 2026 |
| EUR/NOK | 10,72 (−9,5 %) | EUR/SEK 11,20 (+1,5 %) | M6 | 26. nov 2026 |
| CNY | 100 CNY = NOK 146,6 (+1,4 %) | 1 CNY = SEK 1,53 (+13,8 %) | M6 | 26. nov 2026 |
| Frakt Shanghai–Rotterdam | Drewry WCI USD 3 485/FEU, mot 2 193 et år før (+59 %) | samme | M9 | 26. nov 2026 |
| Prognoser | Konsum 1,4 % (2026), 2,1 % (2027) (SSB, sep) | Konsum 2,7 % (2026), 2,1 % (2027) (Riksbanken, sep) | M5, M2 | sep 2026 |

**Hvordan makro treffer Europris:**
- **Nedtrading.** Selskapet sier at kundene er prisbevisste og at kampanjer og egne merker vokser [F1 s. 3]. Lavere tillit og høy rente
  gir trafikk, men mikser mot forbruksvarer med lavere margin (Q4 2025: −0,3 pp i Norge av samme grunn [F4b lysark 16]).
  Europris er en «nedtradings-vinner» i volum, men ikke nødvendigvis i margin.
- **Valuta med forsinkelse.**
  - **Sikringen styrer timingen.** Ordrene sikres i opptil seks måneder, så en valutaendring treffer varekostnaden to til tre kvartaler
    senere. Selskapet sier at prisendringer treffer «the group and its competitors similarly» og historisk er absorbert av markedet
    [F3 s. 30].
  - **Historien viser at det betyr noe.** Bruttomarginen i konsernet var 46,9 % (2020), 46,4 % (2022), 44,3 % (2023) og 44,7 % i Norge
    i 2024–2025 [F6d; F6b s. 9; F3 s. 15]. Selskapet forklarte presset i 2024 med innkjøpsvalutaene og frakttillegg fra Rødehavet [F6a].
  - **Regnestykke (EST):** hvis halvparten av norsk varekostnad (NOK 5,9 mrd) er i USD/EUR (andelen er ikke oppgitt), gir 10 % svakere
    NOK som ikke prises ut NOK ~290 mill., eller ~2,8 pp bruttomargin i Norge.
  - **Nå:** NOK er 5–10 % sterkere mot USD/EUR enn for et år siden, og det er en medvind for norsk bruttomargin i H1 2027. SEK er 7 %
    svakere mot USD og 14 % svakere mot CNY, og det er en **motvind for ÖoB** i 2027 (EST).
  - **Frakt** (+59 % år/år) trekker motsatt vei; selskapet sier at det har «limited visibility» på frakt og energi [F1 s. 11].
- **Lønn.** Lønn er hovedårsaken til at opex i Norge vokser 4–6 % [F1 s. 7–8]. Norske lønninger stiger 4,4 % i 2026 (Norges Bank,
  frontfagsrammen) [M5].
- **Husleie.** Leiene er KPI-regulert [F4b lysark 32], så norsk KPI på 3,3 % i 2026 er husleieinflasjonen.

## 6. Debatten – det som avgjør caset

**Oksene** (selskapets egne utsagn og bevis fra konkurrentene):
- Norge leverer ~14 % EBIT-margin, LFL var +6,3 % i 2025 og trafikken øker [F3 s. 15].
- Egne merker løfter bruttomarginen [F1 s. 7].
- Sterkere NOK gir medvind til marginen i 2027 (EST).
- ÖoB-pilotene viser +5–15 % salg og +2–4 pp margin. Bruttomarginen i Sverige er +2,4 pp i 9M 2026 [F1 s. 9].
- En vellykket snuoperasjon i Sverige er verdt ~NOK 370 mill. i EBIT (EST, avsnitt 2).
- Netto gjeld utenom leie er NOK 1,4 mrd, og utbetalingsgraden for 2025 var 76 % [F1 s. 4; F3 s. 14].

**Bjørnene:**
- **Norsk LFL har stoppet opp.** Q2 −0,9 % og Q3 −0,1 % etter +14,7 % i Q1 (påske). H1 var +5,7 %, men Q2+Q3 samlet er rundt null
  (EST) [F5a; F5b; F1].
- **Kampanjeprogrammet skuffet** i Q3, og selskapet har satt i gang tiltak [F1 s. 3].
- **Kostnadene vokser fortere enn salget.** Opex vokser raskere enn omsetningen (9M opex +6,2 % i konstant valuta mot omsetning +3,1 %)
  [F1 s. 5].
- **Konkurrentene bygger ut i Norge.** Rusta (5 nye i Norge høsten 2026), Normal (+10,8 %), Clas Ohlson (+9 % organisk) og Jula (+7 %)
  [K1–K8].
- **ÖoB er bak.** Kjeden vokser 1,4 % i 2026 mot behovet på ~11 % i året i 2027–2028. Goodwill-testen har lite slingringsmonn [F3 note 13].
- **Ulønnsomt segment hos Tokmanni.** Tokmanni skriver ned Dollarstore i samme marked [P1].

**De fire spørsmålene:**

| # | Spørsmål | Bevis for | Bevis mot | Når det kommer |
|---|---|---|---|---|
| 1 | Når ÖoB 5 % EBIT i 2028? | Ombygde butikker «outperform» på salg og margin; non-food 28 % av salget; bruttomargin 32,7 % | Omsetningsveksten 1,4 %; EBIT −NOK 128 mill. LTM; ombyggingskostnad og tapt salg i 2026–27; SEK svakere mot USD/CNY | Q4 2026 (27. jan 2027): 48 butikker ombygd, LFL i julesesongen. 2027: resten ombygd. Høsten 2027: nasjonal markedsføring. Q4 2028 |
| 2 | Er norsk LFL strukturell eller syklisk? | Trafikken opp i 9M; vekst over SSBs indeks for bredt vareutvalg i 2025 | Q2–Q3 flat; høyt spareønske; dagligvare tar forbruksvarer | Q4 2026 mot +3,4 % i Q4 2025 (27. jan 2027); SSB-varehandel 29. des 2026 |
| 3 | Presser Rusta, Normal og Action marginene? | Europris er prisleder; Action er ikke i Norden; Temu er dempet i Sverige | Rusta tar andeler i Norge; Normal vokser tosifret; Norge har ikke Temu-toll | Rustas Q2 26/27-rapport (dato ikke kontrollert, normalt des); Clas Ohlsons månedssalg; Actions FY26 (jan 2027) |
| 4 | Hvor følsom er bruttomarginen for NOK og frakt? | NOK sterkere mot USD/EUR; egne merker øker | Frakt +59 %; sikring på seks måneder demper begge veier | Bruttomarginen i Q4 2026 og Q1–Q2 2027; Norges Bank 17. des 2026 |

**Mulige drepekriterier (forslag til modellbyggeren):**
- ÖoB-segmentets LTM-EBIT er ikke positiv innen Q4 2027.
- Europris-kjedens LFL ligger under SSBs indeks for bredt vareutvalg i tre kvartaler på rad.
- Bruttomarginen i Norge faller under 44,0 % LTM.
- Goodwill i Sverige skrives ned.
- Netto gjeld utenom leie / EBITDA før IFRS 16 overstiger 2,0x (EST-terskel).

**Hva markedet priser inn (grovt, før modellen):**
- **Kurs og nøkkeltall.** Kursen var NOK 83,50 (25. nov 2026), og markedsverdien NOK 13,7 mrd. P/E LTM er 16,2x [F9].
- **EV mot EBIT.** EV uten leie er ~NOK 15,1 mrd (EST), eller ~10,9x LTM-EBIT. Det er nesten nøyaktig 10x EBIT i segment Norge alene.
  Med andre ord tillegger markedet ÖoB **omtrent null verdi** (EST; blandingen av EV uten leie og IFRS 16-EBIT overvurderer EBIT noe).
- **Lesning.** Variantsynet må enten være at ÖoB er verdt noe, eller at Norge er verdt mindre enn 10x.
- **Utbytte.** Direkteavkastningen er 4,5 %, med NOK 3,75 for 2025.
- **Omvendt DCF.** Den kjøres i arbeidsboken.

**Katalysatorer (datert):**
- 16. des 2026: Riksbanken.
- 17. des 2026: Norges Bank.
- 29. des 2026: SSB-varehandel for november.
- **27. jan 2027: Europris Q4 2026.**
- 27. jan 2027: Tokmannis kapitalmarkedsdag, med nye mål. Tokmanni er både innkjøpspartner og eier av Dollarstore.
- Vår 2027: generalforsamling og utbytte.
- Høst 2027: ÖoB ferdig ombygd og nasjonal markedsføring.
- Q4 2028: ÖoB-målet.
- Ingen kapitalmarkedsdag for Europris er annonsert i kildene jeg har lest.

## 7. Risiko, ESG/regulering og styring

**Risiko** (selskapets egen risikotabell, F3 s. 29–31):
- **Makro og konkurranse.** Selskapet kan trekke seg ut av kategorier der konkurransen er hard.
- **Innkjøpspriser og valuta.**
- **Forsyningskjeden.** Én fast fraktavtale for Asia–Norge.
- **IT og cyber.**
- **Produktansvar.** Produkter som krever CE-merking, er automatisk i «rød» risikokategori med tett oppfølging [F3, bærekraftsdelen].
- **Renter.** 60 % av terminlånet på NOK 1 mrd er sikret: NOK 300 mill. til 2027 og 300 mill. til 2030 [F3 s. 29].

**Regulering som betyr noe økonomisk:**
- **Åpenhetsloven.** Europris har rapportert etter loven siden 2022. Målet er at 100 % av kjøpene fra risikoland skal komme fra
  sosialt reviderte leverandører innen 2030. Andelen var 92,4 % i 2021 og 89,3 % i 2022, og den økte i 2025 (prosenten for 2025 er ikke
  hentet) [F6g s. 42; F3 s. 13]. Kostnaden er revisjoner og bortvalg av leverandører; den er ikke kvantifisert.
- **Søndagsåpning.** Helligdagsfredloven og 100 m²-regelen er uendret i 2025–2026 [M8]. Europris-butikkene holder søndagsstengt på lik
  linje med konkurrentene; en liberalisering ville øke både salg og lønnskostnader.
- **Temu, VOEC og toll.** VOEC dekker varer under NOK 3 000 og gir tollfritak. 350-kronersgrensen falt 1. jan 2024. Norge har ikke fulgt
  EUs EUR 3-toll [M8; K15]. Det er en asymmetri: konkurransen fra Temu er sterkere i Norge enn i Sverige, mens Europris' egne nettbutikker
  rammes av EU-tollen.
- **Matmoms i Sverige.** Det midlertidige kuttet reverseres fra 2027 [M2]. ÖoBs mat- og forbruksvaresalg (72 % av salget er ikke
  non-food) kan få en motvind i volum.

**Styring og eierskap:**
- **Ledelse.** CEO Espen Eldal (629 098 aksjer) og CFO Stina C Byre [F3 note 21].
- **Styre.** Styreleder er Per Arthur Sørlie (Q3 2026); Tom Vidar Rygh var styreleder per 31. des 2025 [F1 s. 11; F3].
- **Største eiere 31. des 2025:**

| Eier | Andel |
|---|---|
| Folketrygdfondet | 14,6 % |
| Fidelity (FMR) | 8,2 % (8,10 % 13. okt 2026 [F8]) |
| Alfred Berg | 7,4 % |
| DNB AM | 6,2 % |
| Storebrand | 4,3 % |
| Vanguard | 4,1 % |
| SR-Forvaltning | 3,2 % |
| KLP | 3,1 % |
| Holberg | 2,8 % |
| Arctic | 2,1 % |
| Egne aksjer | 2,0 % (3 319 636) |

  Kilde: F3 note 21. Det er ingen kontrollerende eier, og spredningen er stor.
- **Aksjer og short.** 166 968 888 aksjer, hvorav ~163,65 mill. utestående (EST). Short var 0,55 % 17. nov 2026 [F9].
- **Egne aksjer som oppkjøpsvaluta.** Egne aksjer ble brukt til begge ÖoB-stegene.
- **ÖoB-tilknytning i styret.** Et tidligere styremedlem var tilknyttet Runsvengruppen og deltok ikke i saker som gjaldt ÖoB [F6g].
- **Innsidekjøp.** Det har vært innsidekjøp i apr, jul og aug 2026 [F9].

## 8. Det vi ikke vet (og som avgjør caset)

1. **Kategorimiksen** (sesong, forbruksvarer, non-food) og **andelen egne merker** etter 2023. Begge driver bruttomarginen, men
   ingen av dem er publisert.
2. **Valutaandelen i varekostnaden** (USD, EUR og CNY via USD) og andelen fra Asia. Bare følsomheten i balansen oppgis.
3. **ÖoBs resultat per butikk:** ombygde mot ikke-ombygde butikker i tall, ikke bare «outperform», og hvor mange butikker som ikke blir
   ombygd.
4. **Kundeklubben:** andel av salget, og fordelingen mellom Norge og Sverige.
5. **Tilbakebetalingstid for en ny Europris-butikk**, og hva franchiseovertakelsene koster og gir.
6. **Konkurrentenes eksakte butikktall i Norge:** Rusta etter april 2026, Normal, Nille og Jysk. Ingen uavhengig markedsandelsstudie
   finnes for varehus i Norge eller Sverige.
7. **Om Norge innfører toll eller gebyr på lavverdipakker.** Utredningen har ingen frist.

## Kilder (alle lest 27. nov 2026)

**Europris (F)**
- F1 – Europris ASA, «Q3 2026» kvartalsrapport, 29. okt 2026. https://investor.europris.no (Financials → Quarterly results); børsmelding «Europris strengthens margins and enters key season well positioned for value-focused consumers», https://www.inderes.dk/releases/europris-as-europris-strengthens-margins-and-enters-key-season-well-positioned-for-value-focused-consumers
- F2 – Europris ASA, «Q3 2026 presentation», 29. okt 2026 (lysark 3, 7–10, 21, 25–27). https://investor.europris.no
- F3 – Europris ASA, «Annual report 2025» (publisert før generalforsamlingen våren 2026; s. 4–17, 29–31, note 2, 13, 19, 21). https://s21.q4cdn.com/815767348/files/doc_financials/2025/ar/Europris-ASA-Annual-report-2025.pdf
- F4a – Europris ASA, «Q4 2025» kvartalsrapport, 29. jan 2026 (s. 5–6). https://live.euronext.com/en/products/equities/company-news/2026-01-29-resilient-performance-norway-alongside-progress-sweden
- F4b – Europris ASA, «Q4 2025 presentation», 29. jan 2026 (lysark 4–17, 32). https://investor.europris.no
- F5a – Europris ASA, «Q1 2026» kvartalsrapport, apr 2026 (dato ikke kontrollert). https://investor.europris.no
- F5b – Europris ASA, «Q2 2026» kvartalsrapport, jul 2026 (dato ikke kontrollert); og «Q2 2025» kvartalsrapport (pilotbutikker). https://investor.europris.no
- F6a – Europris ASA, «Annual report 2024» (s. 4, 10–14, note 15). https://investor.europris.no
- F6b – Europris ASA, «Annual report 2023» (s. 4–5, 8–9, 13, 17). https://investor.europris.no
- F6c – Europris ASA, «Annual report 2019» (ÖoB-transaksjonen, Moss, 12 kategorier). https://investor.europris.no
- F6d – Europris ASA, «Annual report 2020» og «Annual report 2021» (lager, bruttomargin 2020). https://investor.europris.no
- F6e – Europris ASA, «Annual report 2021» (voldgift, ÖoB-CEO 2021). https://investor.europris.no
- F6f – Europris ASA, «Annual report 2020» (EBITDA-uenighet). https://investor.europris.no
- F6g – Europris ASA, «Annual report 2022» (s. 21–22, 42; opsjon og styremedlem). https://investor.europris.no
- F7 – Europris ASA, «Policy on trade sanctions 2026», 28. jan 2026. https://s21.q4cdn.com/815767348/files/doc_downloads/policies/2026/POLICY-ON-TRADE-SANCTIONS-2026-ENG-accept.pdf
- F8 – Europris ASA / FMR LLC, «Major Shareholder Disclosure Notification», NewsWeb 14. okt 2026 (terskel krysset 13. okt 2026).
- F9 – oslo-quant-dashbordet, statisk kopi «EPR – Oslo Børs dashboard», 25. nov 2026 (sluttkurs, P/E, meldinger, shortregisteret, innsidehandel; Yahoo Finance via lageret).

**Konkurrenter og marked (K)**
- K1 – Rusta, «Bokslutskommuniké/Delårsrapport Q4 2025/26», 9. jun 2026. https://storage.mfn.se/5c229138-2d60-45e3-aba1-2dd4c19d1d5a/rusta-delarsrapport-q4-25-26-sv.pdf
- K2 – Rusta, «14 nya varuhus i höst …», 26. aug 2026. https://www.inderes.dk/en/releases/14-nya-varuhus-i-host-nar-rusta-fortsatter-vaxa-pa-samtliga-marknader
- K3 – Jula, «Record start for Jula – increases by half a billion», 30. jun 2026. https://news.cision.com/jula-ab-jula/r/record-start-for-jula---increases-by-half-a-billion,c4368034
- K4 – 21st.ai, Jula Norge AS (org.nr. 890036732), udatert. https://21st.ai/en/companies/591440/no/lorenskog/-/org-number-890036732-jula-norge-as/summary
- K5 – Biltema Norge, «Redegjørelse for aktsomhetsvurderinger 2025», 2026. https://episerver.biltema.no/contentassets/5909ab55313247f7ad9e32c97f590f4d/redegjorelse-for-aktsomhetsvurderinger-2025.pdf
- K6 – 21st.ai, Biltema Norge AS (org.nr. 882692302), udatert. https://21st.ai/en/companies/878183/no/jessheim/-/org-number-882692302-biltema-norge-as/summary
- K7 – Clas Ohlson, «Clas Ohlson's sales increased in October …», 6. nov 2026. https://www.inderes.dk/releases/clas-ohlsons-sales-increased-in-october-compared-to-the-previous-year-2; butikktall per land fra søkeutdrag (250. butikk, 4. jun 2026).
- K8 – 21st.ai, Normal Norge AS (org.nr. 917019738), udatert; FINN-annonse https://www.finn.no/457902431 (~apr 2026).
- K9 – 21st.ai, JYSK AS (org.nr. 947477129), udatert. https://21st.ai/en/companies/605437/no/oslo/-/org-number-947477129-jysk-as/summary
- K10 – 21st.ai, Nille AS (org.nr. 918468919), udatert; karrierestart.no/ledig-stilling/2993922 (2026).
- K11 – Dagligvarehandelen, «Dagligvarefasiten 2026» (NIQ), 2. jun 2026. https://www.dagligvarehandelen.no/files/2026/06/02/Dagligvarefasiten_2026.pdf
- K12 – Action, FY2025-melding, 29. jan 2026. https://company.action.com/?p=5689
- K13 – Tek.no, «Rapport: Nordmenn på Temu-toppen i Norden» (overskrift), 27. mai 2025. https://www.tek.no/nyheter/nyhet/i/KM4o74/rapport-nordmenn-paa-temu-toppen-i-norden
- K14 – PostNord, «Cross-border shopping & marketplaces in Norway, spring 2026», våren 2026. https://www.postnord.com/insights/norway/norway-spring-2026/cross-border-shopping-marketplaces-in-norway-spring-2026/
- K15 – Regjeringen, «Spørsmål og svar … («Temu-tollen»)», jul 2026 (kun søkeutdrag; siden blokkerer automatisk henting). https://www.regjeringen.no/no/aktuelt/sporsmal-og-svar-om-hvordan-eus-nye-tollavgift-pa-lavverdiforsendelser-pavirker-norge-temu-tollen/id3169027/
- K16 – Regjeringen, «Regjeringen foreslår lavere tollavgift», 7. okt 2026 (søkeutdrag). https://www.regjeringen.no/no/aktuelt/regjeringen-foreslar-lavere-tollavgift/id3174660/
- K17 – Placera, «Rusta: 4 nya varuhus, summerar öppningarna 2026 till 27 st» (overskrift), 11. nov 2026. https://www.placera.se/telegram/rusta-4-nya-varuhus-summerar-oppningarna-2026-till-27-st-20261111
- K18 – Tokmanni, halvårsrapport jan–jun 2026 (søkeutdrag om Dollarstore-nettverket), aug 2026. https://www.inderes.dk/en/releases/tokmanni-group-corporation-half-year-financial-report-january-june-2026-solid-performance-in-tokmanni-segment-progress-in-dollarstore-segment-in-the-second-quarter-of-2026
- K19 – Allabolag, Jula AB, udatert. https://www.allabolag.se/bokslut/jula-ab/skara/jc3a4rnvaror/2JZRTAKI5YEU5
- K20 – Biltema Sweden, «Biltema går mot strömmen under Black Week», 27. nov 2025, https://www.mynewsdesk.com/se/biltema-sweden/pressreleases/biltema-gaar-mot-stroemmen-under-black-week-3418566; Allabolag https://www.allabolag.se/5562973320
- K21 – Syna, Normal Sweden AB, udatert, https://upplysningar.syna.se/foretag/5591189617/normal-sweden-ab; Realtid, «Normal trotsar butiksdöden» (overskrift), 23. okt 2024.
- K22 – Lidl Sverige pressrom (jan 2026, søkeutdrag). https://via.tt.se/pressrum/lidl-sverige/r?publisherId=2265114
- K23 – Affärsvärlden, «Afv avslöjar: Så många miljarder omsätter kinesiska jättarna i Sverige» (overskrift + tall), 22. nov 2025. https://www.affarsvarlden.se/reportage/afv-avslojar-sa-manga-miljarder-omsatter-kinesiska-jattarna-i-sverige
- K24 – Svensk Handel, «Ny tullavgift dämpar lågprishandeln från Asien», 22. okt 2026. https://via.tt.se/pressmeddelande/4609921/ny-tullavgift-dampar-lagprishandeln-fran-asien?publisherId=1718444
- K25 – Realtid, «EQT riskerar förlora 15 miljarder kronor» (overskrift; Top-Toy-konkursen), ~12. jul 2026. https://www.realtid.se/bors-finans/eqt-riskerar-forlora-15-miljarder-kronor/
- K26 – TV4/TT, «Miljardvinst för butikskedjan Normal» (overskrift), 29. okt 2026. https://www.tv4.se/artikel/tt-261029-danmarknormal1-5c9bb48d/miljardvinst-for-butikskedjan-normal

**Børsnoterte sammenlignbare selskaper (P)**
- P1 – Tokmanni Group, «Business Review January–September 2026», 6. nov 2026. https://mfn.se/all/a/tokmanni-group/tokmanni-group-oyj-tokmanni-group-corporations-business-review-january-september-2026-84894486
- P1b – Tokmanni Group, regnskapsomtale av joint venture i Shanghai med Europris (søkeutdrag), udatert; P1c – «Change in Tokmanni Group's Executive Team: Chief Sourcing and Buying Officer Juha Valtonen …», jan 2026. https://www.inderes.dk/releases/tokmanni-group-oyj-change-in-tokmanni-groups-executive-team-chief-sourcing-and-buying-officer-juha-valtonen-to-pursue-new-opportunities-outside-the-company
- P2 – Rusta, «Interim report Q1 26/27», 9. sep 2026. https://storage.mfn.se/a90c5848-eeba-4465-b87c-cfa7440058e3/rusta-interim-report-q1-2026-2027.pdf
- P3 – Clas Ohlson, «Interim Report Q1 2026/27», 3. sep 2026. https://www.inderes.se/en/releases/clas-ohlson-interim-report-q1-202627
- P4 – B&M European Value Retail, «FY27 Interim Results», 12. nov 2026. https://www.investegate.co.uk/announcement/rns/b-m-european-value-retail-s-a-di---bme/fy27-interim-results-/9871248; butikktall: https://www.retail-insight-network.com/?p=134651 (13. nov 2026)
- P5 – 3i Group, «Results for the year to 31 March 2026», 14. mai 2026, https://www.3i.com/media/04oheewu/3i-group-press-release-fy26.pdf; «Half-year Financial Report», 12. nov 2026, https://www.investegate.co.uk/announcement/rns/3i-group--iii/half-year-financial-report/9871280
- P6 – Dollarama, «Dollarama Reports Fiscal 2027 Second Quarter Results», 16. sep 2026. https://www.newswire.ca/news-releases/dollarama-reports-fiscal-2027-second-quarter-results-863412551.html
- P7 – Dollar General, «Second Quarter 2026 Results» (8-K Ex. 99), 27. aug 2026. https://www.sec.gov/Archives/edgar/data/0000029534/000110465926101918/tm2623914d1_ex99.htm
- P8 – Kid ASA, «Third quarter 2026 results», 5. nov 2026, https://www.inderes.dk/en/releases/kid-asa-third-quarter-2026-results; «Revenues for the third quarter of 2026», 8. okt 2026
- P9 – Outlet Group, «Interim report Q3 2026», 12. nov 2026. https://outletgroup.com/storage/56/outlt-26q3-report.pdf
- P10 – Five Below, «Second Quarter Fiscal 2026 Financial Results» (8-K Ex. 99.1), 2. sep 2026. https://www.sec.gov/Archives/edgar/data/0001177609/000117760926000023/q22026fivebelowexhibit991.htm
- P11 – Pepco Group, «Interim results for six months ended 31 March 2026», 21. mai 2026. https://www.pepcogroup.eu/media-news/interim-results-for-six-months-ended-31-march-2026/

**Makro (M)**
- M1 – Norges Bank, «Styringsrenten uendret på 4,5 prosent», 5. nov 2026, https://www.norges-bank.no/aktuelt/nyheter/Pressemeldinger/2026/2026-11-05-rente/; rentemøtet 24. sep 2026; Pengepolitisk rapport 3/26 (23.–24. sep 2026)
- M2 – Sveriges Riksbank, «Policy rate raised to 2 per cent», 4. nov 2026, https://www.riksbank.se/en-gb/monetary-policy/monetary-policy-report/2026/monetary-policy-decision-november-2026/; Monetary Policy Report Sep 2026 (24. sep 2026)
- M3 – SSB, Konsumprisindeksen (okt 2026), 10. nov 2026. https://www.ssb.no/kpi
- M4 – SCB, «Konsumentprisindex (KPI), oktober 2026», 12. nov 2026; tabell KPI2020COICOP2M (api.scb.se).
- M5 – SSB, Konjunkturtendensene, 15. sep 2026 (tabell KT); TBU, foreløpig rapport, 13. feb 2026 (sekundærkilde); Norges Bank PPR 3/26.
- M6 – Norges Bank, valutakurser (SDMX EXR), hentet 27. nov 2026, https://data.norges-bank.no/api/data/EXR/B.USD+EUR+CNY+SEK.NOK.SP; Riksbanken SWEA (SEKUSDPMI, SEKEURPMI, SEKCNYPMI)
- M6a – SSB, Varehandelsindeksen (okt 2026), 27. nov 2026. https://www.ssb.no/varehandel-og-tjenesteyting/varehandel/statistikk/varehandelsindeksen
- M6b – SCB, «Turnover in retail trade, September 2026», 29. okt 2026.
- M7a – Finans Norge, «Det høyeste spareønsket noensinne», 10. nov 2026. https://www.finansnorge.no/artikler/2026/11/det-hoyeste-spareonsket-noensinne/
- M7b – Konjunkturinstitutet, «Ytterligare försämring av konsumentförtroendet», 27. nov 2026. https://www.konj.se/publikationer/konjunkturbarometern/2026-11-27-ytterligare-forsamring-av-konsumentfortroendet/
- M8 – Tolletaten, «EU innfører kontrollgebyr på fjernsalg», 3. nov 2026, https://www.toll.no/no/om-oss/aktuelt-fra-tolletaten/eu-innforer-kontrollgebyr-pa-fjernsalg; Tolletaten, «The VOEC scheme», https://toll.no/en/online-shopping/the-voec-scheme; Regjeringen, «Høring av endringer i helligdagsfredloven – unntak for kino» (høringsfrist 15. mai 2026)
- M9 – Drewry, «World Container Index», 26. nov 2026, https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry; DCN, «World Container Index – 20 November 2025», 21. nov 2025

## Tillegg 27. nov 2026 – rettelser og hva modellen bygger på

- **ÖoB-datoen (rettet etter primærkilden).** De to kollegaene var uenige: denne siden sa «13. des 2019», kildeoversikten sa «20 % siden juni
  2018». Årsrapporten 2019 sier begge deler: note 15 (s. 87) – «In June 2018, the group acquired 20 per cent of Runsvengruppen AB» (posten er
  regnskapsført som tilknyttet selskap med resultatandel for 2018), og styrets beretning (s. 12 og 15) – kjøpet ble «completed … on 13 December
  2019, with payment in Europris shares» (selgerreversen konvertert til aksjer). Riktig formulering: eid 20 % fra juni 2018, oppgjort i aksjer
  13. des 2019. Tabellen i avsnitt 2 er rettet; KILDER.md var riktig.
- **Utsatt skattefordel.** Konsernet har en balanseført utsatt skattefordel på NOK 113 mill. for svenske underskudd (AR25 note 11 s. 155), men
  inntektsfører ikke skatt på tapene i 2026 (Q3-26 s. 5). Modellen: 22 % skatt på Norge, ingen skatt på svenske tap, og ingen skatt på svenske
  overskudd så lenge underskuddene (ca. NOK 0,9 mrd ved utgangen av 2033 i basisscenarioet) varer.
- **«Provisions» 30. sep 2026 (NOK 203,5 mill. mot 39,8 ved årsskiftet).** Q3-rapporten forklarer ikke linjen. Den var 207,7 også 30. sep 2025,
  så det er et mønster i delårsbalansen, ikke noe nytt; økningen siden årsskiftet (163,7) er nær årets skattekostnad etter ni måneder (162,6),
  mens betalbar skatt falt til 25,3 etter at NOK 281 mill. ble betalt. Vår lesning (ikke bekreftet): periodisert skatt føres som avsetning i
  delårsbalansen. Modellen behandler den som kortsiktig gjeld i broen fra 30. sep til årsslutt.
- **ÖoBs margin i basisscenarioet.** Pilotregnestykket (+12,5 % salg og +2,5 pp bruttomargin per ombygd butikk) gir rundt 3 % EBIT bare hvis
  kostnadene står stille i reelle termer. 2026 viste opex +6 % i SEK og stigende husleie og avskrivninger. Med kostnader som vokser med svensk
  lønn og KPI lander basisscenarioet på ~1 % EBIT fra 2029 (se europris_data._sweden_path). Det er en vurdering for Oscar (case.md).
