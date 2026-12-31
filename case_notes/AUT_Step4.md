# Austria Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The validated annual rows are merged
into `data_clean/regime_structural.csv`, the canonical panel. Austria (AUT) is one
continuous country throughout the period. No economic outcome, V-Dem, Polity, or
CHISOLS evidence was used.

## Result

- `RegimeChange = 1` in **51 country-years**: 1945–1949, 1951, 1953, 1955,
  1958, 1959, 1961, 1963, 1964, 1968, 1970–1975, 1977, 1979, 1981, 1982,
  1984–1986, 1988–1994, 1996–1999, 2001, 2003, 2005, 2007–2014, 2016, and
  2019.
- `StructuralChange = 1` in **1946, 1949, 1963, 1975, 1987, 1993, and 2014
  only**, for **PS-AUT-01 [1945,1946]**, **PS-AUT-02 [1948,1949]**,
  **PS-AUT-03 [1961,1963]**, **PS-AUT-04 [1975,1975]**,
  **PS-AUT-05 [1985,1987]**, **PS-AUT-06 [1991,1993]**, and
  **PS-AUT-07 [2012,2014]**, respectively.
- All **55 CCP event rows** are dispositioned below: one reinstatement and 54
  amendment years. CCP has explicit coverage for all 75 years. CCP's content
  fields often reproduce or impute a later constitutional snapshot; they are
  used only as navigation. The actual federal instruments decide content.
- Party-finance rules qualify formally only when they create a general national
  mechanism. They contribute to dimension (c) only for a new durable
  organizational relationship. Amount revisions and reporting changes are not
  allowed to create rolling structural episodes.

## Named source register

S1 and S2 were screened for every CCP year and non-event. S2 was supplied as a
complete 55-row event extract from the original file; coded values were not
interpreted as legal proof. Sources S3–S27 are official legal or institutional
records. Elections and appropriations are used only as operative evidence.

- **S1 — Comparative Constitutions Project, Chronology v6, Austria rows:**
  original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW-code 305 has 75 rows, all with coverage.
