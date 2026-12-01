# Norwegian Air Shuttle – forståelse før modellen (27. november 2026; kontrollert og rettet 29. november 2026)

Skrevet før `nas_data.py` bygges, parallelt med at regnskapstallene samles inn (`KILDER.md` skrives av kollegaen). Denne siden
har sin egen kildeliste nederst. **F** står for Norwegians egne dokumenter (NewsWeb-numre), **K** for konkurrenter og markedsdata,
**P** for børsnoterte sammenlignbare selskaper, **R** for drivstoff, valuta, karbon og avgifter, og **M** for makro. Alle kilder ble
lest 27. nov 2026. **EST** betyr at jeg har regnet det selv, med inndataene oppgitt. Det er en analyse for et case-studium, ikke
personlig investeringsrådgivning. Oscar har sett på aksjen separat i en studentkonkurranse; den vurderingen er holdt helt utenfor
denne siden, og oksene og bjørnene er gitt like mye plass.

Alle tall er i NOK når ikke annet står. «Norwegian» er flyselskapssegmentet, «Widerøe» er regionalsegmentet, «konsern» er begge.

## 0. Selskapet i én setning, og hva som er nytt

Norwegian er Nordens største kortdistanse-lavprisselskap målt i kapasitet i Norge (98 Boeing 737, hvorav 39 MAX 8, 30. sep 2026) og
har siden 12. jan 2024 eid regionalselskapet Widerøe (50 Dash 8 og E190-E2) [F1 s. 7–8; F5 note 4]. Konsernet fraktet 27,3 mill.
passasjerer i 2025, hadde en omsetning på NOK 37,6 mrd og en EBIT på NOK 3,7 mrd (9,9 %) [F4; F5]. De siste tolv månedene til Q3 2026
var omsetningen NOK 38,6 mrd og EBIT NOK 1,9 mrd (EST: Q4-25 + Q1–Q3 26 = 8 522 + 6 904 + 10 408 + 12 739, og 21 − 220 − 603 + 2 728).
Uten tapet på NOK 733 mill. for EU ETS-plikten for 2020 (Høyesterett, Q2 2026) er LTM-EBIT NOK 2,66 mrd, 6,9 % (EST) [F2; F1 note 7].

**Tre ting er nye siden 2025, og de endrer caset:**

| Hva | Tall | Kilde |
|---|---|---|
| **Kjøpet av Nordic Leisure Travel Group (NLTG: Ving, Spies, Tjäreborg, Globetrotter, Sunclass Airlines)**, kunngjort 16. jun 2026 | ~SEK 7,94 mrd = SEK 3,5 mrd kontant + 300 mill. nye aksjer (5-dagers VWAP NOK 14,95) + inntil 30 mill. aksjer fastsatt i Q4 2026. NLTG LTM mar 2026: omsetning SEK 17 mrd, justert EBITDA SEK 1 024 mill., justert EBITA SEK 768 mill. Godkjent på EGF 8. jul 2026; prospekt 16. okt, tillegg 26. nov 2026. **Venter på EU-konkurransegodkjenning**, lukking målsatt innen utgangen av 2026. Kontantdelen finansieres med kontanter og en planlagt obligasjon på ~SEK 2,5 mrd | F6 (msg 676265), F1 s. 3, F3 lysark 11, 19 |
| **Drivstoffsjokket i 2026** (krig med Iran fra begynnelsen av mars, Hormuz-stredet stengt/blokkert i perioder) | Jet USGC snitt 2026 hittil USD ~1 175/t mot 701 i 2025 (EST); toppen USD ~1 561/t 15. sep 2026 | R1, R2 |
| **Utvanning og kapitalavkastning:** de evigvarende obligasjonene ble konvertert i 2025, og selskapet har betalt utbytte to ganger | 91,36 mill. nye aksjer i mai–jun 2025 → 1 055 238 919 aksjer; utbytte NOK 0,90 (aug 2025) og 0,80 (mai 2026) | F7, F8 |

**EST – utvanningen fra NLTG:** 300 mill. nye aksjer på 1 055,2 mill. er +28,4 %; med de ekstra 30 mill. +31,3 %. De nye aksjene blir
22,1–23,8 % av den utvidede aksjemengden. Selgerne (Strawberry ~8,9 %, Altor ~8,9 %, TDR ~4,4 % etter transaksjonen) har 180 dagers
bindingstid [F6].

**EST – prisen på NLTG:** SEK 7,94 mrd / justert EBITA SEK 768 mill. = 10,3x EBITA, eller 7,8x justert EBITDA (før NLTGs egen gjeld,
som ikke er hentet – «ikke tilgjengelig»). Selskapet sier kjøpet øker konsernets omsetning med nær 50 % og løfter den underliggende
marginen med ~2 pp i 2027 [F6].

Konsekvensen for analysen: modellen må bygges på **to omfang** – dagens konsern (Norwegian + Widerøe), der historikken finnes, og
pro forma med NLTG fra 2027, der bare én LTM-periode er offentlig. Inntil EU-godkjenningen er kommet, er NLTG en binær hendelse.

## 1. Forretningsmodellen

### 1.1 Nettverket og inntektsfordelingen

- **Baser:** lokale baser i Norge, Sverige, Danmark, Finland, Spania og Latvia; to AOC-er (norsk og svensk) [F5 s. 12].
- **Ruter:** over 380 ruter i salg, pluss nær 100 Widerøe-ruter [F3 lysark 3].
- **Posisjon:** største flyselskapskonsern i Norge målt i kapasitet, nest størst i Danmark, Sverige og Finland [F5 s. 10]. Avinors
  rangering for mars 2026 har Norwegian som nr. 1 i passasjerer ved Avinor-lufthavnene, foran SAS, Widerøe, KLM og Lufthansa [K1c].
- **Fordeling av kapasitet** på Norge innenlands / Norden / Europa-fritid oppgis **ikke** («ikke tilgjengelig»). Bare inntekt etter
  avreiseland publiseres:

| Avreiseland, NOK mill. | 2024 | 2025 | 9M 2025 | 9M 2026 | Andel 2025 |
|---|---|---|---|---|---|
| Norge | 17 892 | 18 788 | 14 388 | 14 855 | 49,9 % |
| Spania | 4 619 | 4 784 | 3 622 | 3 654 | 12,7 % |
| Danmark | 3 199 | 3 301 | 2 616 | 2 669 | 8,8 % |
| Sverige | 2 797 | 3 231 | 2 480 | 2 680 | 8,6 % |
| Storbritannia | 1 101 | 1 209 | 916 | 949 | 3,2 % |
| Finland | 904 | 952 | 687 | 684 | 2,5 % |
| Italia, Frankrike, Tyskland, Hellas | 2 309 | 2 559 | 2 111 | 2 244 | 6,8 % |
| Andre | 2 496 | 2 823 | 2 303 | 2 315 | 7,5 % |
| **Konsern** | **35 317** | **37 646** | **29 123** | **30 050** | 100 % |

Kilde: F5 note 6 s. 134; F1 note 3 s. 19. Andeler EST.

**Lesning (EST):** Widerøe (NOK 7,9 mrd i 2025) flyr nesten bare i Norge. Hvis hele Widerøe-omsetningen ligger i «Norge», er Norges andel
av Norwegian-segmentet alene ~37 % (EST: (18 788 − 7 903) / (37 646 − 7 903)). Halvparten av konsernets inntekter og nær to tredeler av
Norwegian-segmentets inntekter oppstår altså utenfor Norge. Det er en **naturlig valutasikring**: en sterk krone senker inntektene i NOK
samtidig som den senker USD-kostnadene. Selskapet skriver selv at sterkere NOK trekker ned yielden i vinter [F3 lysark 8].

### 1.2 Trafikk og enhetstall

| | 2024 | 2025 | Q1 26 | Q2 26 | Q3 26 | Q3 25 |
|---|---|---|---|---|---|---|
| Passasjerer konsern (mill.) | 26,43 | 27,25 | 5,17 | 7,77 | 8,75 | 8,41 |
| Passasjerer Norwegian (mill.) | 22,63 | 23,12 | 4,24 | 6,66 | 7,64 | 7,28 |
| ASK Norwegian (mill.) | 36 531 | 37 640 | 6 820 | 11 019 | 12 335 | 11 710 |
| Kabinfaktor Norwegian | 85,0 % | 85,8 % | 87,6 % | 82,5 % | 88,5 % | 88,3 % |
| Kabinfaktor Widerøe | 72,3 % | 73,2 % | 70,2 % | 72,8 % | 76,1 % | 77,5 % |
| Yield Norwegian (NOK/RPK) | 0,90 | 0,91* | 0,84 | 0,91 | 0,97 | 0,98 |
| RASK Norwegian (NOK/ASK) | 0,76 | 0,78 | 0,74 | 0,75 | 0,86 | 0,86 |
| CASK Norwegian | 0,73 | 0,73 | 0,78 | 0,72 | 0,69 | 0,64 |
| CASK ekskl. drivstoff Norwegian | 0,50 (0,52 justert) | 0,50 (0,52 justert) | 0,54 | 0,50 | 0,46 | 0,42 |

Kilde: F9 s. 4–5; F4; F2; F10; F1 s. 5. *Årsrapportens tekst (s. 16) sier 0,94 (+2 %) for 2025, mens tabellene sier 0,91 – motstrid,
tabellen brukes. Definisjonene: RASK = billettinntekt + flyrelaterte tilleggsinntekter / ASK; CASK = driftskostnader inkl. flyleie og
avskrivninger, ekskl. nedskrivninger og andre gevinster/tap, / ASK [F1 s. 31].

- **Gevinster forstyrrer kostnadsserien.** CASK ekskl. drivstoff i 2025 er pyntet av NOK 858 mill. i gevinst på kjøp av leasede fly; justert
  er den 0,52 (+5 %) [F5 s. 16]. Q3 2026 er +10 % rapportert, men +4 % justert for gevinsten på NOK 269 mill. i Q3 2025 [F1 s. 7].
- **EST 9M 2026:** Norwegian ASK 30 174 mill., RPK 25 986 mill., kabinfaktor 86,1 %, 18,54 mill. passasjerer; CASK ekskl. drivstoff
  justert for kjøpsgevinster ~0,51 både i 9M 2025 og 9M 2026.
- **Gjennomsnittlig reiselengde (EST):** 32 305 mill. RPK / 23,12 mill. passasjerer = ~1 400 km i 2025. Kortere enn Wizz, lengre enn
  Widerøe; relevant når enhetskostnadene sammenlignes (avsnitt 3).

### 1.3 Tilleggsinntekter, lojalitet og bedriftsmarkedet

- **Tilleggsinntekter (konsern):** NOK 4 561 mill. (2024), 4 794 mill. (2025, ~12,7 % av omsetningen, EST), 4 046 mill. (9M 2026).
  Per Norwegian-passasjer: NOK 195 (2024), 200 (2025), 224 i Q3 2026 mot 207 i Q3 2025 [F5 s. 15–16; F1 s. 7, 12].
- **Norwegian Reward:** medlemmene tjener «CashPoints» på flyreiser, Bank Norwegian-kredittkortet og >50 partnere; poengene utløper etter
  24 måneder og inntekten periodiseres. Forpliktelsen falt fra NOK 521 mill. (1. jan 2025) til 354 mill. (31. des 2025): 277 utstedt,
  273 innløst, 170 utløpt. Lojalitetsinntekt i andre inntekter NOK 171 mill. (2025) mot 143 (2024) [F5 s. 165, note 6]. Medlemmer: «over
  fire millioner» i Norden [F5 s. 10]; over 10 millioner totalt [F1 s. 2]. Fem nye statusnivåer fra sep 2026 [F3 lysark 9]. Widerøe ble
  med i Reward (kunngjort sep 2025).
- **Spenn:** lojalitetsvaluta lansert nov 2024 sammen med Strawberry; Reitan Retail ble likeverdig medeier 29. apr 2025. Norwegian eier
  32,4 % av Spenn Group AS (felleskontrollert) [F5 note 5]. REMA 1000 gikk live i juni 2026; 3,1 mill. opptjenere og 7,6 mrd Spenn opptjent
  [F10b lysark 8]. **Økonomien** (Norwegians resultatandel, verdsettelse) oppgis ikke («ikke tilgjengelig»). Lesning: Spenn er en opsjon, og
  Strawberry blir samtidig stor aksjonær gjennom NLTG.
- **Bedriftsmarkedet:** Norwegian vokser i bedriftspassasjerer og -inntekter i 2025–26 og fikk nye statlige rammeavtaler med DFØ (Norge) og
  Kammarkollegiet (Sverige) [F10b lysark 8]. SAS opplyser at SAS ble rangert som nr. 1 på alle store innenlands- og europaruter i DFØ-avtalen
  (parallelle avtaler) [K4c]. Forsvaret (FLO) har gått over til Norwegian og Widerøe [K4f]. Equinor valgte SAS i en treårsavtale fra 1. feb
  2027 [K4d]. Avinors data, gjengitt av Norwegian i 2025, viste norsk bedriftsreising fortsatt under 2019 (innenlands −11 %, utland −15 %) –
  kilden er kun funnet via søkeutdrag (svak kilde). Avtaleverdier: «ikke tilgjengelig».

### 1.4 Widerøe

| NOK mill. | 2024 | 2025 | 9M 2025 | 9M 2026 | Q3 2026 |
|---|---|---|---|---|---|
| Omsetning | 7 241 | 7 903 | 5 932 | 6 077 | 2 118 |
| EBITDAR | 1 171 | 1 314 | 978 | 1 082 | 454 |
| EBIT | 499 | 585 | 461 | 473 | 242 |
| EBIT-margin | 6,9 % | 7,4 % | 7,8 % (EST) | 7,8 % (EST) | 11,4 % |
| FOT/PSO-inntekt (i passasjerinntekt) | ikke oppgitt | 2 250 | 1 655 | 1 749 | 582 |

Kilde: F5 s. 16–17; F1 note 3, 5.

- **Kjøpet:** 100 % fra 12. jan 2024, kontant; endelig pris NOK 1 013 mill. (netto kontantutgang 1 000 mill.), goodwill 119 mill.
  [F5 note 4]. Konkurransetilsynet varslet mulig forbud 17. nov 2023 (overlapp Bergen–Stavanger og Bergen–Trondheim), men godkjente uten
  vilkår 21. des 2023 (A2024-1) [K9].
- **FOT-rutene (statlig kjøp):** FOT-inntekten var 28 % av Widerøes omsetning i 2025 (EST: 2 250 / 7 903). Kontraktene fra 1. apr 2024
  (tildelt DAT, Widerøe og Lufttransport, makspriser halvert) løper til **31. okt 2027 i Sør-Norge** og **31. okt 2028 i Nord-Norge**;
  Finnmark/Nord-Troms-pakken fra 1. apr 2022 (Widerøe vant nesten alle rutene) løper også til 31. okt 2028 [K10a; K10b]. Ny konkurranse for
  Sør-Norge 1. nov 2027–31. okt 2031 ble utlyst på nytt 15. jun 2026 etter at Stortinget stoppet den første [K10c]. For Nord-Norge fra
  1. nov 2028 er Oslo Economics' utredning på høring til 15. des 2026, med utlysning planlagt våren 2027 [K10d]. Budsjettforliket for 2027
  har et verbalvedtak om å beholde dagens lufthavnstruktur i neste nordnorske FOT-anbud [R8b]. Antall FOT-ruter Widerøe flyr: «ikke
  tilgjengelig» (regjeringen.no blokkerer automatisk lesing).
- **Statens budsjett, kap. 1310 post 70 «Kjøp av innenlandske flyruter»:** NOK 2 036 mill. (2024, budsjett etter revidert; opprinnelig 1 934,6, regnskap 2 063,0), 2 498,8 mill. (2026, vedtatt – **kontrollert**, Innst. 13 S (2025–26)), 2 583,1 mill.
  (2027, forslag; +3,4 % EST) [R9a; R9b]. FOT-prisene i Sør-Norge økes 20 % fra høsten 2027 med drivstoff som begrunnelse (Nettavisen, 25. apr
  2026; overskrift) [R9c].
- **Flåten:** 51 fly ved utgangen av 2025 (30 Dash 8 Classic, 18 Dash 8-400, 3 E190-E2); 50 per Q3 2026 (47 Dash 8 + 3 E2). Widerøe eier 42
  av 51 [F5 s. 12, 28, 145]. To E195-E2 kommer i Q1 2028 på leie [F11 (msg 686540, 16. nov 2026)]. Dash 8 Classic-flåten er gammel; når og
  hvordan den erstattes, er den store langsiktige investeringen i Widerøe (fornyelsesplan: «ikke tilgjengelig»).
- **Bakkeoperasjoner og teknikk:** Widerøe Ground Handling på 41 lufthavner (~1 900 ansatte), Widerøe Technical Services i Bodø; 3 628 ansatte
  totalt; fem baser (Tromsø, Bodø, Oslo, Torp, Bergen); ~120 000 flygninger i 2025 [F5 s. 12, 14].
- **Synergier:** «Focus 500» skal gi NOK 500 mill. underliggende forbedring mot 2024 [F2b lysark 18]. Overgangstrafikk Widerøe–Norwegian
  +33 % i Q2 2026 og +21 % hittil i år per Q3 [F10b lysark 6; F3 lysark 6]. Widerøe-kapasiteten faller ~3 % i 2027 fordi kapasitet flyttes til
  Norwegian [F1 s. 11]. En synergitall for selve oppkjøpet er ikke oppgitt.

### 1.5 Sesong og hvordan kapasiteten styres

| Konsern-EBIT, NOK mill. | Q1 | Q2 | Q3 | Q4 | År |
|---|---|---|---|---|---|
| 2024 | −763 | 595 | 2 133 | −93 | 1 873 |
| 2025 | −611 (inkl. gevinst 589) | 1 250 | 3 071 (inkl. gevinst 269) | 21 | 3 732 |
| 2026 | −220 | −603 (213 ekskl. andre tap; ETS-tap 733) | 2 728 | – | 9M: 1 905 |

Kilde: F9 note 12; F4 note 11; F1 note 7. Omsetning per kvartal 2025: 6 582 / 10 289 / 12 252 / 8 522; 2026: 6 904 / 10 408 / 12 739.

- **Q3 er hele året:** Q3 ga 164 % av årets EBIT i 2025 (EST: 3 071 / 3 732) – vinterhalvåret taper penger.
- **Fleksing:** vintermånedene flys 25–40 % under oktobernivået, men vinterproduksjonen er «marginalt» opp år/år [F1 s. 3; F3 lysark 8].
  Q4 2025 ASK −3 % og Q1 2026 −6 % år/år. I Q3 2026 var 94 fly i snitt i drift av 98, i oktober 91 [F1; F12 (okt-trafikk)]. Innleie
  (wet lease) var høy i 2024–25 fordi Boeing-leveransene var forsinket, og «betydelig redusert» i Q3 2026 [F1 s. 6]. Hvor mange fly som
  parkeres eller leies ut om vinteren, oppgis ikke («ikke tilgjengelig»).
- **Q1 2027:** kapasiteten kuttes med mer enn 5 % mot opprinnelig plan på grunn av drivstoffprisen og kansellerte Dubai-ruter [F1 s. 11].

### 1.6 Kostnadsbasen

| Konsern, NOK mill. | 2024 | 2025 | Andel av opex 2025 (EST) | 9M 2025 | 9M 2026 | Endring 9M |
|---|---|---|---|---|---|---|
| Personal | 7 959 | 8 645 | 25 % | 6 353 | 6 812 | +7,2 % |
| Drivstoff | 9 377 | 9 573 | 28 % | 7 461 | 8 101 | +8,6 % |
| Lufthavn og flysikring | 3 495 | 4 204 | 12 % | 3 302 | 3 327 | +0,8 % |
| Handling | 2 588 | 2 692 | 8 % | 2 086 | 2 058 | −1,3 % |
| Teknisk vedlikehold | 1 187 | 1 316 | 4 % | 981 | 1 028 | +4,8 % |
| Andre driftskostnader | 3 514 | 3 738 | 11 % | 2 785 | 2 955 | +6,1 % |
| Flyleie, avskrivninger | 5 034 | 4 155 | 12 % | 2 946 | 3 667 | +24,5 % |

Kilde: F9; F5; F1 s. 12. Andeler og endringer EST; summen ekskluderer andre gevinster/tap.

- **Kostnadsveiledningen for 2026 er forbedret** fra «lav ensifret økning» (feb og apr 2026) til **uendret mot 2025** (jul og okt 2026) for
  Norwegians underliggende CASK ekskl. drivstoff [F4b lysark 20; F2b lysark 20; F10b lysark 22; F3 lysark 21].
- **Program X:** ~NOK 400 mill. i årlig takt ved utgangen av 2025; målet er hevet til **>NOK 1,25 mrd** årlig gjentakende forbedring innen
  utgangen av 2026 (mot 2024, konstant valuta og drivstoff). Levert NOK 196 mill. i Q1 og 321 mill. i Q2 2026 [F5 s. 11; F2b; F10b; F3].
- **Lønn og avtaler:** pilotavtalen for ~690 Norge-baserte piloter kom gjennom mekling 1. jun 2024 [F13]. Jeg fant **ingen** streik eller
  lønnsoppgjørstall for Norwegians eller Widerøes besetning i 2025–2026 i primærkildene («ikke tilgjengelig»). Frontfaget 2026 var 4,4 % [M5].
  HK-streiken for bakke- og kontoransatte (Norwegian Air AS og Widerøe Ground Handling) ble avverget i mekling 13. aug 2026 [F14]. En
  flygelederstreik fra 21. aug 2026 trakk regulariteten i august ned til 98,9 % [F12].
- **Lufthavnsavgifter:** lufthavn og flysikring +16 % i Q4 2025 på grunn av høyere avgifter fra 2025 [F4b lysark 13]. Avinors satser fra
  1. feb 2026: startavgift NOK 121 (91 i 2025), passasjeravgift NOK 99 (88), sikkerhetsavgift 75 (67) fra 1. jan 2026 [R10] (kilden er
  Luftfartstilsynets AIC via søkeindeks). For 2027 er Avinors start- og passasjeravgifter rapportert opp 14 % (NHO Luftfart via søkeutdrag) – **ikke bekreftet: Avinor har ikke publisert 2027-satser (29. nov 2026), tallet er tatt ut av modellen**; 2026-nivåene er bekreftet i Avinors Service Catalogue 2026 (startavgiften er per 1 000 kg MTOW i 6–75 t-båndet); Avinor får nesten ikke lenger statstilskudd (NOK 272 mill. mot 1,97 mrd) og betaler ikke utbytte
  2026–2030 [M8a].
- **Vedlikehold:** Lufthansa Technik i Budapest (skrog), GE og Safran (motorer); 11 LEAP-1B reservemotorer kjøpt for levering 2027–28
  [F5 s. 14; F15].
- **Leie:** samlede leiebetalinger NOK 3 094 mill. (2025) og 3 072 mill. (2024) [F5 note 16].
- **Ansatte:** 8 992 ved utgangen av 2025 (7 398 årsverk): kabin 2 660, cockpit 1 818, øvrige 4 514; Norwegian 5 364, Widerøe 3 628
  [F5 s. 10, note 7].

### 1.7 Flåten og Boeing-ordren

| | Utgangen av 2024 | Utgangen av 2025 | 30. sep 2026 | Sommer 2027 (plan) | Sommer 2028 (plan) |
|---|---|---|---|---|---|
| Norwegian, fly totalt | 86 | 95 | 98 | ~100 | 103 |
| hvorav 737 MAX 8 | 22 | 35 | 39 | 49 | 64 |
| hvorav 737-800 | 64 (EST) | 60 | 59 (EST) | 51 | 39 |
| Eid / leaset | – | 17 / 78 | ~20 / 78 (EST) | – | – |

Kilde: F9; F5 s. 14, 28, 145; F1 s. 7–9; F3 lysark 19. Gjennomsnittsalder: «ikke tilgjengelig».

- **Ordren:** 50 MAX 8 bestilt i mai 2022 med opsjon på 30; opsjonene ble utøvd 26. sep 2025 → 80 faste, siste levering 2031 [F16]. Levert av
  80: 5 (okt 2025, apr 2026, tre i Q3 2026); to til i Q4 2026; 75 gjenstår [F1 s. 9]. Forskuddsbetalinger NOK 3 474 mill.
- **Forpliktelser:** NOK 43 010 mill.: Q4 2026 1 093; 2027 8 295; 2028 7 874; 2029 7 113; 2030 11 822; 2031+ 6 813 [F1 note 13]. Netto
  gjenstående betalinger før 2028 under NOK 0,5 mrd etter planlagt finansiering [F3 lysark 16]. Av de første 25 leveransene skal 13 eies og
  12 gå i salg-og-tilbakeleie [F9 s. 2].
- **Forsinkelser og kompensasjon:** Boeing-forsinkelsene ga ekstra innleiekostnad i 2024–25; kompensasjonen er ført som reduksjon i leie og
  avskrivninger, men **beløpet oppgis ikke** [F5 note 16; F1 s. 6].
- **Kjøp av leasede fly (gevinst og årlig besparelse):** 10 × 737-800 (3. mar 2025; ~570 mill. / ~200 mill. i året), 3 × 737-800 (8. jul 2025;
  ~260 mill. / ~25 mill.), 1 × 737-800 (3. jun 2026; 95 mill. bokført / ~10 mill.) [F17]. Lesning: gevinstene kommer fra at leieavtalene fra
  2021 var billige mot dagens markedsverdi – en kilde til EBIT som ikke gjentar seg.

### 1.8 Hva rekonstruksjonen 2020–2021 endret

- **14. jan 2021:** langdistanse avviklet; tilbake til nordisk kortdistanse [F18a].
- **26. mai 2021:** gjelden redusert med ~NOK 63–65 mrd siden utgangen av 2019; flåten kuttet fra 156 til 51 fly, på «power-by-the-hour» til
  Q1 2022; Boeing- og Airbus-ordrer for ~NOK 85 mrd kansellert [F18c].
- **Kapitalen:** inntil NOK 6 mrd: evigvarende obligasjoner NOK 1 875 mill., fortrinnsemisjon ~395 mill. og rettet emisjon ~3 730 mill., begge à
  NOK 6,26 [F18b]. Usikrede kreditorer fikk 5 % [F18d].
- **Etterslepet er ryddet:** Retained Claims Bonds (nullkupong, NOK 3 156 mill.) ble innfridd ved forfall i sep 2026 (siste NOK 1 495 mill.); ~NOK
  3,9 mrd obligasjoner er betalt ned på 18 måneder [F3 lysark 15]. De evigvarende obligasjonene ble konvertert/innløst i 2025 (avsnitt 6).
- **Slots:** hva rekonstruksjonen betydde for slotporteføljen, er ikke dekket i kildene («ikke tilgjengelig»).

## 2. Markedet

### 2.1 Passasjerer gjennom Avinors lufthavner

| Periode | Totalt | Endring | Innland | Utland | Mot 2019 | Kilde |
|---|---|---|---|---|---|---|
| 2019 | ~54 mill. | – | – | – | 100 % | K1a |
| 2024 | 51,35 mill. | – | – | – | ~95 % (EST) | K1b |
| 2025 | 53,06 mill. | +3,3 % | +2,8 % | +3,8 % (42,6 % av totalen) | ~98 % (EST); Avinor: «fortsatt under 2019» | K1b |
| Feb 2026 | ~3,8 mill. | +5 % | ~2,2 mill. (+3 %) | – | ikke tilgjengelig | K1d |
| Mar 2026 | 4,43 mill. | +4 % | 60 % | 40 % (+6,4 %) | ikke tilgjengelig | K1c |
| Jun 2026 | 5,00 mill. | −1,8 % | −2,7 % | ~0 % | ikke tilgjengelig | K1e |
| H1 2026 | 25,9 mill. | +2,1 % | – | – | – | K1e |
| Sep 2026 | 5,00 mill. | +1,2 % | 2,83 mill. (−0,1 %) | 2,12 mill. (+3,0 %) | ikke tilgjengelig | K1f |
| Okt 2026 | 4,89 mill. | +1,3 % | 2,84 mill. (+0,3 %) | 2,01 mill. (+2,8 %); utlandscharter 101 531 (−1,6 %) | ikke tilgjengelig | K1g |
| Jan–okt 2026 | 45,84 mill. | +1,6 % | +0,5 % | +3,0 % | – | K1g |

- **Jan, apr, mai, jul og aug 2026 og månedsserien for 2025** er ikke hentet (søkebudsjettet tok slutt) – en oppgave for kollegaen.
- **Flybevegelser** ned 2,6 % i okt 2026 med flere passasjerer: større fly og fullere kabiner [K1g].
- **Oslo lufthavn:** 27,07 mill. i 2025 (+2,4 %) mot ~28,6 mill. i 2019 → ~95 % av 2019 (EST) [K1b; K1h]. Avinor skriver at OSLs utlandsvekst
  lå godt under de andre skandinaviske knutepunktene i 2025 [K1a]. Sep 2026: 2,55 mill. (+1,1 %); okt ~2,49 mill. (+1,0 %).