- **S2 — Comparative Constitutions Project, Content v3, all 55 Austria event
  rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`;
  [CCP downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Bundeskanzleramt, Rechtsinformationssystem (RIS), consolidated
  Bundes-Verfassungsgesetz with original-version and amendment history:**
  [B-VG official text and history](https://www.ris.bka.gv.at/Dokumente/Erv/ERV_1930_1/ERV_1930_1.html).
  Historical versions and the gazette instruments identified there were used for
  every CCP disposition.
- **S4 — Restoration and first national election:** [Verfassungs-Überleitungsgesetz,
  StGBl. 4/1945](https://www.ris.bka.gv.at/Dokumente/Erv/ERV_1945_4/ERV_1945_4.html);
  [Verbotsgesetz, StGBl. 13/1945](https://www.ris.bka.gv.at/Dokumente/Erv/ERV_1945_13/ERV_1945_13.html);
  [Wahlgesetz, StGBl. 198/1945](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1945_198_0/1945_198_0.pdf);
  [Parlament, Nationalrat and Bundesrat first met on 19 December 1945 and the
  Allied control regime](https://www.parlament.gv.at/aktuelles/news/Wie-Gesetze-waehrend-der-Besatzungszeit-entstanden-sind/).
- **S5 — Constitutional adjudication:** [Verfassungs- und
  Verwaltungsgerichtsbarkeits-Novelle 1946, BGBl. 211/1946](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1946_211_0/1946_211_0.pdf);
  [Verfassungsgerichtshofgesetz 1953](https://www.ris.bka.gv.at/Dokumente/Erv/ERV_1953_85/ERV_1953_85.html);
  [VfGH official institutional history](https://www.vfgh.gv.at/verfassungsgerichtshof/geschichte/geschichte_ueberblick.de.html),
  recording restoration in 1945, resumption in 1946, and the 1964, 1975, 1991,
  2008, 2014, and 2015 jurisdictional changes.
- **S6 — Nationalsozialistengesetz, BGBl. 25/1947, including national electoral
  and office disabilities:** [official gazette](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1947_25_0/1947_25_0.pdf);
  [current consolidated Verbotsgesetz and historical notes](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000207).
- **S7 — 1948 audit reform and 1949 electoral reform:** [B-VG amendment on
  Rechnungskontrolle, BGBl. 143/1948](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1948_143_0/1948_143_0.pdf);
  [Nationalrats-Wahlordnung 1949, BGBl. 129/1949](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1949_129_0/1949_129_0.pdf);
  [BMI, official 1953 election booklet explaining the 1949 loosely bound list](https://www.bmi.gv.at/412/nationalratswahlen/nationalratswahl_1953/files/nationalratswahl_2221953.pdf).
- **S8 — Federal-president selection and Constitutional Court implementation:**
  [Bundespräsidentenwahlgesetz 1951, BGBl. 42/1951](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1951_42_0/1951_42_0.pdf);
  S5; [Bundespräsident, first popular election in 1951](https://www.bundespraesident.at/aktuelles/detail/wahlergebnisse-seit-1951).
- **S9 — 1955–1961 constitutional and parliamentary reforms:**
  [BGBl. 281/1955, obligatory extraordinary Nationalrat sessions](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1955_281_0/1955_281_0.pdf);
  [BGBl. 12/1958, VfGH jurisdiction](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1958_12_0/1958_12_0.pdf);
  [BGBl. 171/1959](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1959_171_0/1959_171_0.pdf);
  [BGBl. 155/1961](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1961_155_0/1961_155_0.pdf);
  [Parlament, history of the Nationalrat's 1961 question time](https://www.parlament.gv.at/dokument/unterlagen/Interview_Karl-Blecha_BF.pdf).
- **S10 — First statutory parliamentary-club finance:** [Bundesgesetz,
  BGBl. 286/1963](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1963_286_0/1963_286_0.pdf);
  [Rechnungshof report recording the 1963 introduction and operation of club
  support](https://www.parlament.gv.at/dokument/X/III/81/imfname_781594.pdf);
  [Parlament, present statutory club-financing framework](https://www.parlament.gv.at/verstehen/das-hohe-haus/klubs/finanzierung/index.html).
- **S11 — Treaty approval and review:** [B-VG amendment, BGBl. 59/1964](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1964_59_0/1964_59_0.pdf);
  S5.
- **S12 — 1970–1973 selection and direct-democracy statutes:**
  [Nationalrats-Wahlordnung 1971, BGBl. 391/1970](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1970_391_0/1970_391_0.pdf);
  [BMI, 1971 election and retained loosely bound list](https://www.bmi.gv.at/412/Nationalratswahlen/Nationalratswahl_1971/files/nationalratswahl-10101971.pdf);
  [Bundespräsidentenwahlgesetz 1971](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1971_57_0/1971_57_0.pdf);
  [Volksabstimmungsgesetz 1972](https://www.ris.bka.gv.at/eli/bgbl/1973/79/P0/NOR40152917);
  [Volksbegehrengesetz 1973](https://ris.bka.gv.at/eli/bgbl/1973/344/P1/NOR12007742).
- **S13 — 1974–1975 parliamentary, judicial, party, and rules reforms:**
  [B-VG-Novelle 1974, BGBl. 444/1974](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1974_444_0/1974_444_0.pdf);
  [B-VG judicial-review amendment, BGBl. 302/1975](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1975_302_0/1975_302_0.pdf);
  [Parteiengesetz, BGBl. 404/1975](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1975_404_0/1975_404_0.pdf);
  [Geschäftsordnungsgesetz 1975](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000576);
  S5.
- **S14 — Presidential succession and ombudsman checking:**
  [BGBl. 323/1977](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1977_323_0/1977_323_0.pdf);
  [Volksanwaltschaftsgesetz 1977, BGBl. 121/1977](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1977_121_0/1977_121_0.pdf).
- **S15 — 1979–1982 reforms and replacement club finance:**
  [BGBl. 92/1979](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1979_92_0/1979_92_0.pdf);
  [BGBl. 350/1981](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1981_350_0/1981_350_0.pdf);
  [BGBl. 354/1982](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1982_354_0/1982_354_0.pdf);
  [Klubfinanzierungsgesetz 1982, BGBl. 356/1982](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1982_356_0/1982_356_0.pdf).
- **S16 — Party political education and 1985 budget operation:**
  [Publizistikförderungsgesetz 1984, BGBl. 369/1984](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000784);
  [Klubfinanzierungsgesetz 1985, BGBl. 156/1985](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000815);
  [official Bundesfinanzgesetz 1985 with the appropriation for parties' civic
  education](https://www.parlament.gv.at/dokument/XVI/I/400/imfname_268611.pdf);
  [BKA, operative party and party-academy funding](https://www.bundeskanzleramt.gv.at/agenda/parteienfinanzierung/parteien-und-parteiakademienforderung.html).
- **S17 — 1986 constitutional/Budget Act reform and 1987 operation:**
  [B-VG amendment, BGBl. 212/1986](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1986_212_0/1986_212_0.pdf);
  [Bundeshaushaltsgesetz, BGBl. 213/1986](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1986_213_0/1986_213_0.pdf);
  [official 1987 budget record applying the new framework](https://www.parlament.gv.at/dokument/XVII/I/10/imfname_263674.pdf).
- **S18 — Independent administrative review and national electoral access:**
  [B-VG amendment, BGBl. 685/1988](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1988_685_0/1988_685_0.pdf);
  S5; [Volksbefragungsgesetz 1989](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001008);
  [Wahlrechtsanpassungsgesetz 1990, BGBl. 148/1990](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1990_148_0/1990_148_0.pdf);
  [Parlament, official report recording overseas Austrians' acquisition of
  national voting rights in 1990](https://www.parlament.gv.at/dokument/BR/III-BR/179/imfname_623132.pdf).
- **S19 — 1991–1994 administrative review and electoral/EU reforms:**
  [B-VG amendment, BGBl. 565/1991](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1991_565_0/1991_565_0.pdf);
  [Nationalrats-Wahlordnung 1992, BGBl. 471/1992](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001199);
  [BMI, actual 1994 preference-vote results](https://www.bmi.gv.at/412/nationalratswahlen/nationalratswahl_1994/files/nrw-erg-vorzugsstimmen-1994.pdf);
  [B-VG amendment, BGBl. 508/1993](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1993_508_0/1993_508_0.pdf);
  [B-VG/EU amendment, BGBl. 1013/1994](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1994_1013_0/1994_1013_0.pdf).
- **S20 — 1996–2001 EU, electoral, and institutional reforms:**
  [BGBl. 437/1996](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1996_437_0/1996_437_0.pdf);
  [BGBl. 659/1996](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1996_659_0/1996_659_0.pdf);
  [Europawahlordnung and Europa-Wählerevidenzgesetz, BGBl. 118/1996](https://www.ris.bka.gv.at/Dokumente/BgblPdf/1996_118_0/1996_118_0.pdf);
  [BGBl. I 87/1997](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_1997_I_87/BGBLA_1997_I_87.pdf);
  [BGBl. I 83/1998](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_1998_I_83/BGBLA_1998_I_83.pdf);
  [BGBl. I 8/1999](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_1999_I_8/BGBLA_1999_I_8.pdf);
  [BGBl. I 121/2001](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2001_I_121/BGBLA_2001_I_121.pdf).
  Amount-only changes in the 1991, 2000, and 2001 PartG amendments were checked
  against the same official gazette series and excluded from both dimensions.
- **S21 — 2003 and 2005:** [BGBl. I 90/2003, electoral amendments](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2003_I_90/BGBLA_2003_I_90.pdf);
  [BGBl. I 100/2003, constitutional and VfGG amendments](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2003_I_100/BGBLA_2003_I_100.pdf);
  [BGBl. I 54/2005, Bundesrat chair selection](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2005_I_54/BGBLA_2005_I_54.pdf);
  [BGBl. I 71/2003, Budgetbegleitgesetz and PartG reporting](https://www.ris.bka.gv.at/Dokumente/BgblPdf/2003_71_1/2003_71_1.pdf).
- **S22 — 2007–2009:** [BGBl. I 5/2007](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2007_I_5/BGBLA_2007_I_5.pdf);
  [BGBl. I 27/2007, voting age, candidacy, and Nationalrat term](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2007_I_27/BGBLA_2007_I_27.pdf);
  [BGBl. I 1/2008, budget checks](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2008_I_1/BGBLA_2008_I_1.pdf);
  [BGBl. I 2/2008](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2008_I_2/BGBLA_2008_I_2.pdf);
  [BGBl. I 31/2009](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2009_I_31/BGBLA_2009_I_31.pdf);
  [BGBl. I 106/2009](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2009_I_106/BGBLA_2009_I_106.pdf).
- **S23 — 2010–2011:** [Lissabon-Begleitnovelle, BGBl. I 57/2010](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2010_I_57/BGBLA_2010_I_57.pdf);
  [BGBl. I 98/2010, Rechnungshof and courts](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2010_I_98/BGBLA_2010_I_98.pdf);
  [Wahlrechtsänderungsgesetz 2010, BGBl. I 13/2010](https://www.ris.bka.gv.at/eli/bgbl/I/2010/13/20100226);
  [Wahlrechtsänderungsgesetz 2011, BGBl. I 43/2011](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2011_I_43/BGBLA_2011_I_43.pdf).
- **S24 — 2012 party integration and operation:**
  [Parteiengesetz 2012, BGBl. I 56/2012](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007889);
  [Parteien-Förderungsgesetz 2012, BGBl. I 57/2012](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007891);
  S16 (BKA's account of annual permanent-activity payments and the two one-off
  mechanisms).
- **S25 — 2012–2014 judicial and parliamentary checking:**
  [OPCAT-Durchführungsgesetz, BGBl. I 1/2012](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2012_I_1/BGBLA_2012_I_1.pdf);
  [EBIG-Einführungsgesetz, BGBl. I 12/2012](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2012_I_12/BGBLA_2012_I_12.pdf);
  [Verwaltungsgerichtsbarkeits-Novelle 2012, BGBl. I 51/2012](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2012_I_51/BGBLA_2012_I_51.pdf);
  [ESM-Begleitnovelle, BGBl. I 65/2012](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2012_I_65/BGBLA_2012_I_65.pdf);
  [BGBl. I 114/2013, party application for norm review](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2013_I_114/BGBLA_2013_I_114.pdf);
  [BGBl. I 101/2014](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2014_I_101/BGBLA_2014_I_101.pdf);
  [Informationsordnungsgesetz, BGBl. I 102/2014](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20009039);
  S5.
- **S26 — 2016 and 2019:** [Jugendausbildungsgesetz/BGBl. I 41/2016,
  eligibility and loss of national mandates](https://www.ris.bka.gv.at/eli/bgbl/I/2016/41);
  [Wahlrechtsänderungsgesetz 2017, BGBl. I 106/2016](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2016_I_106/BGBLA_2016_I_106.pdf);
  [PartG amendment, BGBl. I 55/2019](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007889);
  [Klubfinanzierungsgesetz amendment, BGBl. I 56/2019](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10000815);
  [BGBl. I 57/2019, parliamentary-staff disciplinary commission, screened and
  excluded](https://www.parlament.gv.at/dokument/XXVI/I/676/fnameorig_758947.html).
- **S27 — Later federal reform and competence amendments screened for the CCP
  partition:** [Bildungsreformgesetz 2017](https://www.bmbwf.gv.at/Themen/schule/schulrecht/erk/bildungsreformgesetz_2017.html);
  [2019 federal-competence amendment](https://www.parlament.gv.at/dokument/XXVI/I/301/fnameorig_714486.html);
  S3 and S20 for the 2000, 2002, and 2004 administrative/procurement acts.

## 1. Continuity and national-scope application

AUT remains one country through the 1929 order, authoritarian interruption,
provisional 1945 government, restored republic, 1955 State Treaty, and all later
amendments. The legal baseline is the Bundes-Verfassungsgesetz in its 1929 form,
reinstated by StGBl. 4/1945 as it stood on 5 March 1933. StGBl. 5/1945 supplied
the provisional governmental arrangement until the restored Nationalrat first
met. The 1945 Verbotsgesetz and first Wahlgesetz changed party competition and
national selection in the same year; the VfGH resumed actual work in 1946. These
are events in one AUT series, not new panel countries.

The State Treaty ended the Allied control regime in 1955 without replacing the
constitution. Neutrality and external sovereignty do not by themselves create a
formal or structural event. The 1955 Article 28(2) amendment is different: it
required the Federal President to convene an extraordinary Nationalrat session
on demand by the Government, one third of the Nationalrat, or the Bundesrat.

Formal acceptance requires direct national access or authority. Federal–Land
competence, municipal government, rights, social/economic policy, routine court
organization and procedure, salaries, and ordinary administration are excluded.
National electoral and party-finance rules qualify formally only for a new
general mechanism. Constitutional adjudication, judicial-governance transfers,
emergency/decree allocation, national ombudsman/inquiry/audit powers, and
substantive parliamentary rules are included. Failed proposals, individual
successions, alternation, and court judgments under old rules remain excluded.

For StructuralChange, the effective years must differ by no more than two.
Preference/candidate rules can establish (b) only by changing representatives'
dependence on party leadership. Franchise expansion and seat arithmetic alone
cannot. Party financing establishes (c) only for durable operation of permanent
party or parliamentary-party organizations. Repeated strengthening of checking
remains (a), and persistence cannot produce another episode.

## 2. Accepted formal-event ledger

For CCP rows, S1+S2 supply the event and S3 plus the identified act supplies
content. For a non-CCP act, S1's non-event is stated explicitly and the official
act decides. Multiple acts in a year collapse to one annual ID.

| Event | Year | CCP status | Qualifying national content | Sources |
|---|---:|---|---|---|
| RC-AUT-01 | 1945 | Reinstated, evntid 56 | Restoration of the 1929 national order; provisional national government; Nazi party prohibition; first national election and Nationalrat/Bundesrat authority | S1, S2, S3, S4 |
| RC-AUT-02 | 1946 | Amendment, evntid 1959 | Constitutional and administrative courts' jurisdiction and operation | S1, S2, S3, S5 |
| RC-AUT-03 | 1947 | Non-event | Nationalsozialistengesetz's general national voting, candidacy, and public-office disabilities | S1, S6 |
| RC-AUT-04 | 1948 | Amendment, evntid 1960 | Rechnungskontrolle: national audit authority and independence; denazification eligibility changes collapse into the year | S1, S2, S3, S7 |
| RC-AUT-05 | 1949 | Non-event | Nationalrats-Wahlordnung: national list selection and preference/candidate-choice rules | S1, S7 |
| RC-AUT-06 | 1951 | Non-event | First general Federal President election statute | S1, S8 |
| RC-AUT-07 | 1953 | Non-event | VfGG: national constitutional-court jurisdiction and procedure; Spätheimkehrer eligibility rules screened in the same year | S1, S5, S6 |
| RC-AUT-08 | 1955 | Amendment, evntid 57 | Article 28(2): mandatory extraordinary Nationalrat sessions on governmental/minority/Bundesrat demand | S1, S2, S3, S9 |
| RC-AUT-09 | 1958 | Amendment, evntid 1963 | Expansion of VfGH jurisdiction | S1, S2, S3, S5, S9 |
| RC-AUT-10 | 1959 | Amendment, evntid 1964 | Federal administration, Federal President, and Rechnungshof authority | S1, S2, S3, S9 |
| RC-AUT-11 | 1961 | Amendment, evntid 1966 | National budget and audit authority; new parliamentary question-time checking | S1, S2, S3, S9 |
| RC-AUT-12 | 1963 | Amendment excluded; statute accepted | First general statutory financing of parliamentary parties' continuing work | S1, S2, S3, S10 |
| RC-AUT-13 | 1964 | Amendment, evntid 58 | Nationalrat treaty consent and VfGH review of treaty legality | S1, S2, S3, S11 |
| RC-AUT-14 | 1968 | Amendment, evntid 1969 | Lower national voting age and related electoral eligibility | S1, S2, S3 |
| RC-AUT-15 | 1970 | Non-event | Replacement Nationalrats-Wahlordnung; parliamentary Hauptaussschuss and audit authority over state enterprises | S1, S3, S12 |
| RC-AUT-16 | 1971 | Non-event | Replacement Federal President election statute | S1, S12 |
| RC-AUT-17 | 1972 | Amendment excluded; statute accepted | General national referendum procedure and access | S1, S2, S3, S12 |
| RC-AUT-18 | 1973 | Amendment excluded; statute accepted | General national popular-initiative procedure and access to lawmaking | S1, S2, S3, S12 |
| RC-AUT-19 | 1974 | Amendment, evntid 1289 | Comprehensive national legislative, executive, and judicial-authority changes | S1, S2, S3, S13 |
| RC-AUT-20 | 1975 | Amendment, evntid 1973 | Expanded VfGH review, including parliamentary-minority and individual standing; national parliamentary rules; general direct party finance | S1, S2, S3, S5, S13 |
| RC-AUT-21 | 1977 | Amendment, evntid 1974 | Presidential representation/succession and national ombudsman checking | S1, S2, S3, S14 |
| RC-AUT-22 | 1979 | Amendment, evntid 1975 | National electoral eligibility and federal-officer rules | S1, S2, S3, S15 |
| RC-AUT-23 | 1981 | Amendment, evntid 1290 | Ombudsman, constitutional-review, budget, and parliamentary-checking changes | S1, S2, S3, S15 |
| RC-AUT-24 | 1982 | Amendment, evntid 1976 | Nationalrat session and Federal President rules; replacement continuing club finance | S1, S2, S3, S15 |
| RC-AUT-25 | 1984 | Amendment, evntid 1978 | National legislative/constitutional-review changes; PubFG party political-education finance | S1, S2, S3, S16 |
| RC-AUT-26 | 1985 | Non-event | Replacement statutory financing of Nationalrat and Bundesrat clubs | S1, S16 |
| RC-AUT-27 | 1986 | Amendment, evntid 1979 | New national budget and legislative-audit framework | S1, S2, S3, S17 |
| RC-AUT-28 | 1988 | Amendment, evntid 1291 | Independent administrative senates, VfGH review, and national institutional checks | S1, S2, S3, S18 |
| RC-AUT-29 | 1989 | Non-event | General national consultative-referendum procedure | S1, S18 |
| RC-AUT-30 | 1990 | Amendment excluded; statute accepted | Overseas Austrians acquire national voting rights | S1, S2, S3, S18 |
| RC-AUT-31 | 1991 | Amendment, evntid 1982 | Independent administrative senates acquire review powers; related national checking rules | S1, S2, S3, S19 |
| RC-AUT-32 | 1992 | Amendment, evntid 1983 | National electoral and no-confidence rules; replacement NRWO with regional lists and preference voting | S1, S2, S3, S19 |
| RC-AUT-33 | 1993 | Amendment, evntid 1984 | Parliamentary sessions, treaty/audit, and VfGH rules | S1, S2, S3, S19 |
| RC-AUT-34 | 1994 | Amendment, evntid 1985 | EU-affairs parliamentary participation, VfGH nominations, treaty, and judicial rules | S1, S2, S3, S19 |
| RC-AUT-35 | 1996 | Amendment, evntid 1293 | Nationalrat sessions, EU participation, treaty promulgation, and European electoral framework | S1, S2, S3, S20 |
| RC-AUT-36 | 1997 | Amendment, evntid 1294 | Presidential succession, independent asylum adjudication, and national budget/judicial rules | S1, S2, S3, S20 |
| RC-AUT-37 | 1998 | Amendment, evntid 1295 | Expanded parliamentary participation in EU affairs | S1, S2, S3, S20 |
| RC-AUT-38 | 1999 | Amendment, evntid 1296 | Federal-officer, defense, parliamentary-session, audit, and VfGH rules | S1, S2, S3, S20 |
| RC-AUT-39 | 2001 | Amendment, evntid 1570 | EU participation, ministerial, Bundesrat, and judicial-governance rules | S1, S2, S3, S20 |
| RC-AUT-40 | 2003 | Amendment, evntid 1571 | Electoral rules and substantive VfGH/review changes; PartG reporting rules also screened | S1, S2, S3, S21 |
| RC-AUT-41 | 2005 | Amendment, evntid 3723 | General Bundesrat chair-selection rule | S1, S2, S3, S21 |
| RC-AUT-42 | 2007 | Amendment, evntid 3729 | Presidential representation; voting age 16, candidacy 18, and five-year Nationalrat term | S1, S2, S3, S22 |
| RC-AUT-43 | 2008 | Amendment, evntid 3736 | National budget checks, treaty consent, and asylum-court review | S1, S2, S3, S22 |
| RC-AUT-44 | 2009 | Amendment, evntid 3750 | Nationalrat sessions and parliamentary/Rechnungshof checking | S1, S2, S3, S22 |
| RC-AUT-45 | 2010 | Amendment, evntid 3751 | Lisbon parliamentary participation and Rechnungshof/court checking; national electoral-access changes | S1, S2, S3, S23 |
| RC-AUT-46 | 2011 | Amendment, evntid 4115 | National electoral-access and candidate/administration changes | S1, S2, S3, S23 |
| RC-AUT-47 | 2012 | Amendment, evntid 4116 | OPCAT ombudsman checking, European Citizens' Initiative, administrative-court replacement, ESM checks, and replacement party finance | S1, S2, S3, S24, S25 |
| RC-AUT-48 | 2013 | Amendment, evntid 4117 | Party application for norm review and related VfGH standing | S1, S2, S3, S25 |
| RC-AUT-49 | 2014 | Amendment, evntid 10024 | Parliamentary immunity, judicial procedure, and a new statutory classified-information regime for Nationalrat/Bundesrat | S1, S2, S3, S25 |
| RC-AUT-50 | 2016 | Amendment, evntid 10025 | National mandate eligibility/loss and replacement electoral framework | S1, S2, S3, S26 |
| RC-AUT-51 | 2019 | Amendment excluded; statutes accepted | General party-finance transparency and continuing club-finance rules | S1, S2, S3, S26 |

All other years have `regime_change = 0`.

## 3. Complete CCP-event disposition

| CCP year and event | Disposition and actual legal reason |
|---|---|
| 1945 reinstated, evntid 56 | **Accepted — RC-AUT-01:** national restoration, party prohibition, and electoral/legislative authority |
| 1946 amendment, evntid 1959 | **Accepted — RC-AUT-02:** constitutional/administrative adjudication; BGBl. 6/1946 on Volksgericht procedure is not needed |
| 1948 amendment, evntid 1960 | **Accepted — RC-AUT-04:** national Rechnungskontrolle; fiscal and labor-competence acts excluded |
| 1954 amendment, evntid 1961 | **Excluded:** territorial/local-election changes and health/administrative competence; BGBl. 8/1955 also falls outside the 1954 formal year and does not qualify |
| 1955 amendment, evntid 57 | **Accepted — RC-AUT-08:** binding extraordinary-session right; State Treaty, neutrality, civil-service, and criminal-procedure changes excluded |
| 1956 amendment, evntid 1962 | **Excluded:** temporary VfGH age-limit suspension is transitional, not a new general permanent rule; citizenship and denazification-property changes do not supply another event |
| 1958 amendment, evntid 1963 | **Accepted — RC-AUT-09:** VfGH jurisdiction; BGBl. 271/1958 health competence and ECHR rights are excluded |
| 1959 amendment, evntid 1964 | **Accepted — RC-AUT-10:** Federal President/administration/audit; Landtag seat numbers alone are excluded |
| 1960 amendment, evntid 1965 | **Excluded:** education, health, municipal, and administrative competence only |
| 1961 amendment, evntid 1966 | **Accepted — RC-AUT-11:** national budget/audit and parliamentary checking |
| 1962 amendment, evntid 1967 | **Excluded:** special administrative-court organization and school/municipal competence, without a national political check |
| 1963 amendment, evntid 1968 | **CCP amendment excluded:** time-limited provisional budget exception. **RC-AUT-12 accepted separately** through first club financing |
| 1964 amendment, evntid 58 | **Accepted — RC-AUT-13:** Nationalrat treaty consent and treaty review; later transitional and Landtag-publication provisions excluded |
| 1968 amendment, evntid 1969 | **Accepted — RC-AUT-14:** national voting age; exceptional-court and capital-punishment provisions not needed |
| 1969 amendment, evntid 1970 | **Excluded:** limited session/promulgation wording and foreign-property competence; no substantive new access or authority |
| 1972 amendment, evntid 1971 | **CCP amendment excluded:** treaty-publication mechanics. **RC-AUT-17 accepted separately** through Volksabstimmungsgesetz |
| 1973 amendment, evntid 1972 | **CCP amendment excluded:** session/promulgation mechanics only. **RC-AUT-18 accepted separately** through Volksbegehrengesetz |
| 1974 amendment, evntid 1289 | **Accepted — RC-AUT-19:** national institutional authority; urban-renewal and broadcasting provisions not needed |
| 1975 amendment, evntid 1973 | **Accepted — RC-AUT-20:** judicial review, parliamentary checking, and direct party finance; school and defense-only components not needed |
| 1977 amendment, evntid 1974 | **Accepted — RC-AUT-21:** succession and ombudsman checks; salary/pension provisions excluded |
| 1979 amendment, evntid 1975 | **Accepted — RC-AUT-22:** national electoral/officer rules |
| 1981 amendment, evntid 1290 | **Accepted — RC-AUT-23:** ombudsman, review, and budget/checking authority |
| 1982 amendment, evntid 1976 | **Accepted — RC-AUT-24:** session/presidential and replacement club-finance rules |
| 1983 amendment, evntid 1977 | **Excluded:** education, routine jurisdiction, and Federal President pension/salary provisions |
| 1984 amendment, evntid 1978 | **Accepted — RC-AUT-25:** national parliamentary/review and PubFG financing |
| 1986 amendment, evntid 1979 | **Accepted — RC-AUT-27:** national budget/checking framework |
| 1987 amendment, evntid 1980 | **Excluded:** official pensions and housing/nationalization administration |
| 1988 amendment, evntid 1291 | **Accepted — RC-AUT-28:** independent administrative review and VfGH checks; personal-liberty provisions alone would not qualify |
| 1990 amendment, evntid 1981 | **CCP amendment excluded:** education/administrative competence and pensions. **RC-AUT-30 accepted separately** through overseas national voting |
| 1991 amendment, evntid 1982 | **Accepted — RC-AUT-31:** independent administrative review; school provisions excluded |
| 1992 amendment, evntid 1983 | **Accepted — RC-AUT-32:** national selection, no-confidence, and NRWO preference rules |
| 1993 amendment, evntid 1984 | **Accepted — RC-AUT-33:** sessions, treaty/audit, and VfGH authority; finance-market and EFTA provisions excluded |
| 1994 amendment, evntid 1985 | **Accepted — RC-AUT-34:** EU checks and judicial/parliamentary rules |
| 1996 amendment, evntid 1293 | **Accepted — RC-AUT-35:** sessions, EU, treaty, and European electoral rules |
| 1997 amendment, evntid 1294 | **Accepted — RC-AUT-36:** succession, asylum adjudication, and budget checks; pay limits excluded |
| 1998 amendment, evntid 1295 | **Accepted — RC-AUT-37:** EU parliamentary participation; language/military and municipal-association provisions excluded |
| 1999 amendment, evntid 1296 | **Accepted — RC-AUT-38:** officer, defense, session, audit, and review rules; atom prohibition excluded |
| 2000 amendment, evntid 59 | **Excluded:** official-language and Umweltsenat organization; PartG amount revision creates no new general mechanism |
| 2001 amendment, evntid 1570 | **Accepted — RC-AUT-39:** EU, ministerial, Bundesrat, and judicial rules; PartG Euro/amount revision adds no separate structural dimension |
| 2002 amendment, evntid 60 | **Excluded:** procurement administration and fiscal stability rules; Vereinsgesetz's general civil association rules do not independently change national party competition |
| 2003 amendment, evntid 1571 | **Accepted — RC-AUT-40:** electoral and VfGH/review content, beyond textual modernization |
| 2004 amendment, evntid 61 | **Excluded:** animal welfare and environmental-review administration |
| 2005 amendment, evntid 3723 | **Accepted — RC-AUT-41:** general Bundesrat chair-selection rule; school, language, asylum, and civil-service provisions excluded |
| 2007 amendment, evntid 3729 | **Accepted — RC-AUT-42:** presidential representation and national electoral/tenure rules |
| 2008 amendment, evntid 3736 | **Accepted — RC-AUT-43:** budget, treaty, and asylum-court checking; cleanup-only provisions not needed |
| 2009 amendment, evntid 3750 | **Accepted — RC-AUT-44:** parliamentary sessions and audit; one-off EP mandate arithmetic excluded |
| 2010 amendment, evntid 3751 | **Accepted — RC-AUT-45:** Lisbon checks and Rechnungshof/courts; media, salary, and ECHR-protocol provisions excluded |
| 2011 amendment, evntid 4115 | **Accepted — RC-AUT-46:** national electoral access; municipal, care, children, and media-subsidy provisions excluded |
| 2012 amendment, evntid 4116 | **Accepted — RC-AUT-47:** ombudsman, EBI, administrative courts, ESM, and party finance; security administration excluded |
| 2013 amendment, evntid 4117 | **Accepted — RC-AUT-48:** new party application for norm review effective 2015; school administration excluded |
| 2014 amendment, evntid 10024 | **Accepted — RC-AUT-49:** parliamentary immunity and statutory information/checking regime |
| 2016 amendment, evntid 10025 | **Accepted — RC-AUT-50:** national mandate and electoral framework; compulsory-education provisions excluded |
| 2017 amendment, evntid 10147 | **Excluded:** education administration and judicial-procedure adjustments, without a new national political rule |
| 2018 amendment, evntid 10171 | **Excluded:** administrative-court/data-protection complaint procedure and routine administration |
| 2019 amendment, evntid 10214 | **CCP amendments excluded:** federal–Land competence and parliamentary-staff discipline. **RC-AUT-51 accepted separately** through party-finance amendments |

## 4. Additional non-CCP candidates and rejected formal acts

- **1947 Nationalsozialistengesetz accepted** because its general disabilities
  directly govern national electoral and office access. The 1953
  Spätheimkehrer rules were screened in RC-AUT-07; the 1956 property/citizenship
  changes and 1957 NS-Amnestie were rejected because they principally terminate
  criminal, property, citizenship, and employment consequences and do not create
  a new general national political rule.
- **1949 NRWO accepted** for candidate selection. The 1951 Federal President
  statute and 1953 VfGG were independently identified in CCP non-event years.
- **1963 club finance accepted.** Its first appropriation and recurring operation
  distinguish it from a one-off grant.
- **1970 NRWO, 1971 Federal President statute, 1972 referendum, and 1973 popular
  initiative accepted** despite their CCP non-events or non-qualifying amendment.
- **1975 PartG and 1984 PubFG accepted formally.** Their beneficiaries and
  recurring activities differ: direct party operations and party-affiliated civic
  education, respectively.
- **1982 and 1985 replacement club-finance acts accepted formally.** They create
  general recurring parliamentary-party mechanisms. Their replacement of an
  existing relationship is not reused as a fresh structural dimension (c).
- **1990 overseas voting accepted.** The CCP amendment itself remains excluded.
- **1991, 1996, 2000, 2001, and 2003 party-finance amendments screened.**
  Amount/Euro revisions and reporting changes alone do not create a structural
  dimension. The 2000 amendment creates no new general mechanism, leaving that
  year at zero. The 1991 and 2003 years qualify through other acts.
- **1996 Europawahlordnung and Europa-Wählerevidenzgesetz accepted** as general
  national rules selecting Austria's European Parliament members and managing
  eligibility. They do not automatically supply an independent structural
  dimension or a new episode.
- **2002 Vereinsgesetz rejected** as general civil association law; no
  independent national party-registration or competition change was established.
- **2015 Wahlrechtsänderungsgesetz rejected** as polling-place/registry
  administration without a new substantive selection or eligibility rule.
- **2017–2018 rejected:** education administration, administrative/data-protection
  procedure, and technical electoral/data maintenance. The operative 2017
  mandate changes were enacted in 2016 and are already RC-AUT-50.
- **Emergency statutes screened:** the 1975 comprehensive-defense, 1991 security,
  1999 defense, 2001 armed-forces, and later security acts contain no separate
  general emergency/decree regime transferring national political authority.
  Their defense administration does not generate another event.

## 5. Accepted structural episodes

### PS-AUT-01 — restored representation and constitutional adjudication, principal year 1946

- **Process/effective pair:** 1945–1946 (`1946-1945 = 1`).
- **Dimension (b), effective 1945:** StGBl. 198/1945 restored direct national
  selection and party competition, implemented in the November election and the
  Nationalrat/Bundesrat's first sitting on 19 December. This restored independent
  national representation after its authoritarian displacement. **Direction:**
  positive. **Sources:** S4.
- **Dimension (a), effective 1946:** StGBl. 4/1945 and BGBl. 211/1946 restored
  and adjusted the VfGH's authority; the VfGH's official history records actual
  resumption of work in 1946. **Direction:** positive checking. **Sources:** S4, S5.
- **Confidence:** high. The formal restoration and the actual first sitting/court
  resumption are distinct operative changes. The principal year is 1946, when
  the second dimension became effective.

### PS-AUT-02 — audit checking and voter-dependent candidate selection, principal year 1949

- **Process/effective pair:** 1948–1949 (`1949-1948 = 1`).
- **Dimension (a), effective 1948:** BGBl. 143/1948 recast the national
  Rechnungskontrolle and Rechnungshof's authority and independence, changing
  legislative audit capacity. **Direction:** positive checking. **Sources:** S3, S7.
- **Dimension (b), effective 1949:** BGBl. 129/1949 introduced the loosely bound
  list, allowing voters to affect which candidates entered the Nationalrat rather
  than merely allocating party seats. The official 1953 election booklet confirms
  its actual use. **Direction:** greater independence from party leadership.
  **Sources:** S7.
- **Confidence:** medium-high. The code rests on the candidate-choice rule, not on
  seat totals or the election's winners.

### PS-AUT-03 — parliamentary checking and permanent club integration, principal year 1963

- **Process/effective pair:** 1961–1963 (`1963-1961 = 2`).
- **Dimension (a), effective 1961:** BGBl. 155/1961 changed national budget/audit
  authority, and the 1961 rules introduced parliamentary question time.
  **Direction:** positive checking. **Sources:** S3, S9.
- **Dimension (c), effective 1963:** BGBl. 286/1963 created recurring public
  support for parliamentary parties' continuing work. The Rechnungshof records
  its introduction and actual operation, establishing durable parliamentary-party
  integration. **Direction:** mixed (greater opposition capacity alongside new
  party–state integration). **Sources:** S10.
- **Confidence:** medium-high. This was the first general club-finance mechanism;
  later replacements are not treated as new dimension-(c) episodes.

### PS-AUT-04 — expanded constitutional review and direct party finance, principal year 1975

- **Process/effective pair:** 1975–1975 (`0`).
- **Dimension (a), effective 1975:** BGBl. 302/1975 unified and expanded VfGH
  review, adding one-third parliamentary-minority challenges and individual
  applications, with actual use documented by the Court's institutional record.
  **Direction:** positive checking. **Sources:** S3, S5, S13.
- **Dimension (c), effective 1975:** BGBl. 404/1975 created rule-based recurring
  support for permanent party organizations and their ordinary activity, with an
  operative funding cycle. **Direction:** mixed multiparty integration. **Sources:** S13.
- **Confidence:** high. Direct party operations are independently different from
  the judicial-checking change.

### PS-AUT-05 — party civic-education integration and new budget checks, principal year 1987

- **Process interval/effective pair:** PubFG enacted 1984; effective dimensions
  1985–1987 (`1987-1985 = 2`).
- **Dimension (c), effective 1985:** PubFG began on 1 January 1985 and supported
  continuing party-affiliated civic-education organizations through recurring
  grants. The 1985 federal budget contains the corresponding appropriation.
  **Direction:** mixed organizational integration. **Sources:** S16.
- **Dimension (a), effective 1987:** BGBl. 212/1986 and BGBl. 213/1986 recast the
  national budget and legislative-audit framework, effective 1 January 1987 and
  applied in the 1987 budget cycle. **Direction:** positive checking. **Sources:** S17.
- **Confidence:** medium-high. The 1985 appropriation establishes operation, and
  the effective pair exactly satisfies the two-year difference. Robustness: if
  one focused only on preparation of the 1987 budget in 1986, the alternative
  endpoint is 1986; the retained principal year is the legal effective year 1987.

### PS-AUT-06 — independent administrative review and preference voting, principal year 1993

- **Process/effective pair:** 1991–1993 (`1993-1991 = 2`).
- **Dimension (a), effective 1991:** the independent administrative senates began
  exercising the review role created by the 1988 framework and could seek norm
  review. **Direction:** positive checking. **Sources:** S5, S18, S19.
- **Dimension (b), effective 1 May 1993:** NRWO 1992's regional lists and
  preference voting changed representatives' dependence on party leadership,
  with actual preference results in 1994. **Direction:** greater candidate-choice
  independence. **Sources:** S19.
- **Confidence:** medium-high. The 1994 election corroborates implementation but
  does not move the effective year. The 1994 EU-checking amendment is a later
  change in the same dimension (a), not another episode.

### PS-AUT-07 — replacement party integration and administrative-court transformation, principal year 2014

- **Process/effective pair:** 2012–2014 (`2014-2012 = 2`).
- **Dimension (c), effective 2012:** PartG and PartFörG replaced the national
  financing regime: recurring support for permanent ordinary activity plus new
  rule-based support for qualifying non-parliamentary parties and European
  election activity. The BKA records annual applications and payments and the
  accompanying audit/transparency machinery. **Direction:** mixed multiparty
  integration and accountability. **Sources:** S16, S24.
- **Dimension (a), effective 1 January 2014:** BGBl. I 51/2012 abolished the
  administrative appeal tier and independent senates and established operative
  first-instance administrative courts with VwGH/VfGH review. **Direction:**
  positive judicial checking. **Sources:** S5, S25.
- **Confidence:** high. The 2015 party application for norm review is another
  change in (a), not a new episode; pairing it with 2012 would fail the window
  because `2015-2012 = 3`.

## 6. Rejected structural windows

- **1947–1949 denazification restrictions:** the 1947 disabilities are genuine
  access restrictions and are recorded formally. They were not used to create a
  separate episode in addition to PS-AUT-02; doing so would subdivide the same
  postwar representation/checking transformation. There is no second independent
  party–state change in that window.
- **1953–1958 amnesties and judicial changes:** no new dimension (b) was
  established. Passive national electoral disabilities had already expired, and
  the remaining criminal, property, citizenship, and employment consequences do
  not independently transform representation. VfGG operation and the 1958 review
  expansion are both only (a).
- **1964 treaty review:** this is another (a) change and is not paired a second
  time with persistence of the 1963 club mechanism. PS-AUT-03 already consummates
  the operative pair in 1963.
- **1970–1971 electoral replacement:** NRWO 1971 retained the loosely bound
  list. Its nine provincial constituencies and seat/mandate arithmetic do not
  prove changed independence of representation. The 1970 enterprise-audit reform
  supplies only (a), so no episode.
- **1977 ombudsman and later review expansions:** repeated strengthening of
  checking remains (a); routine use of existing checks cannot supply (d).
- **1981–1982 club-finance replacement:** recurring support was already durable;
  replacement/amount changes do not establish a new party–state relationship.
  Ombudsman and session changes are only (a).
- **1988–1990 independent review and overseas voting:** the franchise expansion
  changes access, but does not by itself change independence of representation.
  The administrative-review change is only (a).
- **1994–1996 EU participation and European elections:** EU parliamentary checks
  are another (a) change. Direct European elections corroborate representation,
  but after PS-AUT-06 they do not justify a rolling episode. No new independent
  dimension is demonstrated.
- **2000–2002 Umweltsenat, procurement, and party amendments:** administrative
  adjudication and amount/Euro changes do not create two dimensions. Civil
  association rules and candidate reimbursement do not establish durable (c).
- **2007–2010 voting-age, electoral, Lisbon, and budget changes:** voting age 16
  and candidacy 18 change access but not independence of representation.
  Asylum-court, parliamentary, and EU/budget checks are all (a).
- **2012–2015 norm review:** the 2013 party application became effective in
  2015. It remains (a), and its distance from the 2012 party-finance change is
  three years, so it cannot replace PS-AUT-07's 2014 pair or create another
  episode.

## 7. Annual-file construction and interpretation

The AUT rows in `data_clean/regime_structural.csv` contain exactly the six columns
`iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`,
75 ordered rows from 1945 through 2019, and one `AUT` identifier throughout.
Formal IDs RC-AUT-01 through RC-AUT-51 appear only in their corresponding
positive years. Structural IDs PS-AUT-01 through PS-AUT-07 appear only in the
principal years listed above; IDs are empty on corresponding zeros. A formal one
marks a new qualifying national rule, while a structural one marks the effective
year of the second different dimension, not necessarily the enactment year.

Counts and IDs link to this note's sourced ledger and episodes.