- **SSB, okt 2026:** 5,18 mill. passasjerer totalt (+1,1 %); innenlands avreiste −0,2 %, utland +2,9 % [M9].
- **Avinors prognose:** ~59 mill. passasjerer i 2032; utenlandsk innreise vokser, innenlands flater ut [K1b].
- **Reisevaner (TØI 2023):** innenlands flyreiser 93 % av 2019, utland 89 %; SAS hadde 83 % av sine innenlandspassasjerer fra 2019, Norwegian
  92 %, Widerøe 117 % [K3].

**Lesning:** Norge er et **modent, nesten nullvekstmarked innenlands** (+0,5 % hittil i 2026), mens utlandstrafikken vokser 3 %. Norwegians
vekst må komme fra utlandsruter, Danmark/Sverige og bedriftsandel – ikke fra et voksende hjemmemarked.

### 2.2 Stockholm og København

| | Siste måned | Mot fjoråret | Mot 2019 | Hele 2025 | Kilde |
|---|---|---|---|---|---|
| Arlanda totalt | 2,23 mill. (okt 2026) | 0 % | −1 % | – | K2a |
| Arlanda utland | 1,86 mill. | +2 % | +4 % | – | K2a |
| Arlanda innland | 0,37 mill. | −8 % | −19 % | – | K2a |
| Swedavia totalt | 3,11 mill. | +2 % | −12 % | +2 % | K2a, K2b |
| Sverige, innenlandsruter | – | – | – | 7,5 mill. mot 12,4 mill. i 2019 | K2c |
| København | ~3,2 mill. (okt 2026) | +4 % | – | 32,4 mill. (rekord), ~107 % av 2019 (EST: 30,26 mill.) | K2d, K2e |

Lesning: Danmark har gått forbi 2019 (og transfertrafikken økte 27 % i 2025); svensk innenlands har ikke kommet tilbake, og Swedavia skriver
at innenlandsreisene holdes tilbake av «begrenset tilbud» [K2a].

### 2.3 Markedsandeler

| Marked | Norwegian | SAS | Widerøe | Andre | Kilde / dato |
|---|---|---|---|---|---|
| Norge innenlands (passasjerer) | 37 % | 42 % | 21 % | – | TØI, reisevaner 2023 (publisert 2024) [K3] |
| Avinor, mars 2026 (rangering) | nr. 1 | nr. 2 | nr. 3 | KLM nr. 4, Lufthansa nr. 5 | K1c |
| OSL, rutenivå (OSL–BGO, –TRD, –SVG, –CPH, –ARN) | ikke tilgjengelig | ikke tilgjengelig | – | – | Bare betalte data (OAG/Cirium) |

Et oppslag i Realtid/Finansavisen med SAS 47 % mot Norwegian 38 % har en upålitelig dato og er ikke brukt. **Nyere andeler finnes ikke
offentlig.**

### 2.4 Konkurrentenes trekk

| Aktør | Hva skjer | Dato | Kilde |
|---|---|---|---|
| **SAS** | Ute av chapter 11 28. aug 2024, avnotert. Eiere: Castlelake 32,0 %, danske stat 26,4 %, Air France-KLM 19,9 %, Lind 8,6 %. AF-KLM skal opp til 60,5 % (kunngjort 4. jul 2025); EU-godkjenning er ikke gitt, AF-KLM har tilbudt avhjelpende tiltak og sikter mot lukking i Q1 2027 (MLex, 5. nov 2026, kun overskrift). Byttet fra Star Alliance til SkyTeam 1. sep 2024 (ikke kildebelagt på nytt) | 2024–2026 | K4a, K4b, K4g |
| SAS, tall | FY25 (nov 2024–okt 2025): omsetning MSEK 49 106, EBIT MSEK 3 030 (6,2 % EST), 28,3 mill. passasjerer (+12 %). Q1 FY26 (nov–jan): resultat før skatt MSEK −1 387, drivstoff +SEK 2,5–3 mrd år/år, spareprogram økt til SEK 2,5 mrd (TT/Realtid). Om SAS fortsatt publiserer kvartalsrapporter og månedstrafikk, kunne ikke bekreftes | 27. mai 2026 m.fl. | K4a, K4e |
| SAS, Norge | Nr. 1 i DFØ-avtalen på store ruter (16. jun 2026); Equinor-avtale fra 1. feb 2027 med mer kapasitet til Stavanger, Bergen, Trondheim, Tromsø, Evenes, Haugesund (24. aug 2026); sommer 2027: Stavanger–Trondheim 3→4 daglig, mer Oslo–Manchester/Brussel/Roma (10. nov 2026). Ny avtale med norsk kabinpersonell (jun/aug 2026). CEO Anko van der Werff går av tidlig i 2027 | 2026 | K4c, K4d, K4h |
| **Ryanair** | Har aldri flydd innenlands i Norge. Stengte Rygge-basen i 2016 med henvisning til passasjeravgiften. 10 Torp-ruter vinter 2026, ny Bari-rute sommer 2027; kaller avgiftskuttet til NOK 60 et skritt, men krever full avskaffelse. Sverige: 8 baserte fly og 83 ruter sommer 2026 etter at flyskatten ble fjernet 1. jul 2025. Danmark: stengte Billund-basen 1. apr 2025 etter den nye passasjeravgiften | 2016–2026 | K5a–K5e |
| **Wizz Air** | Gikk inn innenlands i Norge nov 2020, ut 14. jun 2021; beholder utlandsruter (nye fra Bergen og Oslo til Øst-Europa i apr 2026) | 2020–2026 | K6a, K1c |
| **Flyr** | Konkurs 1. feb 2023 etter mislykket emisjon; foreløpig 2022: tap før skatt ~NOK 1,16 mrd på 1,32 mrd i omsetning; 12 737-ere; usikrede kreditorer uten utsikt til dekning. Bostyrers fullstendige innberetning er ikke funnet offentlig | 2023 | K7a |
| Nye aktører 2025–26 | Ingen ny innenlands jetkonkurrent funnet. Nye utlandsruter fra Discover, Austrian, LOT, Finnair, Icelandair, Lufthansa; British Airways tilbake på Bergen–Heathrow. DAT flyr FOT-ruter (Florø, Røros, Stord) fra apr 2024. BRA (Sverige) sluttet med rutetrafikk des 2024 og flyr ATR på wet lease for SAS | 2024–26 | K1c, K7b, K7c |
| Charter | Norwegian kjøper NLTG med Sunclass Airlines (12 Airbus); tidligere avtale om å fly ~70 % av TUIs charter i Norge (status ikke bekreftet). TUI Norge: høstferiecharter «nesten utsolgt» (26. sep 2026). Apollo øker Norrköping ~20 % i 2027 | 2026 | F6, K8a–K8c |

**Lesning:** Lavpriskonkurrentene som kunne presset prisene i Norge (Wizz, Flyr, Ryanair innenlands) er borte eller holder seg til Torp.
Konkurransen innenlands er et **duopol pluss Widerøe**, og den reelle trusselen er en SAS med Air France-KLM i ryggen som kjemper om
bedriftsmarkedet. Lavprispresset Norwegian møter, ligger på Europa-fritidsrutene (Ryanair, Wizz, easyJet) – og der er Ryanairs gjennomsnittspris
ned 4 % i H1 FY27 [P1].

### 2.5 Lufthavnkapasitet og slots

- **OSL tredje rullebane:** ingen beslutning. Ekspertutvalget (sep 2024) ser et mulig behov tidligst på 2040-tallet; OSL er regulert til 79
  bevegelser i timen (potensielt ~90 på dagens to baner); Avinor venter å nå kapasitetsgrensen rundt 2030 og investerer NOK 1,5–2 mrd i
  kapasitetstiltak til 2035 [K11a]. Statsbudsjettet 2026 varslet en lokaliseringsprosess; planarbeidet står på vent [K11b]. NTP 2025–2036s
  konkrete tekst om OSL: «ikke tilgjengelig».
- **Slots:** OSL har slotregulering; slots tildeles av Nordic Airport Coordinators [K11c]. Hvor mange slots Norwegian har, oppgis ikke.
- **Ny Bodø lufthavn:** i drift 2029–2030 [K1b].
- **OSL-masterplan:** mangel på flyoppstillingsplasser om natten og i rushtiden; ferdig ~2040 [K11d].

Lesning: slotknappheten på OSL er en **adgangsbarriere** som beskytter de etablerte i rushtidene – en grunn til at nye aktører har gått til
Torp eller gitt opp.

## 3. Sammenlignbare børsnoterte selskaper – driftstall

| Selskap (ticker, valuta) | Periode (publisert) | Kabinfaktor | Enhetsinntekt / pris | Enhetskostnad ekskl. drivstoff (grunnlag) | EBIT-margin | Netto gjeld inkl. leie / EBITDA(R) | Flåte | Drivstoffsikring 2027 | Kilde |
|---|---|---|---|---|---|---|---|---|---|
| **Norwegian (NAS, NOK)** | Q3 2026 (28. okt) | 88,5 % (+0,2 pp) | RASK 0,86 (0 %); yield 0,97 (−1 %) | 0,46/ASK, +10 % rapportert, +4 % justert; 2026 uendret | 21,4 % (Q3); 5,0 % LTM, 6,9 % ekskl. ETS-tap (EST) | NIBD 6 061 / LTM EBITDA ~6 800 = **~0,9x** (EST) | 98 + 50 | ~55 % resten av 2026, **~25 % 2027** | F1 |
| Ryanair (RYA, EUR) | H1 FY27 til 30. sep (2. nov) | 95 % (0) | Snittpris €55,70 (−4 %) | Ikke publisert ekskl. drivstoff; total kostnad per passasjer +5 % (**per passasjer**) | ~23,7 % (EST) | Brutto kontanter €2,6 mrd; netto ikke oppgitt; BBB+ | 620 B737 | ~80 % FY27 til ~$67/fat; FY28 ~25 % til ~$95 | P1 |
| Wizz Air (WIZZ, EUR) | H1 F27 (12. nov) | 92,5 % (+0,1) | RASK 4,84 c (−2,9 %) | 3,07 c/ASK (−0,3 %) ≈ NOK 0,33 (EST, 10,69) | 7,0 % (H1) | €5 157 mill. / LTM EBITDA = **4,1x** | 276 (22 på bakken, GTF) | H2 F27 82 % (tak $860/t); F28 41 % | P2 |
| easyJet (EZJ, GBP) | FY til 30. sep (25. nov) | 90,0 % (+0,2) | £84,35 per sete (+1,2 %) | £62,85 per sete (+9,0 %) (**per sete**) | ~1,1 % konsern (EST) | Justert netto **kontanter** £268 mill. etter leie | 371 | H1 FY27 ~69 % ($803/t), H2 ~54 % ($898/t) | P3 |
| Jet2 (JET2, GBP) | HY27 til 30. sep (18. nov) | 89,7 % (+1,5) | Ikke oppgitt | Ikke oppgitt | ~10,4 % (H1, EST) | Netto kontanter £2 184 mill. (leiebehandling ikke oppgitt) | 142 (S27) | ~93 % til mar 2027 ($753/t) | P4 |
| SAS (unotert, SEK) | FY25 til 31. okt 2025 (27. mai 2026) | Ikke tilgjengelig | Ikke tilgjengelig | Ikke tilgjengelig | 6,2 % (EST) | Ikke tilgjengelig | Ikke tilgjengelig | 0 % for 2026 (apr 2026) | K4a, R5 |
| Finnair (FIA1S, EUR) | Q3 2026 (27. okt) | 81,8 % (+2,0) | Opp (tall ikke funnet) | Ikke tilgjengelig | 8,8 % (Q3); 6,1 % (9M) | Ikke funnet | A350/A321/E2 | **34 %** | P5 |
| Icelandair (ICEAIR, USD) | Q3 2026 (22. okt) | +0,6 pp | Enhetsinntekt +18 %, yield +17 % | Total CASK +10 % | 18,4 % (Q3); FY26 EBIT −$20–30 mill. | Ikke tilgjengelig | Ikke tilgjengelig | Ikke tilgjengelig (2026: 41 % til $660/t ved Q1) | P6 |
| Air France-KLM (AF, EUR) | Q3 2026 (5. nov) | 88,4 % (−0,4) | RASK +7,0 % (konstant valuta) | +0,1 % (Q3), per ASK, ekskl. drivstoff og ETS | 13,6 % (Q3); 6,8 % (9M) | €8 757 mill., **1,6x** | 600 | Q4 26 62 %; **2027 54 %** | P7 |
| Lufthansa (LHA, EUR) | Q3 2026 (3. nov) | 83,9 % 9M (+0,8) | Nettverk: yield +6,8 %, enhetsinntekt +5,2 % | Nettverk +0,5 %, Eurowings +4,8 % (per ASK, ekskl. drivstoff og utslipp) | 11,5 % (Q3); 3,7 % (9M) | Justert, inkl. pensjon, **1,7x** | – | 2026 ~86 %; **2027 >60 %** | P8 |
| IAG (IAG, EUR) | Q3 2026 (6. nov) | 88,0 % (−0,6) | PRASK +4,1 % | +3,4 % (Q3), per ASK, ekskl. drivstoff | 17,7 % (Q3); 13,5 % (9M) | €4 220 mill., **0,6x** | 630 | **2027 45 %** (Q1 61 % → Q4 34 %) | P9 |

**Forskjellene i definisjon som må stå ved tabellen:**
- **Grunnlaget for enhetstall:** Ryanair oppgir per passasjer, easyJet per sete, Jet2 ingenting; resten per ASK. AF-KLM og Lufthansa tar ut både
  drivstoff og utslipp, IAG bare drivstoff, Norwegian drivstoff og andre gevinster/tap.
- **Reiselengde:** lengre etapper gir lavere CASK. Norwegian ~1 400 km per passasjer (EST); Wizz' snittetappe ble 5 % kortere i oktober (løfter
  RASK) [P2]. Uten justering for etappelengde er sammenligningen av NOK 0,46 mot Wizz' ~0,33 bare retningsgivende.
- **Gjeldsgrad:** Wizz netto gjeld inkl. leie / EBITDA; IAG lån inkl. flyleiegjeld / EBITDA før engangsposter; Lufthansa justert inkl. pensjon;
  easyJet netto kontanter etter leie; Norwegian NIBD inkl. leie (EST mot LTM EBIT + leie og avskrivninger, altså en EBITDA etter IFRS 16, ikke
  EBITDAR før IFRS 16).
- **Perioder:** H1 til 30. sep for britiske/irske selskaper inneholder hele sommeren; Q3 alene for de kontinentale gir høyere margin enn 9M.

**IATA (bransjen):** 2026-prognosen fra juni (AGM, 7. jun 2026) er nettoresultat USD 23 mrd, 2,0 % margin (2025: ~4,2 %), jet USD 152/fat
(+~70 %), om lag en tredel av bransjens drivstoff sikret; Europa 3,1 % netto [P10a]. September 2026: global RPK −0,5 %, Europa +0,3 % med
86,6 % kabinfaktor [P10b].

**Lesning:** Norwegian er **blant de minst sikrede inn i 2027** (~25 %, sammen med Finnair 34 %), mens Ryanair, Jet2, Wizz og Lufthansa har låst
inn betydelig mer. Det kutter begge veier: Norwegian tjener mest på et fall i jetprisen, og taper mest om den blir liggende. Samtidig har
Norwegian lav gjeld (~0,9x, EST) – før NLTG-kontantdelen.

## 4. Drivstoff, valuta og karbon

### 4.1 Jetprisen

| Periode | Jet USGC $/gal | Jet $/t (EST, ×331,8) | Brent $/fat | Crack $/fat (EST) | Jet NOK/t (EST) |
|---|---|---|---|---|---|
| 2019 | 1,879 | 623 | 64,30 | 14,6 | 5 489 |
| 2024 | 2,338 | 776 | 80,52 | 17,7 | 8 334 |
| 2025 | 2,114 | 701 | 69,14 | 19,9 | 7 289 |
| Feb 2026 | 2,262 | 751 | 70,89 | 24,1 | – |
| Apr 2026 | 3,928 | 1 303 | 117,29 | 47,3 | – |
| Jun 2026 | 3,042 | 1 009 | 85,40 | 42,1 | – |
| Sep 2026 | 4,388 | 1 456 | 114,16 | 69,7 | – |
| Okt 2026 | 4,483 | 1 487 | 123,93 | 64,4 | – |
| Nov 2026 (til 24.) | 3,878 | 1 287 | 95,04 | 67,8 | – |
| 2026 hittil | 3,540 | 1 175 | 96,26 | 51,7 | 11 213 |
| 24. nov 2026 | 3,397 | 1 127 | 91,80 | 50,9 | 11 037 |

Kilde: R1a (EIA jet, daglig, data til 24. nov 2026), R1b (EIA Brent – Dated Brent, ikke ICE-futures), Norges Bank for USD/NOK [R4]. Månedssnitt
er EST fra dagstallene. Omregning 1 tonn ≈ 7,9 fat = 331,8 gallon; IATA/Platts' egen tabell gir 7,897 fat/t.

- **IATA/Platts, uken til 20. nov 2026:** global jet USD 1 222/t, Europa og SNG USD 1 281/t (−20,5 % mot forrige måned, +78 % mot i fjor); crack
  USD 62,3/fat (+196 % år/år) [R1c]. Et eget NWE CIF-tall publiseres ikke gratis.
- **Topper 2026 (EIA):** jet 4,705 $/gal (~USD 1 561/t) 15. sep; Dated Brent 138,21 7. apr og 135,51 2. okt; crack ~USD 80/fat i sep–okt mot
  normalt 15–20.

**Lesning:** jetprisen har steget mer enn råoljen. Crack-spreaden er tre ganger normalen fordi Persiabukta har vært en stor leverandør av jet
til Europa [F2b lysark 3]. Selv om Brent faller tilbake, kan jet bli liggende høyt så lenge raffineriflyten fra Gulfen er forstyrret.

### 4.2 Midtøsten-sjokket 2026 (daterte fakta)

| Dato | Hendelse | Brent (futures) |
|---|---|---|
| 27. feb 2026 | Samtaler USA–Iran forlenget | $72,48 |
| Begynnelsen av mars | Krig med Iran bryter ut | $81,49 (3. mar) |
| 9. mar | Nesten ingen skip gjennom Hormuz | nær $120 intradag |
| 8. apr | Våpenhvile | $94,75 |
| 29.–30. apr | USA kunngjør blokade av Iran | $126 intradag, $114,01 sluttkurs |
| 24. jun | – | $73,74 |
| 17. sep | Saudisk rørledning ute, eksport via Hormuz | $104,82 |
| 29. okt | Siste topp | $114,88 |
| 24. nov | Krigspremien ut rundt mellomvalget i USA 3. nov; Gulf-eksporten tilbake til ~82 % av før krigen i okt; tankskipangrep fortsetter | $88,77 |

Kilde: R2a (Wikipedia-kronologi, sist endret 17. okt 2026 – sekundær, brukt for datoer), R2b–R2d (nyheter, kun overskrift og dato). OPEC+ møtes
29. nov 2026.

**Hva Norwegian har sagt:** Dubai-rutene kansellert og Tel Aviv/Beirut utsatt (Q1); prisene hevet i hele nettet i stedet for et eget tillegg;
ingen mangel på drivstoff ventet [F2b lysark 3, 8]. Drivstoffkostnaden +33 % i Q2 (3 434 mot 2 576), +7 % i Q3 (3 134) takket være sikring og
sterkere krone [F10b; F1 s. 11]. Ingen flygninger kansellert på grunn av drivstoff i april–mai [F12].

### 4.3 Terminkurven og prognoser

| Kilde (dato) | 2026 | Q1 2027 | Q4 2027 | 2027 | Merknad |
|---|---|---|---|---|---|
| EIA STEO, Brent $/fat (10. nov 2026) | 97,44 | 94,90 | 76,94 | 85,78 | R3a |
| EIA STEO, jet $/gal (raffineripris) | 3,60 | 3,71 | 3,28 | 3,45 (~USD 1 145/t, EST) | R3a |
| ICE Brent (Commodity Board, ~27. okt 2026) | Des-26 $113,88 | – | Des-27 $87,16 | – | R3b |
| ICE gasolje (22. sep 2026) | Okt-26 $1 457/t | – | Des-27 ~$955/t | – | R3c |

En terminkurve datert sent i november er ikke funnet («ikke tilgjengelig»); CME Gulf Coast jet-futures er ikke tilgjengelig. Kurven er i sterk
**backwardation**: markedet priser at sjokket går over. ANALYSE.md krever at modellens drivstoffdekk står ved siden av terminkurven med dato;
her må kollegaen hente en ICE-kurve datert ved byggingen.

### 4.4 Norwegians sikring mot konkurrentene

- **Policy (AR25 s. 19):** drivstoff inntil ~80 % neste 12 måneder, ~60 % for måned 13–24, 25 % inntil 36 måneder; valuta inntil 50 % i 12
  måneder og 25 % i 24 [F5]. I praksis har selskapet ligget på ~50–55 % for inneværende år.
- **Posisjonen per Q3 2026:** ~55 % av resten av 2026 og **~25 % av 2027** sikret med jet-swapper [F1 s. 11]. På samtalen: ~53–54 % av resten
  av 2026 til ~USD 660/t, ~30 % av Q1 2027 på lignende nivå; CEO kalte sikring til USD 1 500–1 600/t lite attraktivt og sa de «sannsynligvis»
  vil sikre mer (sekundærkilde: transkripsjon) [F1b].
- **Valuta:** ~50 % av forventet USD-kontantstrøm sikret for resten av 2026 og 15 % for 2027 [F1 s. 11].
- **Selskapets følsomhet (neste 12 måneder etter sikring):** +10 % jetpris = **+NOK 677 mill.** i kostnad; +5 % USD/NOK = +NOK 647 mill.
  [F1 note 2 s. 18]. Til sammenligning var LTM-EBIT NOK 1,9 mrd (2,66 ekskl. ETS-tap) (EST).
- **Konkurrentene:** se tabellen i avsnitt 3. SAS var usikret for 2026 per april 2026 [R5].

**EST – hva 2027-drivstoffet kan koste (grovt):** med EIA-jet 2027 (~USD 1 145/t) mot USGC-snittet 2025 (USD 701/t) er prisen +63 % i USD; med USD/NOK 9,75
mot 10,39 (−6 %) er den usikrede delen ~+53 % i NOK. Med 75 % usikret og 25 % til USD 660/t gir det en drivstoffkostnad ~35–40 % over 2025
(NOK 9,6 mrd) før kapasitetsvekst, altså **+NOK 3–3,5 mrd**. Men Q3 2026 viser at denne proxyen overdriver: samme regnestykke ga +20 % for Q3, mens
faktisk var +7 %. Et rimelig spenn er derfor **+NOK 2–3,5 mrd** (EST). Det tilsvarer ~7–12 % av Norwegian-segmentets billett- og tilleggsinntekt
(EST: RASK 0,78 × 37 640 mill. ASK = NOK 29,4 mrd i 2025) – **det er den enhetsinntektsøkningen 2027 trenger for å stå stille**, dersom jet blir
liggende på EIA-banen.

### 4.5 Valuta

| | 27. nov 2026 | For ett år siden | Endring (EST) | Snitt 2025 | Snitt 2026 hittil | Snitt 2019 |
|---|---|---|---|---|---|---|
| USD/NOK | 9,7518 | 10,2330 (26. nov 2025) | −4,7 % | 10,3912 | 9,5463 | 8,8037 |
| EUR/NOK | 10,6850 | 11,8468 | −9,8 % | 11,7177 | 11,0011 | 9,8527 |
| SEK/NOK (per 100) | 95,33 | 107,35 | −11,2 % | – | – | – |

Kilde: R4 (Norges Bank EXR, lastet ned 27. nov 2026). Snitt EST.

**Rettelse til premisset i oppgaven:** kronen er **sterk**, ikke svak, i 2026. Kanalen virker derfor motsatt av det oppgaven antar: USD-kostnadene
(drivstoff, leie, vedlikehold) faller i NOK, utenlandsferie blir billigere for nordmenn (utgående fritid opp), mens Norge blir dyrere for
innreisende. Samtidig faller inntektene i EUR, SEK og DKK målt i NOK (halvparten av omsetningen) – selskapet nevner at yielden presses av sterkere
NOK [F3 lysark 8]. Netto effekt: følsomheten +5 % USD/NOK = +NOK 647 mill. i kostnad tilsier at kostnadssiden dominerer.

### 4.6 Karbon, SAF og avgifter

| Regel | Status | Kostnad / sats | Kilde |
|---|---|---|---|
| **EU ETS, luftfart** | Gratiskvoter −25 % (2024), −50 % (2025), **full auksjonering fra 2026**; dekker flygninger innen EØS (inkl. Norge). 20 mill. kvoter støtter SAF. Forslag 17. jul 2026: flygninger til tredjeland innen 5 000 km fra Frankfurt inn fra 2029–2032; SAF-reserve utvidet (rådets arbeidsdokument: 20 → 110 mill. kvoter, EU-produsert SAF); rådets posisjon målsatt 11. des 2026 – ikke lov ennå | EUA ~€90/t (2.–13. nov 2026); snitt 2025 €74/t | R6a, R6b, R6c, R6d |
| ETS-dommen for 2020 | Høyesterett: Norwegian måtte levere kvoter for 2020 → tap NOK 733 mill. i Q2 2026 | engang | F10, F1 note 7 |
| CORSIA | Gjelder flygninger ut av EØS | – | R6a |
| **ReFuelEU Aviation** | 2 % (2025), 6 % (2030, hvorav 1,2 % syntetisk 2030–31), 20 % (2035), 34 % (2040), 70 % (2050). Straff minst to ganger prisgapet × manglende volum. **Ikke i kraft i Norge**; forskriften er på høring med mål «senest i 2027» | EASA: SAF €1 925/t mot €640/t for fossil jet i 2025 → 2 % innblanding ≈ €26 per tonn drivstoff (~4 % av jetkostnaden 2025, EST) | R7a, R7b, R7c |
| **Norsk omsetningskrav** | **Rettelse:** 0,5 % til 31. des 2025, **2 % fra 1. jan 2026** (avansert biodrivstoff), samme nivå som ReFuelEU til 2030; faller bort når ReFuelEU trer i kraft | – | R7a (høringsnotatet §4.1) |
| CO2-avgift innenriks luftfart | ETS-dekket innenriks luftfart fritatt (fra revidert 2026-budsjett); ikke-ETS foreslått NOK 4,85/l for 2027 (søkeutdrag av Prop. 1 LS – **ikke bekreftet**, regjeringen.no blokkerer automatisk lesing; ikke brukt) | 2026: NOK 4,18/l (Skatteetaten); ETS-fritaket fra 1. mar 2026, tilbakedatert til 1. jan 2026 (**bekreftet**, Skatteetaten) | M8a |
| **Norsk flypassasjeravgift** | 2016: 80/214; **2025: 60/342; 2026: 61/350; 2027 (forslag 7. okt 2026): 63/359** (lav sats Europa inkl. innenlands per flygning / høy sats resten av verden). Provenyet ~NOK 1,95 mrd i 2027. Budsjettavtalen Ap–Sp–SV–Rødt (25. nov 2026) nevner ikke avgiften; Sp og Frp har villet fjerne den, SV foreslo +20 % i sitt alternative budsjett | NOK per avreisende passasjer | R8a, R8b, R8c |
| Svensk flyskatt | Avskaffet 1. jul 2025 | 0 | R8d |
| Dansk passasjeravgift | Fra 1. jan 2025: Europa DKK 30 (2025–27), 40 (2028–29), 50 (2030); mellomlang 250→310; lang 300→410 | per avreisende | R8e |

**Lesning:** karbon- og SAF-kostnadene er ikke lenger en fremtidig risiko – full ETS-auksjonering har slått inn i 2026 og innblandingskravet er
2 %. Selskapet tallfestet NOK 85 mill. ekstra i Q4 2025 alene fra færre gratiskvoter og høyere SAF-krav [F4b lysark 13]. Det store hoppet kommer i
2030 (6 %); før det er det ETS-prisen som betyr noe.

## 5. Makro og etterspørsel

| Indikator | Verdi | Periode | Kilde |
|---|---|---|---|
| Styringsrente Norge | 4,50 %; uendret 5. nov, +25 bp 24. sep 2026 (og opp til 4,25 % i mai) | nov 2026 | M1 |
| Neste rentemøte | 17. des 2026 (PPR 4/26) | – | M1 |
| Norges Banks banen (PPR 3/26) | Nær 4,5 % en stund, gradvise kutt fra slutten av 2027 | sep 2026 | M1b |
| KPI / KPI-JAE | 3,6 % / 2,7 % | okt 2026 | M3 |
| Privat konsum | +1,6 % k/k (sesongjustert volum) i Q3 etter −1,1 % i Q1 | Q3 2026 | M2 |
| Konsumprognoser | SSB: 1,4 % (2026), 2,1 % (2027); Norges Bank: 0,8 % (2026), 2,6 % (2027) | sep 2026 | M5b, M1b |
| Reallønn | 2025: +1,9 %; 2026E ~+1,1 %, 2027E ~+1,2 % (EST: SSBs lønn 4,3 − KPI 3,2; 3,7 − 2,5) | – | M5, M5b |
| Ledighet | NAV 2,0 % (okt); AKU 4,7 % | okt 2026 | M4 |
| Forbrukertillit | Forventningsbarometeret Q4: −22,5 (Q4 2025: −3,7) | Q4 2026 | M7 |
| Sverige / Danmark | Riksbanken 2,00 % (+25 bp nov); KI-hushåll 94,3 i okt (sep 102,3). Nationalbanken 2,25 % utlån (+25 bp sep); dansk forbrukertillit −19,3 (nov) | okt–nov 2026 | M6a–M6c |
| ECB | Innskuddsrente 2,50 %, uendret 29. okt etter økninger i jun og sep | okt 2026 | M6d |
| Innkommende turisme | 2025: 14,2 mill. utenlandske gjestedøgn (+14 %); sep 2026: utenlandske +4,2 % | 2025 / sep 2026 | M10a |
| Utgående ferie | 2025: ~7 mill. utenlandsreiser (ned); H1 2026: 3,2 mill. (+~10 %, EST) | 2025 / H1 2026 | M10b |
| Bedriftsreiser | GBTA: Europas forretningsreiseforbruk +7,0 % i 2026 (antall reiser +0,7 %); optimismen i Europa falt fra 58 % til 21 % jan–apr | 2026 | M11 |
| Turoperatører | TUI Norge: høstferiecharter nesten utsolgt; NLTG/Ving: rekordbestillinger (jul 2026); Dertour: vinter 2026/27 under fjoråret i hele markedet (Tyskland) | 2026 | M12a–M12c |

**Lesning:** husholdningene er presset (renten 4,5 % og stigende i 2026, rekordlav tillit), men reallønnen vokser fortsatt og kronen gjør
utenlandsreiser billigere. Utenlandsreisene økte ~10 % i H1 2026 – fritid prioriteres over varekjøp. Innenlands bedriftsreising er strukturelt
under 2019. Det makroen ikke gir, er volumvekst i hjemmemarkedet.

## 6. Hendelser 2025–2026

### 6.1 Månedstrafikken

| Måned | Norwegian pass. | ASK år/år | Kabinfaktor (Δ pp) | Widerøe pass. | Widerøe kabinfaktor (Δ) | Kommentar fra selskapet |
|---|---|---|---|---|---|---|
| Jan 2025 | 1 273 809 | +23 % | 82,1 (−1,0) | 294 066 | 68,4 (+6,1) | – |
| Apr 2025 | 1 931 550 | +1 % | 83,6 (+3,2) | 334 228 | 71,8 (+7,7) | Sommersalg over fjoråret |
| Jul 2025 | 2 566 235 | +1 % | 92,4 (−0,2) | 362 337 | 81,4 (−2,2) | Rekord |
| Okt 2025 | 2,25 mill. | +1 % | 87,3 (+0,5) | 389 000 | 73,4 (−0,3) | Første MAX fra 80-ordren |
| Nov 2025 | 1,5 mill. | −6 % | 85,5 (+3,0) | 324 000 | 70,3 (−1,4) | «Enhetsinntekten økte» |
| Des 2025 | 1,45 mill. | −5 % | 84,8 (+2,7) | 304 000 | 67,2 (−6,1) | 2025: 27,3 mill. i konsernet |
| Jan 2026 | 1,24 mill. | −7 % | 85,8 (+3,8) | 282 000 | 64,2 (−4,2) | Enhetsinntektene styrkes |
| Feb 2026 | 1,32 mill. | −5 % | 89,5 (+5,0) | 298 000 | 72,5 (+2,0) | Enhetsinntektene fortsetter å styrkes |
| Mar 2026 | 1,68 mill. | −6 % | 87,7 (+6,7) | 350 000 | 73,8 (+3,1) | Drivstoffprisen opp; sikring som buffer |
| Apr 2026 | 2,02 mill. | +3 % | 82,6 (−0,9, tidlig påske) | 336 000 | 70,1 (−1,7) | Ingen kanselleringer pga. drivstoff |
| Mai 2026 | 2,25 mill. | +5 % | 81,5 (−2,0) | 364 000 | 69,7 (+1,2) | – |
| Jun 2026 | 2,4 mill. | +8 % | 83,6 (−4,8) | 404 000 | 78,1 (−3,1) | «Tilfredsstillende» |
| Jul 2026 | 2 701 132 | +6 % | 92,0 (0) | 359 921 | 80,8 (−0,6) | Momentum bedret |
| Aug 2026 | 2,5 mill. | +3 % | 86,3 (+0,4) | 359 000 | 75,8 (−1,8) | Flygelederstreik |
| Sep 2026 | 2,4 mill. | +6 % | 87,1 (+0,6) | 394 000 | 71,8 (−1,6) | Drivstoff gir motvind; lovende vinterbestillinger |
| Okt 2026 | 2,4 mill. | +5 % | 89,2 (+2,0) | 395 000 | 75,3 (+1,9) | Betydelig flere billetter solgt for vinteren; julebestillinger akselererer |

Kilde: F12 (månedsmeldingene, publisert 4.–9. i påfølgende måned; full serie jan 2025–okt 2026 i arbeidsnotatet; måneder utelatt her er
feb, mar, mai, jun, aug, sep 2025 med samme kilde). Novembertrafikken kommer rundt **4. des 2026** (EST, ikke i finanskalenderen).

**Lesning:** vinteren 2025/26 var **pris over volum** (ASK −5 til −7 %, kabinfaktor +3–7 pp, enhetsinntekt opp). Sommeren 2026 var **volum over
pris** (ASK +5–8 %, kabinfaktor ned 2–5 pp i mai–juni). I Q3 var RASK flat og yield −1 % [F1 s. 5]. Selskapet har sluttet å kommentere
enhetsinntekten i månedsmeldingene etter mars 2026.

### 6.2 Kvartalene, veiledning og kapital

- **Q3 2026 (28. okt):** omsetning NOK 12 739 mill. (+4,0 %), EBIT 2 728 (21,4 %) mot 3 071 (25,1 %) og konsensus 2 330 (Reuters); resultat før
  skatt 2 520 mot 2 891; likviditet NOK 11,2 mrd etter at siste obligasjon ble betalt [F1; F1c].
- **Veiledningen:** se tabellen.

| Dato | Kapasitet 2026 | CASK ekskl. drivstoff 2026 | Annet |
|---|---|---|---|
| 13. feb 2026 | Norwegian ~+3 %, Widerøe ~+4 % | Lav ensifret økning | – |
| 28. apr 2026 | – | Lav ensifret økning | Drivstoffkostnaden vil «øke betydelig» |
| 14. jul 2026 | Norwegian ~+3 %, Widerøe +2 % | Uendret | – |
| 28. okt 2026 | Begge ~+2 % | Uendret | 2027 ~+5 %; Q1 2027 kuttet >5 %; Widerøe 2027 ~−3 % |

Kilde: F4b, F2b, F10b, F3. Ingen EBIT-veiledning siden 2024. Ingen resultatvarsler funnet.

- **Utbytte:** første utbytte noensinne NOK 0,90 (ex 12. aug, betalt 20. aug 2025, NOK 950 mill.); NOK 0,80 for 2025 (ex 7. mai, betalt fra 15. mai
  2026, NOK 841 mill., 31 % utbetaling). NOK 0,60 for 2024 ble i stedet brukt til tilbakekjøpet av evigvarende obligasjoner. En formell
  utbyttepolitikk er ikke funnet [F8; F5 s. 20].
- **De evigvarende obligasjonene (NOK 1 501 mill. utestående i mai 2025):** innkalt til 103; tilbakekjøp til 140,04 % av pålydende (= NOK 13,15 per
  aksje) av NOK 640,4 mill., hvorav NOK 615,8 mill. fra staten (halve beholdningen); konvertering til 83,08 mill. aksjer (26. mai) og 8,28 mill.
  (5. jun); NOK 2,76 mill. innløst 11. jun 2025 [F7]. Staten fikk 65,58 mill. aksjer (6,37 % fullt utvannet) [F7b; NewsWeb 645999] – **og solgte alle 4. jun 2025 til NOK 13,60 (~NOK 892 mill.); staten eier ingen aksjer** [NewsWeb 648311]. **EST utvanning:** 91,36 mill.
  nye aksjer = +9,5 %.
- **Tilbakekjøp (til ansattprogram og opsjoner):** 3,0 mill. aksjer nov 2025 (VWAP 16,12), 2,0 mill. mar 2026 (14,78), inntil 3,0 mill. / NOK 45 mill.
  25. nov–1. des 2026; 1 509 242 egne aksjer [F19].
- **Ledelse:** CEO Geir Karlsen. CFO Hans-Jørgen Wibstad gikk av 31. okt 2026; Gjermund Aasen er konstituert fra 1. nov [F20]. Styreleder Dag Mejdell
  fra EGF 20. nov 2025; Daniel Skjeldam gikk ut av styret 21. jul 2026 [F21].
- **Største eiere 30. sep 2026:** Geveran Trading 13,3 %, Folketrygdfondet 9,4 %, DNB AM 4,7 %, Goldman Sachs AM 3,2 %, Salt Capital 2,2 %, Nordnet
  2,1 %, KLP 2,1 %, American Century 1,9 %, Vanguard 1,6 %, BlackRock 1,4 %; topp 20 = 51,4 % [F1 note 11]. Etter NLTG kommer Strawberry og Altor
  inn med ~8,9 % hver.
- **Vinter 2026/27 og sommer 2027:** ~290 000 flere billetter solgt for nov 2026–mar 2027 enn på samme tid i fjor; bestilt kabinfaktor over fjoråret;
  «noe prispress» i vinter og yield presset av sterkere NOK [F3 lysark 8]. ~100 fly sommer 2027 (49 MAX) [F3 lysark 19]. Et kapasitetstall for
  sommer 2027 alene er ikke oppgitt.

### 6.3 Aksjen og konsensus

| Post | Verdi | Kilde |
|---|---|---|
| Kurs | NOK 13,235 (sluttkurs fredag 27. nov 2026; tallpakken – 13,31 var feil) | YF |
| 52 uker | 10,76–18,08 | YF |
| Aksjer | 1 055 238 919 (pro forma NLTG: 1 355–1 385 mill.) | F7, F6 |
| Markedsverdi | NOK 14,05 mrd (EST); pro forma NLTG 17,9 mrd (EST, 1 353,7 mill. × 13,235) | EST |
| EV inkl. leie | NOK 20,1 mrd (EST: 14,05 + NIBD 6,06); pro forma ~NOK 27,5 mrd (EST: + 4,0 nye aksjer + SEK 3,5 mrd ≈ NOK 3,34 mrd kontant; NLTGs egen gjeld ikke tilgjengelig) | EST |
| EV / LTM EBITDA (etter IFRS 16) | ~3,0x (2,7x ekskl. ETS-tap) (EST: 20,1 / 6,8) | EST |
| EV / LTM EBIT | ~10,4x (7,6x ekskl. ETS-tap) (EST) | EST |
| Konsensus (Yahoo) | EPS 2026E 0,73 (4 analytikere), 2027E 1,42 (4) → P/E 18,2x / 9,4x (EST); omsetning 2026E NOK 38,9 mrd, 2027E 41,5 mrd (antakelig uten NLTG); Q4 2026E EPS −0,45; kursmål snitt 14,25 (11,00–17,50) | YF |
| Direkteavkastning | 6,0 % (EST: 0,80 / 13,235) | EST |

**Hva markedet priser inn (grovt, før modellen):** EV/EBITDA på ~3x er lavt også for et flyselskap, men EBITDA etter IFRS 16 for et
sesongselskap med en ordrebok på NOK 43 mrd sier lite om fri kontantstrøm. Konsensus for 2027 (EPS 1,42) ligger nær dobbelt 2026 – markedet venter
at drivstoffet faller tilbake og at NLTG bidrar (om konsensus inkluderer NLTG er ikke kjent). Omvendt DCF kjøres i arbeidsboken.

## 7. Debatten – det som avgjør caset

**Oksene:**
- **Strukturen er bedre enn noensinne:** gjeld ~0,9x LTM EBITDA etter IFRS 16 (EST), alle rekonstruksjonsobligasjonene betalt, utbytte to år på rad
  [F1; F3 lysark 15].
- **Kostnadsdisiplin:** CASK ekskl. drivstoff uendret i 2026 tross lønnsvekst; Program X >NOK 1,25 mrd; MAX 8 er mer drivstoffeffektiv enn 737-800
  (besparelsen i prosent er ikke hentet fra en kilde i denne runden – «ikke tilgjengelig»), og andelen MAX går fra 40 % til 62 % av flåten innen sommer 2028 (EST: 39/98 → 64/103).
- **Markedet er rasjonelt:** lavprisinntrengerne har gitt opp innenlands; slotknappheten på OSL; kapasitetsdisiplin i vinter 2025/26 ga høyere
  enhetsinntekt.
- **Høy drivstoffpris er et syklisk toppunkt:** terminkurven er i backwardation, og Norwegian er minst sikret – en normalisering faller rett gjennom.
- **NLTG** gir integrert pakkereise med eget charterselskap, ~2 pp høyere margin og en jevnere sesongprofil, kjøpt til ~10x EBITA (EST) [F6].
- **Sterk krone** senker USD-kostnadene og øker utenlandsferiene.

**Bjørnene:**
- **Drivstoffet er ikke sikret:** ~75 % av 2027 er åpent; +10 % jet = NOK 677 mill. mot LTM-EBIT NOK 1,9 mrd [F1].
- **Enhetsinntekten flater ut:** RASK flat og yield −1 % i Q3, «noe prispress» i vinter, Ryanairs pris −4 %; kapasiteten skal opp ~5 % i 2027 [F1;
  F3; P1].
- **Marginen i 2025 var hjulpet av engangsposter:** NOK 858 mill. i gevinster på flykjøp (23 % av 2025-EBIT, EST) og Boeing-kompensasjon av ukjent
  størrelse.
- **Utvanning og gjeld fra NLTG:** +28–31 % aksjer og en SEK 2,5 mrd-obligasjon; et turoperatørkjøp med integrasjons- og konkurranserisiko (EU).
- **SAS under Air France-KLM** kjemper om bedriftsmarkedet (DFØ, Equinor) og får finansiell ryggdekning.
- **Kostnadstrykk utenfor selskapets kontroll:** Avinor-avgiftene opp (startavgift +33 % i 2026), ETS fullt auksjonert, ReFuelEU i Norge fra 2027,
  passasjeravgiften opp med prisveksten.
- **Ordreboken binder kapital:** NOK 43 mrd i forpliktelser 2026–2031, NOK 8,3 mrd i 2027 [F1 note 13].

**De fire spørsmålene:**

| # | Spørsmål | Bevis for | Bevis mot | Når det kommer |
|---|---|---|---|---|
| 1 | Holder enhetsinntekten (RASK) seg når kapasiteten vokser ~5 % i 2027 og drivstoffet må prises inn? | Vinter 2025/26: ASK −6 %, enhetsinntekt opp; 290 000 flere vinterbilletter solgt; bestilt kabinfaktor over fjoråret; Lufthansa og AF-KLM ser yield +5–9 % | Q3 RASK flat, yield −1 %; prispress i vinter; Ryanair-pris −4 %; Wizz RASK −2,9 %; sterk NOK presser yield i NOK | Månedstrafikk 4. des 2026 og 5.–7. jan 2027; **Q4 2026 11. feb 2027** (RASK Q4, 2027-veiledning); Q1 2027 30. apr 2027 |
| 2 | Hva koster drivstoffet i 2027, og sikrer selskapet mer? | Backwardation (Brent des-27 ~$87 mot des-26 ~$114); jet ned fra $1 561/t til ~$1 127/t; CEO vil sikre mer | ~25 % sikret for 2027; crack ~3x normalen; Hormuz-strømmen halvert; EIA-jet 2027 ~$1 145/t ≈ +63 % mot 2025 | OPEC+ 29. nov; sikringsgrad i Q4-rapporten 11. feb 2027; EIA STEO hver måned |
| 3 | Kan CASK ekskl. drivstoff holdes flat i 2027 med lønn, avgifter og MAX-leveranser? | Program X >1,25 mrd; MAX lavere drivstoff- og vedlikeholdskost; mindre innleie | Avinor +14 % i 2027 (svak kilde); lønn ~4 %; flere leiekontrakter (salg-og-tilbakeleie); gevinster fra flykjøp gjentar seg ikke | 2027-veiledningen 11. feb 2027; Avinors AIC for 2027 (normalt des) |
| 4 | Skaper NLTG verdi, eller er det utvanning til en syklisk topp? | Rekordbestillinger hos Ving; +2 pp margin ifølge selskapet; integrert charter | 22–24 % av aksjene til selgere med 180 dagers bindingstid; turoperatører er sykliske; EU-godkjenning pending | EU-vedtak (ventet før årsskiftet); lukking Q4 2026; første pro forma-tall Q1 2027; bindingstiden utløper ~mid-2027 |

Et femte, langsommere spørsmål: **SAS' svar** etter at AF-KLM får kontroll (lukking Q1 2027) – kapasitet i Norge og prising av bedriftsavtaler. Bevis
kommer gjennom Avinors månedstall og SAS' ruteannonser for vinter 2027/28.

**Mulige drepekriterier (forslag til modellbyggeren, målbare og daterte):**
- Norwegians RASK er negativ år/år i **både Q4 2026 og Q1 2027** (rapportene 11. feb og 30. apr 2027).
- Veiledet underliggende CASK ekskl. drivstoff for 2027 er over **+3 %** (11. feb 2027).
- Sikringsgraden for resten av 2027 er under **35 %** i Q4-rapporten samtidig som jet USGC ligger over **USD 1 000/t** (EST-terskel).
- Norwegians kabinfaktor er under fjoråret i **tre av fem vintermåneder** nov 2026–mar 2027 (månedsmeldingene des 2026–apr 2027).
- NIBD inkl. leie / LTM EBITDA etter IFRS 16 over **2,0x** pro forma NLTG ved Q1 2027 (EST-terskel), eller ingen utbytteforslag for 2026 den 11. feb 2027.
- NLTG lukkes ikke innen **31. mar 2027**, eller EU krever avhjelpende tiltak som tar ut Sunclass.

**Katalysatorer (datert):**
- 29. nov 2026: OPEC+-møte.
- ~4. des 2026: Norwegians trafikk for november (EST).
- Des 2026: Stortingets vedtak om statsbudsjettet 2027 (passasjeravgift 63/359); Avinors avgifter for 2027 (normalt des).
- 11. des 2026: rådets posisjon om ETS/CORSIA-forslaget.
- 15. des 2026: høringsfrist FOT Nord-Norge fra 2028.
- 17. des 2026: Norges Bank (PPR 4/26).
- Innen 31. des 2026: EU-vedtak og lukking av NLTG (målsatt); SEK-obligasjonen.
- ~5.–7. jan 2027: trafikk for desember.
- Q1 2027: AF-KLM-majoritet i SAS (målsatt).
- **11. feb 2027: Q4 2026-rapport, 2027-veiledning og utbytteforslag.**
- 19. mar 2027: årsrapport 2026. 30. apr 2027: Q1 2027. 5. mai 2027: generalforsamling. 14. jul 2027: Q2. 27. okt 2027: Q3 [F22].
- Våren 2027: FOT-utlysning Nord-Norge; «senest i 2027»: ReFuelEU i Norge.
- 1. nov 2027: nye FOT-kontrakter i Sør-Norge.

### 7.1 Risiko, regulering og styring

- **Operasjonelt:** streik (flygeledere aug 2026, HK-mekling aug 2026), Pratt-/GTF-problemene rammer ikke Norwegian (CFM LEAP), men Boeing-forsinkelser har
  gjort det; droner stengte luftrommet i København og Oslo i sep 2025 [F12].
- **Regulatorisk:** ETS-dommen viste at gamle saker kan koste (NOK 733 mill.); FOT-anbudene i 2027–28 avgjør 28 % av Widerøes inntekt; passasjeravgiften
  er et politisk tema hvert år; Konkurransetilsynet overvåker SAS og Norwegian med særskilt rapporteringsplikt siden 2013 [K9b].
- **Finansielt:** USD-forpliktelser i ordreboken; leieforpliktelser; sesongens likviditetsbunn i Q1.
- **Styring:** ny konstituert CFO midt i et stort oppkjøp; Geveran Trading er største eier med 13,3 %; staten solgte alle
  konverteringsaksjene 4. jun 2025 (NewsWeb 648311) og eier ingen aksjer.

## 8. Det vi ikke vet (og som avgjør caset)

1. **Kapasitetsfordelingen** Norge innenlands / Norden / Europa-fritid og markedsandelene på hovedrutene – bare betalte data har dem.
2. **Boeing-kompensasjonens størrelse** og hvor mye av marginen i 2024–25 den forklarer.
3. **NLTGs gjeld, leieforpliktelser og kvartalsprofil**, og om konsensus for 2027 inkluderer NLTG; EU-vedtaket.
4. **Drivstoffkostnad per tonn** realisert (inkl. into-plane, ETS og SAF) – bare følsomheten oppgis, og USGC-proxyen overdrev Q3.
5. **Lønnsoppgjørene 2025–26** for piloter og kabin, og Widerøes Dash 8 Classic-fornyelse.
6. **Spenn-økonomien** (resultatandel, verdi) og Rewards bidrag utover NOK 171 mill.
7. **SAS' kvartalstall i 2026** – om SAS fortsatt publiserer dem.
8. **Antall FOT-ruter, kontraktsverdi per pakke** og hva Widerøe byr i Sør-Norge fra 2027.

## 9. Forslag: sjekkliste for flyselskaper (til `docs/rapport/skalering.md`)

Skrevet på engelsk i samme stil som de andre sjekklistene.

### Airlines (proposed 27 November 2026 after the Norwegian case)
- [ ] Perimeter first: acquisitions and segments in the last three years (e.g. a regional carrier, a tour operator) and which years exist restated; a pro forma year when a deal closes after the balance-sheet date
- [ ] History: seven years of ASK, RPK, passengers, load factor, yield, RASK, CASK and CASK ex fuel by segment from the annual reports, with the company's own definitions; strip gains on aircraft purchases, sale-and-leasebacks, delay compensation and one-off regulatory charges and show both reported and adjusted
- [ ] Eight quarters plus the monthly traffic series (passengers, ASK y/y, load factor, management's yield/unit-revenue comment) with release dates; seasonality table (Q3 share of full-year EBIT)
- [ ] Revenue by departure country (or the disclosed split) and the share earned in foreign currency – the natural hedge against the cost currency
- [ ] Drivers: ASK growth (fleet × utilisation × seats × stage length), load factor, yield, ancillary per passenger, loyalty revenue; CASK ex fuel by line (personnel, airport/ATC, handling, maintenance, leases/D&A) with the company's guidance
- [ ] Fuel deck vs forwards: a dated ICE Brent / gasoil (or CME jet) curve beside the model's jet price in USD/t; the crack spread separately; consumption in tonnes (or the company's ±10 % sensitivity) and the hedge ladder (share and price per quarter for 24 months); `META['commodity']="jet"`
- [ ] FX: cost currency (USD share of fuel, leases, maintenance, capex) vs revenue currencies; the company's FX sensitivity and hedge ratio; one dated spot rate for conversion
- [ ] Carbon and taxes as separate cost lines: EU ETS allowances surrendered × EUA price (free allocation zero from 2026), SAF mandate cost (blend % × SAF–jet gap, EASA reference price), passenger taxes per country with the budget source and year, airport-charge changes from the regulator's notice
- [ ] Fleet table: aircraft by type, owned vs leased, average age, deliveries and redeliveries per year, order book and capex commitments per year from the commitments note, pre-delivery payments; financing split (owned vs sale-and-leaseback)
- [ ] Balance sheet: one lease basis end to end (EV incl. leases with EBITDA after IFRS 16, or EV ex leases with EBITDAR/EBITDAaL – never mixed); seasonal liquidity trough; covenants, bonds, hybrids and convertibles with dilution in the diluted share count
- [ ] Kill criteria: RASK y/y below zero for two quarters while ASK grows; CASK ex fuel guidance above x %; hedge cover below x % with jet above a dated level; load factor below prior year for n months; leverage above the threshold
- [ ] Valuation: DCF (FCFF after lease payments, fleet capex at the order-book schedule, not depreciation) as primary; EV incl. leases / EBITDA(R), P/E and FCF yield on mid-cycle earnings as cross-checks; the terminal margin against the 2010–2019 + 2022–2025 through-cycle mean (audit A8), excluding 2020–21; `cyclical=True`
- [ ] Peers in two groups (low-cost: Ryanair, Wizz, easyJet, Jet2; network/regional: SAS, Finnair, Icelandair, AF-KLM, Lufthansa, IAG) with the unit basis (per ASK / seat / passenger), stage length, lease basis and period stated in the table; multiples only from the separate peer pull
- [ ] Market rows: airport passenger statistics by month vs 2019 (Avinor, Swedavia, CPH), capacity and market shares where public (say not available for OAG/Cirium), competitors' entries and exits with dates, slot constraints
- [ ] Macro rows: policy rates, household consumption, real wages, consumer confidence, FX, inbound and outbound tourism, business-travel indicators, tour-operator booking statements – each with source and date
- [ ] Scenarios as fuel-and-yield paths (fuel stays / normalises to the curve / falls below; yield passes through 50 / 75 / 100 %), not ±pp on the margin
- [ ] Binary events probability-weighted: competition approvals, public-service-obligation tenders, court rulings (ETS), strikes

## Kilder (alle lest 27. nov 2026)

NewsWeb-meldinger hentet via `https://newsweb.oslobors.no/message/<ID>` (lest gjennom `https://api3.oslo.oslobors.no/v1/newsreader/message?messageId=<ID>`).
Pressemeldinger: `https://media.uk.norwegian.com/pressreleases/<slug>`. ir.norwegian.com svarte ikke; regjeringen.no blokkerte automatisk lesing (tall derfra er
merket med sekundærkilde).

**Norwegian (F)**
- F1 – Norwegian Air Shuttle ASA, «Q3 2026 Report», 28. okt 2026 (s. 2–12, 18–31; note 2, 3, 5, 7, 11, 13). NewsWeb 684954 (vedlegg 335127); pressemelding «Norwegian Group with strong third quarter results», https://www.mynewsdesk.com/uk/norwegian/pressreleases/norwegian-group-with-strong-third-quarter-results-3474779
- F1b – Investing.com, «Earnings call transcript: Norwegian Air Shuttle posts strong Q3 2026 profit», 28. okt 2026. https://www.investing.com/news/transcripts/earnings-call-transcript-norwegian-air-shuttle-posts-strong-q3-2026-profit-93CH-4977735 ; Airways, «Norwegian Q3 profit, early 2027 capacity», https://airwaysmag.com/new-post/norwegian-q3-profit-early-2027-capacity
- F1c – Reuters via Euronext, «Norwegian beats quarterly profit estimates but cuts capacity» (overskrift), 28. okt 2026. https://live.euronext.com/en/financial-news/norwegian-beats-quarterly-profit-estimates-cuts-capacity
- F2 – Norwegian, «Q1 2026 Report», 28. apr 2026. NewsWeb 671581 (324158); F2b – «Q1 2026 Presentation» (vedlegg 324159; lysark 3, 8, 10, 18, 20)
- F3 – Norwegian, «Q3 2026 Presentation», 28. okt 2026 (lysark 3, 6, 8, 9, 11, 15, 16, 19–21). NewsWeb 684954 (vedlegg 335126)
- F4 – Norwegian, «Q4 2025 Report», 13. feb 2026. NewsWeb 665745 (318957); F4b – «Q4 2025 Presentation» (318958; lysark 11, 13, 20); pressemelding «Group delivers record results for 2025 and increases dividend»
- F5 – Norwegian, «Integrated Annual Report 2025», 10. apr 2026 (s. 9–20, 28, 145, 165; note 4, 5, 6, 7, 16). NewsWeb 670345 (vedlegg 323105)
- F6 – Norwegian, «Norwegian to acquire Nordic Leisure Travel Group», 16. jun 2026. NewsWeb 676265; https://media.uk.norwegian.com/pressreleases/norwegian-to-acquire-nordic-leisure-travel-group-3454360 ; prospekt NewsWeb 684212 (16. okt 2026) og tillegg 687586 (26. nov 2026); Skift, «Norwegian Air to buy Nordic Leisure Travel Group in $843m bet …» (overskrift), 16. jun 2026
- F7 – Norwegian, «Conversion of New Capital Perpetual Bonds», 26. mai 2025 og 5. jun 2025 (NewsWeb 647470, 648435); call og tilbakekjøp 12.–19. mai 2025 (645974, 645976, 646743); F7b – «Disclosure of large holdings», 12. mai 2025 (søkeutdrag)
- F8 – Norwegian, «Norwegian Group announces dividend following strong second quarter», 11. jul 2025 (NewsWeb 651084, 651123, 652531); FY2025-utbytte NewsWeb 665770, 672638; «NAS ex-dividend NOK 0.80 today», 7. mai 2026 (inderes.dk)
- F9 – Norwegian, «Q4 2024 Report», 13. feb 2025. NewsWeb 638467 (297628)
- F10 – Norwegian, «Q2 2026 Report», 14. jul 2026. NewsWeb 678122 (329635); F10b – «Q2 2026 Presentation» (329636; lysark 3, 6, 8, 11, 13, 15, 19, 22)
- F11 – Widerøe/Norwegian, melding om to E195-E2, 16. nov 2026. NewsWeb 686540
- F12 – Norwegian, månedlige trafikkmeldinger jan 2025–okt 2026 (publisert 6. feb 2025 – 5. nov 2026), f.eks. «Norwegian Group with 2.8 million passengers in October», 5. nov 2026, https://media.uk.norwegian.com/pressreleases/norwegian-group-with-2-dot-8-million-passengers-in-october-3476266 (NewsWeb 685697); «… 1.8 million passengers in November», 4. des 2025, …-3419930; «… 1.52 million passengers in January», 5. feb 2026, …-3430824; «… reports strong February passenger growth and load factors», 5. mar 2026, …-3435768; «… 2.03 million passengers in March», 9. apr 2026, …-3442089; «… 2.8 million passengers in September», 6. okt 2026, …-3470929
- F13 – Norwegian, «Norwegian and the Norwegian Pilot Union reach agreement through mediation», 1. jun 2024. https://media.uk.norwegian.com/pressreleases/norwegian-and-the-norwegian-pilot-union-reach-agreement-through-mediation-3327081
- F14 – NTB, HK/NHO Luftfart-meklingen, 12.–13. aug 2026. https://kommunikasjon.ntb.no/pressemelding/19021784/
- F15 – Norwegian, kjøp av 11 LEAP-1B-motorer, 17. jun 2025. NewsWeb 649349
- F16 – Norwegian, utøvelse av 30 MAX-opsjoner, 26. sep 2025. NewsWeb 656201
- F17 – Norwegian, «Norwegian to purchase ten Boeing 737-800 aircraft», 3. mar 2025 (NewsWeb 640212); tre fly 8. jul 2025 (650857); ett fly 3. jun 2026 (675240)
- F18 – Norwegian, rekonstruksjonen: a) avvikling av langdistanse 14. jan 2021 (NewsWeb 522533); b) kapitalinnhenting 25. mai 2021 (533993); c) ut av rekonstruksjon 26. mai 2021 (534175); d) dividende til kreditorer 11. mar 2021 (527351); Retained Claims Bonds defeasance aug 2025 (651120)
- F19 – Norwegian, tilbakekjøp av aksjer nov 2025 (NewsWeb 660881), mar 2026 (668236), 25. nov 2026 (687354)
- F20 – Norwegian, «Hans-Jørgen Wibstad resigns as CFO», 8. okt 2026. NewsWeb 683748; https://www.inderes.dk/releases/norwegian-air-shuttle-asa-nas-hans-jorgen-wibstad-resigns-as-cfo
- F21 – Norwegian, EGF 20. nov 2025 (NewsWeb 658120); styremedlem trer ut 21. jul 2026 (678483)
- F22 – Norwegian, «NAS: Financial calendar», 23. okt 2026. https://www.inderes.dk/releases/nas-financial-calendar-7
- YF – Yahoo Finance, NAS.OL (kurs, 52 uker, konsensus), hentet 27. nov 2026. https://finance.yahoo.com/quote/NAS.OL/

**Konkurrenter og marked (K)**
- K1a – Avinor/NTB, «Avinor in 2025: Solid traffic year with strong international growth», 12. jan 2026. https://kommunikasjon.ntb.no/pressemelding/18771454/avinor-in-2025-solid-traffic-year-with-strong-international-growth
- K1b – Avinor, «Q4 2025 interim report», 25. feb 2026. https://live.euronext.com/sites/default/files/company_press_releases/attachments_oslo/2026/02/25/666706_Avinor%20Q4-2025%20eng.pdf
- K1c – Avinor, «Trafikktal mars 2026», 10. apr 2026. https://live.euronext.com/sites/default/files/company_press_releases/attachments_oslo/2026/04/10/670376_Avinor%20traffic%20March%202026.pdf
- K1d – Avinor, «Norway winter destination growing – more travellers», 10. mar 2026. https://live.euronext.com/en/products/equities/company-news/2026-03-10-norway-winter-destination-growing-more-travellers
- K1e – Avinor, «Weaker June growth …», 10. jul 2026. https://live.euronext.com/en/products/equities/company-news/2026-07-10-weaker-june-growth-first-half-year
- K1f – Avinor/NTB, «Utanlandsvekst gir over 40 millionar passasjerar hittil i år», 13. okt 2026. https://kommunikasjon.ntb.no/pressemelding/19103222/utanlandsvekst-gir-over-40-millionar-passasjerar-hittil-i-ar?lang=no
- K1g – Avinor/NTB, «More passengers, but fewer aircraft movements in October», 11. nov 2026. https://kommunikasjon.ntb.no/pressemelding/19139020/more-passengers-but-fewer-aircraft-movements-in-october
- K1h – Avinor via Routesonline, «Limited passenger growth and reduced number of flights in 2019», jan 2020. https://routesonline.com/airports/2487/oslo-airport/news/288692/limited-passenger-growth-and-reduced-number-of-flights-in-2019
- K2a – Swedavia, «International travel continues to strengthen as Arlanda and Landvetter set October records», 4. nov 2026. https://www.swedavia.com/about-swedavia/swedaviasnewsroom/2026/international-travel-continues-to-strengthen-as-arlanda-and-landvetter-set-october-records/
- K2b – Swedavia, trafikkstatistikk desember og hele 2025, 7. jan 2026. https://www.swedavia.com/about-swedavia/swedaviasnewsroom/2026/swedavias-traffic-statistics-for-december-and-all-of-2025-strong-demand-for-both-international-and-domestic-travel/
- K2c – Transportstyrelsen, «Flygtrafikstatistik 2025», 2026, https://www.transportstyrelsen.se/globalassets/global/publikationer-och-rapporter/luftfart/flygtrafikstatistik-2025.pdf ; Realtid, «Statliga bolagets glädjesiffror döljer ett haveri för inrikesflyget» (overskrift)
- K2d – Copenhagen Airport, «Record year for Copenhagen Airport», 7. jan 2026. https://www.cph.dk/en/about-cph/press/news/2026/01/record%20year%20for%20copenhagen%20airport ; oktober 2026: https://www.cph.dk/en/about-cph/press/news/2026/11/more%20autumn%20travellers%20at%20copenhagen%20airport
- K2e – CPH via Routesonline, «CPH traffic data: close to 30.3 million passengers in 2019», jan 2020. https://www.routesonline.com/airports/2392/copenhagen-airports-as-cph/news/288730/cph-traffic-data-close-to-303-million-passengers-in-2019/
- K3 – TØI, «Reisevaner på fly 2023» (rapport 2025/2024, sammendrag), 2024; Hangar.no, 17. sep 2024. https://www.hangar.no/reisevaner-rapport-naermer-seg-2019-nivaet-i-norge/
- K4a – SAS AB, «Annual report FY25», side datert 27. mai 2026. https://www.sasgroup.net/files/documents/financial-reports/2025/sas-ab-annual-report-fy25.pdf
- K4b – SAS, «Air France-KLM moves to become majority owner in SAS …», 4. jul 2025. https://www.sasgroup.net/newsroom/press-releases/2025/air-franceklm-moves-to-become-majority-owner-in-sas-new-chapter-in-scandinavian-and-european-aviation/
- K4c – SAS, «SAS sikrer seg statlig storkontrakt fra DFØ», 16. jun 2026. https://www.sasgroup.net/newsroom/press-releases/2026/sas-sikrer-seg-statlig-storkontrakt-fra-dfo/
- K4d – SAS, «SAS secures strategic long-term corporate agreement with Equinor», 24. aug 2026. https://www.sasgroup.net/newsroom/press-releases/2026/sas-secures-strategic-long-term-corporate-agreement-with-equinor/
- K4e – Realtid (TT), «Fortsatt positiv trend för SAS» (overskrift), 2026. https://www.realtid.se/bors-finans/fortsatt-positiv-trend-for-sas/
- K4f – Altinget, «Forsvaret blir første kunde hos Norwegians flyvninger med fossilfritt flydrivstoff» (overskrift), dato ikke kontrollert. https://www.altinget.no/artikkel/forsvaret-blir-foerste-kunde-hos-norwegians-flyvninger-med-fossilfritt-flydrivstoff
- K4g – MLex, «Air France-KLM has offered EU remedies for SAS takeover, aims for Q1 2027 closing» (overskrift; betalingsmur), 5. nov 2026. https://www.mlex.com/mlex/mergers-acquisitions/articles/2546611
- K4h – SAS, «SAS strengthens key routes for summer 2027», 10. nov 2026. https://www.sasgroup.net/newsroom/press-releases/2026/sas-strengthens-key-routes-for-summer-2027/
- K5a – ch-aviation, «Ryanair confirms Oslo Rygge base closure from early 4Q» (overskrift), 2016. https://www.ch-aviation.com/news/46720-ryanair-confirms-oslo-rygge-base-closure-from-early-4q
- K5b – Ryanair, «Ryanair launches new Summer 2025 schedule for Oslo Torp», 22. apr 2025. https://corporate.ryanair.com/news/ryanair-launches-new-summer-2025-schedule-for-oslo-torp/
- K5c – Ryanair, «Ryanair marks 15 million passengers through Oslo Torp Airport», 22. okt 2026. https://corporate.ryanair.com/?p=31482
- K5d – Ryanair, «Ryanair continues to grow in Sweden with record summer 26 schedule …», 2026. https://corporate.ryanair.com/news/ryanair-continues-to-grow-in-sweden-with-record-summer-26-schedule-8-based-aircraft-83-routes-5-new-4-4m-passengers-p-a/
- K5e – Euronews, «Ryanair punishes Denmark over 'harmful' new tax …» (overskrift), 5. feb 2025, https://www.euronews.com/travel/2025/02/05/ryanair-punishes-denmark-over-harmful-new-tax-by-scrapping-flights-to-major-airports ; The Local, Billund (overskrift), 27. feb 2026
- K6a – AirlineGeeks, «Wizz Air Drops All Norwegian Domestic Flying» (overskrift), 31. mai 2021. https://airlinegeeks.com/2021/05/31/wizz-air-drops-all-norwegian-domestic-flying-reduces-oslo-network
- K7a – FlightGlobal, «Flyr administrator pessimistic over creditors' claims» (overskrift), 22. feb 2023. https://www.flightglobal.com/airlines/flyr-administrator-pessimistic-over-creditors-claims/152161.article
- K7b – Aviation Week, «Widerøe, DAT Awarded Subsidized Norwegian Route Contracts» (overskrift), 4. okt 2023. https://aviationweek.com/air-transport/airports-networks/wideroe-dat-awarded-subsidized-norwegian-route-contracts
- K7c – Aviation24 (BRA), https://www.aviation24.be/airlines/bra/forced-to-file-for-bankruptcy-of-airbus-operations-due-to-liquidity-shortage-atr72-600-operations-continue-as-planned/amp/ ; CAPA (overskrift), https://centreforaviation.com/news/avation-to-re-lease-two-atrs-returned-from-braathens-1350465
- K8a – Norwegian, «Norwegian and TUI signs agreement on charter flights». https://media.uk.norwegian.com/pressreleases/norwegian-and-tui-signs-agreement-on-charter-flights-3282914
- K8b – NTB/TUI, «Høstferien utsolgt på charter», 26. sep 2026. https://kommunikasjon.ntb.no/pressemelding/19077665/hostferien-utsolgt-pa-charter?lang=no
- K8c – Ving, «Ving fortsätter med direktcharter från Sundsvall …», 16. jul 2026. https://via.tt.se/pressmeddelande/4477585/ ; Apollo Norrköping (via.tt.se, 4. nov 2026)
- K9 – Konkurransetilsynet, «Norwegian allowed to acquire Widerøe», 21. des 2023, https://konkurransetilsynet.no/norwegian-allowed-to-acquire-wideroe/?lang=en ; vedtak A2024-1, https://konkurransetilsynet.no/wp-content/uploads/2024/01/A2024-1-Norwegian-Air-Shuttle-ASA-Wideroe-AS.pdf ; K9b – «Monitoring of the Norwegian aviation market expanded», des 2020, https://konkurransetilsynet.no/monitoring-of-the-norwegian-aviation-market-expanded/?lang=en
- K10a – Regjeringen, «Tildeling av kontrakter for enkelte FOT-ruter i Norge fra 2024», okt 2023 (søkeutdrag). https://www.regjeringen.no/no/aktuelt/tildeling-av-kontrakter-for-enkelte-fot-ruter-i-norge-fra-2024/id2996841/
- K10b – ch-aviation, «Widerøe scoops almost all Northern Norway PSOs» (overskrift), 15. feb 2022. https://www.ch-aviation.com/news/112568-wideroe-scoops-almost-all-northern-norway-psos
- K10c – Regjeringen, «Ny konkurranse om drift av FOT-ruter i Sør-Norge fra 1. november 2027», 15. jun 2026. https://www.regjeringen.no/no/aktuelt/ny-konkurranse-om-drift-av-fot-ruter-i-sor-norge-fra-1.-november-2027/id3165632/
- K10d – Regjeringen, «Høring: … utredning om FOT-rutetilbudet i Nord-Norge fra 1. november 2028», 2026. https://www.regjeringen.no/no/aktuelt/horing-regjeringen-ber-om-innspill-til-utredning-om-fot-rutetilbudet-i-nord-norge-fra-1.-november-2028/id3172652/
- K11a – Avinor, «Third runway – FAQ». https://om.avinor.no/en/innovation/third-runway/frequently-asked-questions/
- K11b – Naturvernforbundet, notat om tredje rullebane, 13. nov 2025. https://naturvernforbundet.no/content/uploads/2025/11/13.11.25-Notat-om-tredje-rullebane-pa-Gardermoen.pdf
- K11c – Avinor, «Om dagens rullebanekapasitet og kapasitetsøkende tiltak», mai 2023. https://cms12.regjeringen.no/contentassets/5c530bc3d7c84b0f843f05bc8878b09e/avinor_2023i_om-dagens-rullebanekapasitet-og-kapasitetsokende-tiltak_mai-2023.pdf
- K11d – Avinor/NTB, «Storsatsing på Oslo lufthavn …», 8. apr 2026. https://kommunikasjon.ntb.no/pressemelding/18855178/

**Børsnoterte sammenlignbare selskaper (P)**
- P1 – Ryanair, «Ryanair H1 PAT falls 15% to €2.15bn as unhedged oil doubles & traffic grows 6% at lower fares», 2. nov 2026. https://corporate.ryanair.com/?p=31532
- P2 – Wizz Air, «Unaudited results for the six months to 30 September 2026», 12. nov 2026. https://s204.q4cdn.com/169340705/files/doc_news/Half-Year-Results-2026.pdf
- P3 – easyJet, «Final Results», 25. nov 2026. https://mfn.se/a/easyjet/final-results
- P4 – Jet2, «Half year financial report» (gjengitt av James Sharp), 18. nov 2026, https://www.jamessharp.co.uk/market-news/jet2-half-year-financial-report/ ; sikring: Reuters via Euronext, «UK's Jet2 boosts fuel hedging after solid summer bookings» (overskrift), 3. sep 2026
- P5 – Finnair, «Finnair Group interim report 1 January–30 September 2026», 27. okt 2026. https://www.inderes.dk/releases/finnair-group-interim-report-1-january-30-september-2026
- P6 – Icelandair, «Icelandair: financial results Q3 2026», 22. okt 2026. https://mfn.se/a/icelandair-group/icelandair-financial-results-q3-2026
- P7 – Air France-KLM, «Air France-KLM Q3 2026 results», 5. nov 2026. https://www.webdisclosure.com/press-release/air-france-klm-q3-2026-results-UU7kovyUeKk
- P8 – Lufthansa Group, «Lufthansa Group increases operating profit …», 3. nov 2026. https://newsroom.lufthansagroup.com/en/lufthansa-group-increases-operating-profit--strong-demand-and-cost-discipline-more-than-offset-higher-fuel-costs/
- P9 – IAG, «IAG Q3 2026 financial results», 6. nov 2026, https://www.iairgroup.com/press-releases/2026/iag-q3-2026-financial-results ; sikring per kvartal: Travel Extra, 7. nov 2026, https://www.travelextra.ie/?p=158446
- P10a – IATA, «Middle East Disruptions and High Fuel Prices Halve Airline Industry Profitability», 7. jun 2026. https://www.iata.org/en/pressroom/2026-releases/06-07-middle-east-disruptions-high-fuel-prices-halve-airline-industry-profitability/
- P10b – IATA, «Air Passenger Demand Falls 0.5% in September», 30. okt 2026. https://www.iata.org/en/pressroom/2026-releases/10-30-air-passenger-falls-september/

**Drivstoff, valuta, karbon og avgifter (R)**
- R1a – EIA, «U.S. Gulf Coast Kerosene-Type Jet Fuel Spot Price FOB» (daglig), publisert 25. nov 2026, data til 24. nov 2026. https://www.eia.gov/dnav/pet/hist/EER_EPJK_PF4_RGC_DPGD.htm
- R1b – EIA, «Europe Brent Spot Price FOB» (daglig), 25. nov 2026. https://www.eia.gov/dnav/pet/hist/RBRTED.htm
- R1c – IATA, «Jet Fuel Price Monitor», uken til 20. nov 2026. https://www.iata.org/en/publications/economics/fuel-monitor/
- R2a – Wikipedia, «2026–2028 world oil market chronology», sist endret 17. okt 2026 (sekundær). https://en.wikipedia.org/wiki/2026%E2%80%932028_world_oil_market_chronology
- R2b – Anadolu, «Oil and European gas prices fall amid renewed attacks in Strait of Hormuz» (overskrift), 25. nov 2026. https://www.aa.com.tr/en/economy/oil-and-european-gas-prices-fall-amid-renewed-attacks-in-strait-of-hormuz/4136916
- R2c – Discovery Alert, «Why the Crude Oil Price Fell 20% While Hormuz Attacks Continued» (overskrift), 26. nov 2026. https://discoveryalert.com/analysis/crude-oil-price-fall-hormuz-attacks-november-2026/
- R2d – Marketcalls, «Strait of Hormuz: Attacks Rise, Oil Flows at Half» (overskrift), nov 2026. https://www.marketcalls.in/commodities/strait-of-hormuz-november-2026.html
- R3a – EIA, «Short-Term Energy Outlook», 10. nov 2026 (tabell 2). https://www.eia.gov/outlooks/steo/
- R3b – Commodity Board, ICE Brent-kurve (~27. okt 2026).
- R3c – Commodity Board, «Crude oil futures ease from highs as curve flattens but backwardation persists», 22. sep 2026. https://commodity-board.com/crude-oil-futures-ease-from-highs-as-curve-flattens-but-backwardation-persists
- R4 – Norges Bank, valutakurser (EXR), lastet ned 27. nov 2026. https://data.norges-bank.no/api/data/EXR/B.USD+EUR.NOK.SP?format=csv&startPeriod=2019-01-01
- R5 – AeroTime, «Airline fuel hedging: who is protected in Iran's fuel crisis», 3. apr 2026. https://www.aerotime.aero/articles/airline-fuel-hedging-iran-conflict-crisis
- R6a – European Commission, «Reducing emissions from aviation». https://climate.ec.europa.eu/areas-action/transport-decarbonisation/reducing-emissions-aviation_en
- R6b – Norton Rose Fulbright, «The EU's latest proposals for the EU ETS: its interaction with CORSIA» (udatert, om forslaget 17. jul 2026); Rådet, WK-10833-2026-INIT, https://data.consilium.europa.eu/doc/document/WK-10833-2026-INIT/en/pdf
- R6c – GMK Center, «European carbon prices exceeded €90/t in November», nov 2026. https://gmk.center/en/news/european-carbon-prices-exceeded-e90-t-in-november/
- R6d – ESMA, «Carbon Markets Report 2026», jul 2026. https://www.esma.europa.eu/sites/default/files/2026-07/ESMA50-481369926-34622_Carbon_markets_report_2026.pdf
- R7a – Luftfartstilsynet/Miljødirektoratet, «Høringsnotat ReFuelEU Aviation-forskriften», jul 2026. https://prod.luftfartstilsynet.no/globalassets/dokumenter/horinger/2026/forslag-til-forskrift-om-bruk-av-alternative-flydrivstoff-refueleu-aviation-forskriften/horingsnotat-refueleu-aviation-forskriften.pdf
- R7b – Europalov, «Bærekraftig drivstoff til luftfart (ReFuelEU)». https://europalov.no/rettsakt/baerekraftig-drivstoff-til-luftfart-refueleu/id-28273
- R7c – EASA, «ReFuelEU Aviation Annual Technical Report 2026», 17. sep 2026. https://www.easa.europa.eu/en/document-library/general-publications/refueleu-aviation-annual-technical-report-2026
- R8a – Skatteetaten, «Satser – flypassasjeravgift» (2025, 2026). https://www.skatteetaten.no/satser/flypassasjeravgift/ ; Store norske leksikon, «flypassasjeravgift», https://snl.no/flypassasjeravgift
- R8b – Arbeiderpartiet, budsjettavtale Ap–Sp–SV–Rødt for 2027, 25. nov 2026 (PDF). https://res.cloudinary.com/arbeiderpartiet/image/upload/fl_attachment:avtale-og-verbaler/v1/ievv_filestore/5008405142dd4554a48e2c798b595371f3afdf21ec294ef89ad4e32b1da0db59 ; Aftenposten, «Fire partier enige om statsbudsjett …» (overskrift), 25. nov 2026
- R8c – Flysmart24, «Drar inn milliarder på passasjeravgiften» (overskrift), 7. okt 2026, https://flysmart24.no/2026/10/07/drar-inn-milliarder-pa-passasjeravgiften/ ; osloairports.com, 7. okt 2026
- R8d – Skatteverket, «Act on tax on air travel to be abolished on 1 July 2025», des 2024. https://skatteverket.se/servicelankar/otherlanguages/englishengelska/news/news2024/news/actontaxonairtraveltobeabolishedon1july2025.5.262c54c219391f2e963461b.html
- R8e – Skattestyrelsen, «Passenger tax on airline travel». https://skat.dk/en-us/businesses/taxes-and-duties-on-goods-and-services/passenger-tax-on-airline-travel
- R9a – Stortinget, vedtak statsbudsjettet 2026 (kap. 1310). https://stortinget.no/no/Saker-og-publikasjoner/Vedtak/Vedtak/Sak/?p=104906
- R9b – Samferdselsdepartementet, Prop. 1 S (2026–2027), rettet utgave 3. nov 2026 (søkeutdrag). https://www.regjeringen.no/contentassets/befc1f18e173434380a03819dbe10f03/no/pdfs/prp202620270001_sddddpdfs.pdf
- R9c – Nettavisen, FOT-priser Sør-Norge +20 % (overskrift), 25. apr 2026.
- R10 – Luftfartstilsynet, AIC «New airport charges for 2026 concerning all airports operated by Avinor AS», 2025 (søkeindeks; siden ga 404). https://prod.luftfartstilsynet.no/en/aviation-market/regulations/aic/aic-i/2025/0825-new-airport-charges-for-2026-concerning-all-airports-operated-by-avinor-as/

**Makro (M)**
- M1 – Norges Bank, «Styringsrenten uendret på 4,5 prosent», 5. nov 2026, https://www.norges-bank.no/aktuelt/nyheter/Pressemeldinger/2026/2026-11-05-rente/ ; rentemøtet 24. sep 2026; M1b – Pengepolitisk rapport 3/26, 24. sep 2026, https://www.norges-bank.no/aktuelt/publikasjoner/Pengepolitisk-rapport/2026/ppr-32026/nettrapport-ppr-32026/
- M2 – SSB, Nasjonalregnskap Q3 2026, 26. nov 2026. https://www.ssb.no/knr
- M3 – SSB, «Strømprisene trakk opp prisveksten i oktober», 10. nov 2026. https://www.ssb.no/priser-og-prisindekser/konsumpriser/statistikk/konsumprisindeksen/artikler/stromprisene-trakk-opp-prisveksten-i-oktober
- M4 – NAV, «Hovedtall om arbeidsmarkedet. Oktober 2026», nov 2026; SSB, AKU, 25. nov 2026, https://www.ssb.no/aku
- M5 – TBU, «Grunnlaget for inntektsoppgjørene 2026», feb 2026, https://www.regjeringen.no/no/aktuelt/grunnlaget-for-inntektsoppgjorene-2026-forelopig-rapport/id3149137/ ; «Etter inntektsoppgjørene 2026», jun 2026; M5b – SSB, Konjunkturtendensene, 15. sep 2026, https://www.ssb.no/nasjonalregnskap-og-konjunkturer/konjunkturer/statistikk/konjunkturtendensene/tabeller-kt/tabell-1-kt-tbml-277375
- M6a – Sveriges Riksbank, «Styrräntan höjs till 2 procent», nov 2026; M6b – hurbra.se (KI-barometeret okt), 13. nov 2026 (sekundær); M6c – Nationalbanken, renteforhøjelse 10. sep 2026; Danmarks Statistik, forbrugertillid, 20. nov 2026, https://www.dst.dk/nytserie/133 ; M6d – ECB, pengepolitisk beslutning 29. okt 2026
- M7 – Finans Norge, Forventningsbarometeret Q4 2026, 10. nov 2026. https://www.finansnorge.no/tema/statistikk-og-analyse/forventningsbarometeret/
- M8a – Hangar.no, «Regjeringen foreslår 3,36 milliarder kroner til luftfarten – 2,58 milliarder går til FOT-ruter» (overskrift + tall), 7. okt 2026. https://www.hangar.no/regjeringen-foreslar-336-milliarder-kroner-til-luftfarten-258-milliarder-gar-til-fot-ruter/
- M9 – SSB, Flytrafikk (okt 2026), 27. nov 2026. https://www.ssb.no/transport-og-reiseliv/statistikker/flytrafikk
- M10a – SSB, «Rekordmange overnattingar i 2025», 4. feb 2026; overnattinger sep 2026, 4. nov 2026. https://www.ssb.no/transport-og-reiseliv/reiseliv/statistikk/overnattingar
- M10b – SSB, Reiseundersøkelsen: «Nordmenn dro på litt færre feriereiser i 2025», 26. feb 2026; «… flere feriereiser i 1. halvår 2026», 27. aug 2026. https://www.ssb.no/transport-og-reiseliv/reiseliv/statistikk/reiseundersokelsen
- M11 – Hospitality Net (GBTA), 4. nov 2026 og 22. apr 2026 (overskrifter). https://www.hospitalitynet.org/news/4135251/ ; https://www.hospitalitynet.org/news/4132020/
- M12a – NTB/TUI (= K8b); M12b – Realtid, «Ving på rekordnivåer igen» (overskrift), jul 2026; M12c – Dertour, vinter 2026/27 (sommer 2026, sekundær)

## Merknader om datagrunnlaget

- **To motstridende sikringstall:** Q3-rapporten sier ~25 % av 2027 sikret; samtalen og pressen sier ~30 % av Q1 2027 til ~USD 660/t. Begge kan stemme
  (Q1 høyere enn resten av året). Siden bruker rapporten.
- **Yield 2025:** 0,91 (tabell) mot 0,94 (tekst) i årsrapporten.
- **Søkeutdrag** (ikke hentet side) er merket; de bør kontrolleres på NewsWeb eller primærkilden før de går inn i rapporten: Avinor-avgiftene 2026 og 2027,
  CO2-avgiften 2027, kap. 1310 for 2027, statens aksjer etter konverteringen.
- **Premisser i oppgaven som ikke stemte:** kronen er sterk, ikke svak; det norske innblandingskravet er 2 % fra 2026, ikke 0,5 %; Wizz forlot norsk
  innenlands i 2021, ikke 2022.
- **Kontroll 29. nov 2026:** siden er gått gjennom mot oppdraget (avsnitt 0–9 og kildelisten er komplette). Ingen nye kilder er lest etter 27. nov;
  OPEC+-møtet 29. nov, novembertrafikken (~4. des) og NLTG-godkjenningen må legges inn når de kommer.


## 10. Rettelser og kontroller 29. november 2026 (modellbyggingen)

Der de to pakkene sprikte, vant selskapets dokument; denne siden er rettet der den var feil.

| Punkt | Hva denne siden sa | Hva som gjelder | Kilde |
|---|---|---|---|
| Kurs 27. nov 2026 | 13,31 (EST) | 13,235 (sluttkurs) | Yahoo Finance, daglig historikk |
| Statens aksjer | «har fortsatt aksjer» | 0 – solgt 4. jun 2025 til NOK 13,60 | NewsWeb 648311, 645999 |
| Avinor 2027 (+14 %) | søkeutdrag | ikke publisert av Avinor; tatt ut | partner.avinor.no (Service Catalogue 2026) |
| CO2-avgift 2027 (4,85 kr/l) | søkeutdrag | ikke bekreftet; 2026-sats 4,18 kr/l og ETS-fritaket bekreftet | Skatteetaten |
| FOT-budsjettet | 2 036 / 2 498,8 / 2 583,1 | 2026 bekreftet; 2024 er revidert budsjett; 2027 ikke bekreftet | Innst. 13 S (2025–26); DFØ statsregnskap |
| EU-godkjenning NLTG | «ventet før årsskiftet» | ingen EU-saksnummer eller vedtak funnet per 29. nov; selskapet 28. okt: «progressing as planned» | EUR-Lex, EU-kommisjonens pressetjeneste, NewsWeb |
| Terminkurve | ICE ~27. okt (gammel) | NYMEX Brent (BZ) og ULSD (HO) per 27. nov 2026 | Yahoo Finance (oppgjørskurser) |
| Peer-marginer over ti år | manglet | samlet fra årsrapportene FY2015–FY2026 (se KILDER.md §5) | selskapenes årsrapporter |
