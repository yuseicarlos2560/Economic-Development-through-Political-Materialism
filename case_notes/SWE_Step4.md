# Sweden (SWE) Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** The annual rows are merged into `data_clean/regime_structural.csv`. CCP supplies candidates only. Inclusion rests on official legal texts, parliamentary instruments, and operative institutional evidence, not on CCP labels, economic outcomes, V-Dem, Polity, or CHISOLS. Elections, payments, first sessions, and institutional operation are used as implementation evidence, not as independent formal events.

## 1. Continuity and result

Sweden is one continuous country throughout 1945–2019. The starting legal baseline is the 1809 Instrument of Government (Regeringsformen, RF), the 1866 Riksdag Act (Riksdagsordningen, RO), the 1810 Act of Succession (Successionsordningen, SO), and the pre-1949 press-freedom order. The 1949 Freedom of the Press Act (Tryckfrihetsförordningen, TF), the 1974 RF and RO effective 1 January 1975, the 1991 Fundamental Law on Freedom of Expression (Yttrandefrihetsgrundlagen, YGL), and the 2014 RO amend or replace parts of that order without creating a new SWE panel country. Pre-1945 constitutional texts are baseline history, not panel events.

**Counts:** 75 annual rows; **41 RegimeChange years** and **6 StructuralChange episodes**. Formal IDs are RC-SWE-01 through RC-SWE-41. Structural IDs are PS-SWE-01 through PS-SWE-06.

- `regime_change = 1` in **1945, 1949, 1953, 1957, 1961, 1965, 1969, 1972, 1974, 1976, 1979, 1981, 1982, 1983, 1984, 1985, 1987, 1988, 1990, 1991, 1993, 1994, 1995, 1996, 1997, 1998, 2000, 2001, 2002, 2003, 2005, 2006, 2007, 2008, 2009, 2010, 2012, 2013, 2014, 2018, and 2019**.
- `structural_change = 1` only in **1966, 1971, 1975, 1995, 1998, and 2011**.
- All 75 chronology rows have `ccp_coverage = True`. CCP records **43 amendments and one new constitution**. Thirty-four CCP-event years are positive here, including event years accepted through separate statutes; 1958, 1971, 1975, 1977, 1978, 1986, 1989, 1992, 2011, and 2015 remain zero. Seven CCP non-event years qualify through official acts (1972, 2005, 2006, 2007, 2008, 2010, and 2013). The other **24 CCP non-event years remain zero**, giving 34 formal-zero years in total.
- The structural episodes pair: (i) the 1965 parliamentary Pay Delegation and recurring party support in 1966; (ii) the new electoral threshold used in 1970 and the first unicameral Riksdag in 1971; (iii) executive-lawmaking reallocation and parliamentary selection/control of the executive in 1975; (iv) operative EU checking and direct European representation in 1995; (v) the 1996 parliamentary checking reform and personal preference voting used in 1998; and (vi) judicial/checking reform and the lowered personal-vote threshold in 2011.

## 2. Named source register

S1 and S2 are the original raw CCP paths. S3 describes the non-event screen. S4 onward supply original legal texts, parliamentary decisions, and operative evidence. Official Riksdag texts are preferred; official institutional histories are used only for operation and do not replace the legal anchors.

- **S1 — Comparative Constitutions Project, Chronology v3, Sweden rows:** original raw file `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). COW code 380, 75 covered years.
- **S2 — Comparative Constitutions Project, Content v6, Sweden's 44 event rows:** original raw file `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`; [CCP downloads](https://comparativeconstitutionsproject.org/download-data/). All rows were checked. Early rows are sparse and most later rows are imputed to the 1998 event, so content fields are navigation aids only.
- **S3 — Non-event and continuity screen:** [Riksdag, constitutional development and the current four fundamental laws](https://www.riksdagen.se/sv/sa-fungerar-riksdagen/demokrati/sveriges-grundlagar-och-riksdagsordningen/); [Riksdag, historical proceedings and decisions](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/riksdagsbeslut-1949-1970/); [Riksdag, current Riksdag Act](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/riksdagsordning-2014801_sfs-2014-801/). The annual decisions, SFS amendment notes, and targeted electoral, party/finance, judicial/checking, emergency, and parliamentary records were screened for every year. CCP non-event status was not treated as proof of absence.
- **S4 — 1945:** [Riksdag, 1945 decisions](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/protokoll/riksdagsbeslutet-1965_e690beslut/html/); [Proposition 1944:246, judicial composition and related RF amendments](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-246_e530246/html/); [Riksdag, 1945 constitutional register](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/register/konstitutionsutskottets-register_e6p0ku/html/). The archive title mislabels the scanned volume as 1965; its text and decisions are dated 1945.
- **S5 — 1949:** [Riksdag, 1949 decisions, including the new TF and RF/RO amendments](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/riksdagsbeslut-1949-1970/riksdagsbeslutet-1949_eao1/html/); [current TF, SFS 1949:105](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/).
- **S6 — 1953:** [Riksdag, 1953 decisions](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/protokoll/riksdagsbeslutet-1953_ee91beslut/html/); [Proposition 1952:175, electoral constituencies and allocation](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-175_ed30175/html/).
- **S7 — 1957:** [Riksdag, 1957 decisions, including the Ombudsman instruction and RF amendments](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/riksdagsbeslut-1949-1970/riksdagsbeslutet-1957_eio1/html/); [Proposition 1957:76, courts and procedure in war and danger of war](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-76-ar-1957_ei3076/).
- **S8 — 1961:** [Riksdag, 1961 decisions](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/riksdagsbeslut-1949-1970/sveriges-riksdags-beslut_emo1/html/); [Proposition 1960:143, public-service citizenship, local-office rule, and speaker voting](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-maj-ts-proposition-nr-143-ar-1960_el30143/html/).
- **S9 — 1965 and 1966:** [Riksdag, 1965 decisions](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/protokoll/sveriges-riksdags-beslut_eq91beslut/html/); [Proposition 1964:140, Pay Delegation, emergency delegation, and other RF/RO reforms](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-ho-ur-196i_ep30140/html/); [Riksdag, Pay Delegation operation from 1965 and approval records](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/redogorelse/riksdagens-lonedelegations-verksamhet_er40rl%C3%B6nedel/html/); [Riksdag, party-support decision history, KU 1965:44 and BaU 1965:54](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/departementsserien/partipolitiska-lotterier_hcb43/html/); [Riksdag, party support first paid in 1966](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-med-forslag-till-lag-om_FV03126/html/).
- **S10 — 1969–1971 representation reform:** [Proposition 1968:27, unicameral Riksdag, direct election, four-percent threshold, and confidence rules](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-27-ar-1968_et3027/html/); [KU 1973:26, legislative history and 1971 operation](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/konstitutionsutskottets-betankande-med-anledning_fw01ku26/html/); [Riksdag, Constitution of Sweden, first unicameral election in 1970 and first session in 1971](https://www.riksdagen.se/globalassets/03.-dokument-och-lagar/bestall-och-ladda-ner/other-languages/grundlagar-2023-engelsk-web.pdf).
- **S11 — 1971 exclusion:** [Proposition 1970:116, TF amendment](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-116-ar-1970_ft30116/); S5's current TF and amendment notes.
- **S12 — 1972 party finance:** [Act 1972:625 on state support to political parties](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-1972625-om-statligt-stod-till-politiska_sfs-1972-625/); [Proposition 1972:126, including the 1965 decision and subsequent operation](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-med-forslag-till-lag-om_FV03126/html/).
- **S13 — 1974 replacement and 1975 operation:** [RF, SFS 1974:152](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [RO, SFS 1974:153](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); S10; [KU 1976/77:44, first use of the new government-formation rules in 1976](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/med-anledning-av-granskning-av-statsradens_g001ku44/html/).
- **S14 — 1976:** [RF amendment history, SFS 1976:870–871](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 1975/76:209](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-andring-i-regeringsformen_fz03209/html/); S5.
- **S15 — 1979:** [RF amendment history, SFS 1979:932–933](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 1978/79:195, judicial review and institutional rules](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-forslarkt-skydd-for-fri-och-rattigheter-m-m_g203195/html/); [SO, equal primogeniture, SFS 1979:935](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/successionsordning-18100926_sfs-1810-0926/).
- **S16 — 1982:** [RF amendment history, SFS 1982:937 and 1982:940](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 1981/82:52, checking provisions](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-andring-i-regeringsformen_g50352/html/).
- **S17 — 1983:** [RO amendment history, SFS 1983:474](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [KU 1985/86:30, implementation of the committee reform](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/om-riksdagens-arbetsformer-m-m_g901ku30/html/).
- **S18 — 1984:** [RO amendment history, SFS 1984:1031](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/).
- **S19 — 1985:** [RF amendment history, SFS 1985:862–866](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 1984/85:83](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-andring-i-regeringsformen-m-m_g40383/html/).
- **S20 — 1987:** [KU 1987/88:40, new public-hearing capacity and SFS 1987:208](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/med-anledning-av-granskning-av-statsradens_gb01ku40/html/); S17's RO.
- **S21 — 1988:** [RF amendment history, SFS 1988:1437–1444](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 1987/88:6, public organs in war and danger of war](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-de-offentliga-organens-verksamhet-vid-krig-eller-krigsfara_gb0306/html/).
- **S22 — 1990:** [Riksdag, SFS 1990:1506, transfer of JO-delegation functions to the Constitutional Committee](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/regeringens-skrivelse-19909115_ge0315/html/); [Svensk Juristtidning, 1991, account of the enacted transfer](https://svjt.se/svjt/1991/152); S17's RO.
- **S23 — 1991:** [RF amendment history, SFS 1991:1471 and 1991:1501–1503](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [YGL, SFS 1991:1469](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/yttrandefrihetsgrundlag-19911469_sfs-1991-1469/); [Proposition 1990/91:64](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/om-yttrandefrihetsgrundlag-m-m_ge0364/html/); [RO amendment history, SFS 1991:432](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/).
- **S24 — 1993:** [RO amendment history, SFS 1993:962](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [KU 1993/94:18, parliamentary-work reform](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/reformera-riksdagsarbetet_gh01ku18/).
- **S25 — 1994 and 1995:** [RF amendment history, SFS 1994:1375, 1468–1470, 1480–1483](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 1993/94:114, EU transfer and European elections](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/grundlagsandringar-infor-ett-svenskt-medlemskap-i_gh03114/html/); [Proposition 1993/94:115, four-year term and personal vote](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/valperiodens-langd-och-vissa-andra-grundlagsfragor_gh03115/html/); [RO amendment history, SFS 1994:1651](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [Riksdag, EU committee secretariat and operation from 1995](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/redogorelse/redogorelse-199596rfk1_gj04rfk1/html/); [European Parliament, Sweden's 17 September 1995 election](https://www.europarl.europa.eu/workingpapers/poli/w13/theme_en.htm).
- **S26 — 1995 party finance:** S12's Act 1972:625 and amendment history, including SFS 1995:345.
- **S27 — 1996:** [RO amendment history, SFS 1996:1060](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); S10's account of the 1996 weekly oral-question reform.
- **S28 — 1997 and 1998:** [Proposition 1996/97:70, replacement Election Act and personal preference voting](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/ny-vallag_gk0370/html/); [SOU 2007:68, first use of personal preference voting in 1998](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/statens-offentliga-utredningar/ett-decennium-med-personval-erfarenheter-och_gvb368/html/); [RO amendment history, SFS 1998:734](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/).
- **S29 — 1998 church/state and media:** [Proposition 1997/98:49, special lawmaking for religious communities](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/staten-och-trossamfunden-grundlagsfragor_gl0349/html/); [RF amendment history, SFS 1998:1700](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [TF amendment history, SFS 1998:1438](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/); [YGL amendment history, SFS 1998:1439](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/yttrandefrihetsgrundlag-19911469_sfs-1991-1469/).
- **S30 — 2000:** [RO amendment history, SFS 2000:1062](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/).
- **S31 — 2001:** [RO amendment history, SFS 2001:581](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [Government, budget-rule history and mandatory reporting](https://www.regeringen.se/contentassets/746a983af7b94420b525904515826738/nya-principer-for-utformning-av-statsbudgeten--konsekvenser-for-budgetlagen-kapitel-10-16-och-bilagor/).
- **S32 — 2002 and 2003:** [RF amendment history, SFS 2002:902–905](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 2001/02:72, EU checking and Lagråd](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/andringar-i-regeringsformen-samarbetet-i-eu-m-m_gp0372/html/); [Proposition 2001/02:73, audit independence](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/riksrevisionen-andringar-i-regeringsformen-prop_gp0373/); [Proposition 2001/02:190, Riksrevisionen](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/riksrevisionen_gp03190/html/); [KU 2002/03:12, institution established 1 July 2003](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/riksrevisionen_gq01ku12/); [RO amendment history, SFS 2003:180](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/).
- **S33 — 2005:** [Election Act 2005:837](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/val-lag-2005837_sfs-2005-837/); [Proposition 2004/05:163](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/ny-vallag_gs03163/html/).
- **S34 — 2006:** [RO amendment history, SFS 2006:885](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [KU 2005/06:21, Civil Committee and follow-up/evaluation reform](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/riksdagen-i-en-ny-tid_gt01ku21/html/).
- **S35 — 2007:** [RO amendment history, SFS 2007:343–344](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [KU 2006/07:4, parliamentary-work and EU reform](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/riksdagens-arbetsformer_gu01ku4/html/).
- **S36 — 2008:** [RO amendment history, SFS 2008:757](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [Finansutskottet, budget compilation under the revised framework](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/betankande/bet-200809-fiu10_gw01fiu10/html/).
- **S37 — 2009:** [RO amendment history, SFS 2009:176, 928 and 1332](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/).
- **S38 — 2010 and 2011:** [RF amendment history, SFS 2010:1408](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [RO amendment history, SFS 2010:1411](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [Proposition 2009/10:80, judicial/checking reform and lowered personal-vote threshold](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/en-reformerad-grundlag_gx0380/html/); [SOU 2012:94, threshold lowered from eight to five percent for the 2014 election](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/statens-offentliga-utredningar/proportionalitet-i-val-samt-forhandsanmalan-av_h0b394/html/); [Government, 2010/2011 key acts](https://www.regeringen.se/contentassets/2c170031724e40a5b1a16d07c2cfb5a1/viktigare-lagar-och-forordningar-infor-arsskiftet-20102011/).
- **S39 — 2012:** [RO amendment history, SFS 2012:468](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974153-om-beslutad-ny_sfs-1974-153/); [KU 2011/12:24, expenditure-area and budget reform](https://data.riksdagen.se/dokumentstatus/GZ01KU24.rix).
- **S40 — 2013:** S12's Act 1972:625 and amendment history, including SFS 2013:357; [Riksdag, Partibidragsnämnden rules and operation](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/framstallning-redogorelse/redogorelse-for-behandlingen-av-riksdagens_h104rs6/).
- **S41 — 2014:** [RF amendment history, SFS 2014:1385](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/kungorelse-1974152-om-beslutad-ny-regeringsform_sfs-1974-152/); [Proposition 2013/14:48, electoral composition and allocation](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/proportionell-fordelning-av-mandat-och_h10348/html/); [RO 2014:801](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/riksdagsordning-2014801_sfs-2014-801/); [Act 2014:105 on transparency in party financing](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-2014105-om-insyn-i-finansiering-av-partier_sfs-2014-105/).
- **S42 — 2015:** S5's TF and amendment history, including SFS 2014:1360.
- **S43 — 2018:** [Act 2018:90 on transparency in party financing](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-201890-om-insyn-i-finansiering-av-partier_sfs-2018-90/); [TF amendment history, SFS 2018:1801](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/tryckfrihetsforordning-1949105_sfs-1949-105/); [YGL amendment history, SFS 2018:1802](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/yttrandefrihetsgrundlag-19911469_sfs-1991-1469/); S12's Act 1972:625 and amendment history, including SFS 2018:91.
- **S44 — 2019:** [RO amendment history, SFS 2019:26](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/riksdagsordning-2014801_sfs-2014-801/); [Riksdag, 2019 review and amendment rationale](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/utredning-fran-riksdagsforvaltningen/2019-ars-riksdagsoversyn_h8a5urf1/html/).
- **S45 — 1958 exclusion:** [Proposition 1958:32, tax-appeal thresholds and procedure](https://www.riksdagen.se/sv/dokument-och-lagar/dokument/proposition/kungl-majts-proposition-nr-32-ar-1958_ej3732/html/).

## 3. National-scope application and dating

RegimeChange requires a new general rule directly governing national political access or authority. Accepted components are national voting and eligibility, party finance and administration, selection and tenure of national officers, allocation of national executive/legislative/judicial authority, emergency powers, ombudsman and audit, and substantive parliamentary checking. Local government alone, general rights or policy alone, routine administration/procedure, technical electoral maintenance, individual appointments/successions, annual appropriations without a new general mechanism, and failed or still-pending proposals are excluded. A mixed act qualifies only through an independently qualifying national component.

Swedish constitutional amendment requires two identical parliamentary decisions with an intervening election. The first decision is pending, not a completed formal act. Formal coding therefore uses the year of the final decision and issue in SFS, not CCP's repeated first-decision years. The 1974 RF and RO are formal in 1974 and operative in 1975. The 1976, 1979, 1982, 1988, 1991, 1994, 1998, 2002, 2010, 2014, 2015, and 2018 SFS instruments control the corresponding clusters. Ordinary statutes and parliamentary instruments use formal promulgation/adoption year, with implementation retained separately for structural pairing.

RegimeChange does not measure democracy. Voting-age or franchise expansion alone is not structural dimension (b). Seat totals and apportionment are arithmetic. Candidate preference and threshold rules qualify only when they change representative independence or access to national mandates. Party disclosure is not durable public financing. Succession rules qualify formally but are not a new capacity to control rulers under (d). StructuralChange requires two different effective dimensions with `end-start <= 2`, and persistence cannot manufacture another episode.

## 4. Accepted formal-event ledger

“Non-event” means CCP records no constitutional event; the listed official act independently qualifies. “Pending/date-corrected” means CCP's year records a first parliamentary decision or implementation year, while the formal SFS instrument belongs to the shown year or a separate official act qualifies in the CCP year. Multiple acts in one year collapse to one annual ID.

| ID | Year | CCP status | Qualifying act(s) and national content | Sources |
|---|---:|---|---|---|
| RC-SWE-01 | 1945 | Amendment, evntid 2962 | RF amendments recast Supreme Court composition, judicial governance, and wartime governmental authority; related public-office and emergency rules. | S1, S2, S4 |
| RC-SWE-02 | 1949 | Amendment, evntid 943 | New TF plus RF/RO changes to national public-office eligibility, parliamentary organization, succession, and institutional authority. TF's rights content alone is not needed. | S1, S2, S5 |
| RC-SWE-03 | 1953 | Amendment, evntid 944 | RF public-office eligibility and RO constituency, apportionment, selection, and mandate rules. | S1, S2, S6 |
| RC-SWE-04 | 1957 | Amendment, evntid 2963 | Replacement Ombudsman instruction and RF/RO public-official, emergency, and parliamentary authority. | S1, S2, S7 |
| RC-SWE-05 | 1961 | Amendment, evntid 2965 | RF §28 relaxes citizenship eligibility for technical and medical public offices; RO §51 removes the speaker's voting exclusion. | S1, S2, S8 |
| RC-SWE-06 | 1965 | Amendment, evntid 945 | RF/RO reforms create the Pay Delegation and war delegation, alter public-service and emergency authority, and change head-of-state age and parliamentary checking. | S1, S2, S9 |
| RC-SWE-07 | 1969 | Amendment, evntid 2966 | The representation package replaces the bicameral Riksdag with 350 directly elected members, establishes a four-percent national threshold, and codifies confidence and early-election rules. | S1, S2, S10 |
| RC-SWE-08 | 1972 | Non-event | Act 1972:625 creates a general statutory system of recurring party and secretariat support for continuing political parties. | S1, S12 |
| RC-SWE-09 | 1974 | New, evntid 946 | New RF and RO replace the constitutional order, national electoral/selection rules, executive lawmaking, government formation, emergency authority, and parliamentary checking. | S1, S2, S13 |
| RC-SWE-10 | 1976 | Amendment, evntid 2968 | RF SFS 1976:870–871 revises government accountability, public administration, courts, and emergency/checking authority; the TF package replaces public-document rules. Rights alone are not needed. | S1, S2, S14 |
| RC-SWE-11 | 1979 | Amendment, evntid 1729 | RF SFS 1979:932–933 adds express judicial review and referendum/checking rules; RF/SO SFS 1979:932/935 establishes equal primogeniture and general succession. | S1, S2, S15 |
| RC-SWE-12 | 1981 | Amendment excluded/pending; separate statute accepted | RO SFS 1981:1097 strengthens appropriation-cost calculation and reporting requirements supporting parliamentary budget checking. CCP's pending RF/TF proposals complete in 1982. | S1, S2, S31 |
| RC-SWE-13 | 1982 | Amendment, evntid 2969 | RF SFS 1982:940 changes control/oversight provisions; TF SFS 1982:938–939 changes public-document and automated-data access. | S1, S2, S16 |
| RC-SWE-14 | 1983 | Amendment, evntid 3319 | RO SFS 1983:474 replaces substantive committee organization and related checking rules. | S1, S2, S17 |
| RC-SWE-15 | 1984 | Amendment excluded/pending; separate statute accepted | RO SFS 1984:1031 changes committee chamber and reporting arrangements supporting parliamentary scrutiny. | S1, S2, S18 |
| RC-SWE-16 | 1985 | Amendment, evntid 2970 | RF SFS 1985:862–866 changes Riksbank, international, emergency, and control authority. | S1, S2, S19 |
| RC-SWE-17 | 1987 | Amendment excluded/pending; separate statute accepted | RO SFS 1987:208 authorizes committees to hold public hearings, creating a new recurring parliamentary checking channel. | S1, S2, S20 |
| RC-SWE-18 | 1988 | Amendment, evntid 2971 | RF SFS 1988:1437–1444 changes emergency authority, judicial tenure, central-bank status, and public checking. | S1, S2, S21 |
| RC-SWE-19 | 1990 | Amendment excluded/pending; separate statute accepted | RO SFS 1990:1506 abolishes the JO delegation and reallocates its functions to the Constitutional Committee, changing control of the national Ombudsman. | S1, S2, S22 |
| RC-SWE-20 | 1991 | Amendment, evntid 2972 | New YGL and RF changes alter lawmaking and judicial authority; RO SFS 1991:432 institutionalizes a recurring ministerial question time. | S1, S2, S23 |
| RC-SWE-21 | 1993 | Amendment excluded/pending; separate statute accepted | RO SFS 1993:962 creates EEA/EU-related committee scrutiny and substitutes the previous speaker conference in that field. | S1, S2, S24 |
| RC-SWE-22 | 1994 | Amendment, evntid 2973 | RF changes authorize EU decision transfer and European elections, extend terms to four years, introduce personal preference voting, and lower the head-of-state age; RO creates the EU committee. | S1, S2, S25 |
| RC-SWE-23 | 1995 | Amendment excluded/pending; separate statute accepted | Act 1972:625 as amended by SFS 1995:345 changes recurring party-support calculation and phase-out rules for continuing organizations. | S1, S2, S26 |
| RC-SWE-24 | 1996 | Amendment excluded/pending; separate statute accepted | RO SFS 1996:1060 replaces the budget framework and establishes weekly oral questions and written answers, a new recurring checking arrangement. | S1, S2, S27 |
| RC-SWE-25 | 1997 | Amendment excluded/pending; separate statute accepted | The replacement Election Act introduces personal preference voting and revises national nomination, selection, and electoral review. | S1, S2, S28 |
| RC-SWE-26 | 1998 | Amendment, evntid 948 | RF SFS 1998:1700 creates special lawmaking for religious communities and changes church/state authority; RO SFS 1998:734 replaces parliamentary committee, questioning, and checking rules. TF/YGL rights content alone is not needed. | S1, S2, S28, S29 |
| RC-SWE-27 | 2000 | Amendment excluded/pending; separate statute accepted | RO SFS 2000:1062 changes committee responsibilities and the budget framework. | S1, S2, S30 |
| RC-SWE-28 | 2001 | Amendment excluded/pending; separate statute accepted | RO SFS 2001:581 changes mandatory government budget reporting and supports parliamentary budget scrutiny. | S1, S2, S31 |
| RC-SWE-29 | 2002 | Amendment, evntid 2974 | RF SFS 2002:902–904 changes EU decision/checking and Lagråd; Riksrevisionen receives constitutional independence and a unified statutory audit mandate. | S1, S2, S32 |
| RC-SWE-30 | 2003 | Amendment, evntid 2975 | RO SFS 2003:180 comprehensively replaces parliamentary session, committee, question, election, and checking rules. | S1, S2, S32 |
| RC-SWE-31 | 2005 | Non-event | Election Act 2005:837 replaces the general national electoral framework, including access, nomination, selection, administration, and review. | S1, S33 |
| RC-SWE-32 | 2006 | Non-event | RO SFS 2006:885 creates the Civil Committee and recasts committee follow-up/evaluation responsibilities. | S1, S34 |
| RC-SWE-33 | 2007 | Non-event | RO SFS 2007:343–344 expands committee and EU-scrutiny arrangements. | S1, S35 |
| RC-SWE-34 | 2008 | Non-event | RO SFS 2008:757 replaces the parliamentary budget framework applicable from the 2009 budget. | S1, S36 |
| RC-SWE-35 | 2009 | Amendment excluded/pending; separate statute accepted | RO SFS 2009:928 replaces budget rules applicable from 2010; SFS 2009:1332 changes EU-committee confidentiality and reporting. | S1, S2, S37 |
| RC-SWE-36 | 2010 | Non-event | RF SFS 2010:1408 strengthens judicial independence, Constitutional Committee access, and legal review; RO changes parliamentary sessions; the Election Act lowers the personal-vote threshold from eight to five percent. | S1, S38 |
| RC-SWE-37 | 2012 | Amendment, evntid 4016 | RO SFS 2012:468 replaces the expenditure-area and budget process applicable from 2013. | S1, S2, S39 |
| RC-SWE-38 | 2013 | Non-event | SFS 2013:357 transfers recurring party-support decisions to Partibidragsnämnden and makes its decisions non-appealable. | S1, S40 |
| RC-SWE-39 | 2014 | Amendment, evntid 10029 | RF SFS 2014:1385 fixes Riksdag composition and changes constituency/allocation rules; RO 2014:801 replaces parliamentary checking; Act 2014:105 creates general party-income transparency. | S1, S2, S41 |
| RC-SWE-40 | 2018 | Amendment excluded; separate statute accepted | Act 2018:90 creates a general public reporting regime for party income and anonymous donations; SFS 2018:91 changes recurring party-support application/payment arrangements. CCP's TF/YGL media rewrite alone is not needed. | S1, S2, S43 |
| RC-SWE-41 | 2019 | Amendment, evntid 10262 | RO SFS 2019:26 lets the Riksdag itself determine the opening of its session, reallocating the head of state's former opening role. | S1, S2, S44 |

All other years have `regime_change = 0`.

## 5. Complete CCP-event disposition

| CCP year/event | Disposition |
|---|---|
| 1945 amendment, evntid 2962 | **Accepted — RC-SWE-01:** judicial governance and wartime national authority verified in the 1944 proposal and 1945 decision. |
| 1949 amendment, evntid 943 | **Accepted — RC-SWE-02:** new TF plus national RF/RO content. |
| 1953 amendment, evntid 944 | **Accepted — RC-SWE-03:** public-office and electoral selection rules. |
| 1957 amendment, evntid 2963 | **Accepted — RC-SWE-04:** Ombudsman, emergency, and public-official rules. |
| 1958 amendment, evntid 2964 | **Excluded:** RF §22 mom. 2 supports tax-appeal thresholds and procedure, not a new general political access or authority rule. The separate priest-eligibility act is not a national political selection rule. |
| 1961 amendment, evntid 2965 | **Accepted — RC-SWE-05:** public-office eligibility and speaker voting. |
| 1965 amendment, evntid 945 | **Accepted — RC-SWE-06:** Pay Delegation, emergency delegation, and national authority. |
| 1969 amendment, evntid 2966 | **Accepted — RC-SWE-07:** unicameral selection, threshold, and confidence rules. |
| 1971 amendment, evntid 2967 | **Excluded:** TF SFS 1971:27–30 concern press offenses, jury/procedure, discrimination, and foreign publications; no independent general national political access or checking allocation is established. No separate qualifying act was verified. |
| 1972 non-event | **Accepted through separate Act 1972:625 — RC-SWE-08.** |
| 1974 new, evntid 946 | **Accepted — RC-SWE-09:** replacement RF/RO. |
| 1975 amendment, evntid 3315 | **Pending/date-corrected to 1976:** first decision on the rights/TF package; completed SFS 1976:870–871 and 1976:954–955 control RC-SWE-10. |
| 1976 amendment, evntid 2968 | **Accepted — RC-SWE-10:** completed RF/TF instruments. |
| 1977 amendment, evntid 3316 | **Excluded:** RO SFS 1977:90 changes reporting/motion procedure without a demonstrated new checking capacity; the pending TF change completes in 1979. |
| 1978 amendment, evntid 3317 | **Pending/date-corrected to 1979:** first decision on RF/TF reforms; completed 1979 instruments control RC-SWE-11. |
| 1979 amendment, evntid 1729 | **Accepted — RC-SWE-11:** judicial review, succession, and institutional rules. |
| 1980 non-event | **Zero:** no qualifying new general act established; referendum implementation and amount/administrative revisions are not separate events. |
| 1981 amendment, evntid 3318 | **Pending RF/TF proposals complete in 1982; separate RO SFS 1981:1097 accepted — RC-SWE-12.** |
| 1982 amendment, evntid 2969 | **Accepted — RC-SWE-13:** RF/TF control and public-access changes. |
| 1983 amendment, evntid 3319 | **Accepted — RC-SWE-14:** substantive committee reform. |
| 1984 amendment, evntid 3320 | **Pending RF proposals complete in 1985; separate RO SFS 1984:1031 accepted — RC-SWE-15.** |
| 1985 amendment, evntid 2970 | **Accepted — RC-SWE-16:** RF authority changes. |
| 1986 amendment, evntid 3321 | **Excluded:** RO SFS 1986:261 concerns internal election arrangements, not a demonstrated new checking capacity; pending RF/TF changes complete in 1988. |
| 1987 amendment, evntid 3322 | **Pending RF/TF proposals complete in 1988; separate RO SFS 1987:208 accepted — RC-SWE-17.** |
| 1988 amendment, evntid 2971 | **Accepted — RC-SWE-18:** emergency, judicial, central-bank, and checking changes. |
| 1989 amendment, evntid 3323 | **Excluded:** RO SFS 1989:186 is administrative-appeal machinery, not a demonstrated new national political check; pending RF/YGL changes complete in 1991. |
| 1990 amendment, evntid 3324 | **Pending RF/YGL proposals complete in 1991; separate RO SFS 1990:1506 accepted — RC-SWE-19.** |
| 1991 amendment, evntid 2972 | **Accepted — RC-SWE-20:** new YGL and RF/RO authority. |
| 1992 amendment, evntid 3325 | **Excluded:** RO SFS 1992:86 changes internal constitutional-business handling, not a demonstrated new political check; pending RF/RO changes complete in 1994. |
| 1993 amendment, evntid 3326 | **Pending RF/RO proposals complete in 1994; separate RO SFS 1993:962 accepted — RC-SWE-21.** |
| 1994 amendment, evntid 2973 | **Accepted — RC-SWE-22:** EU, term, personal-vote, head-of-state, and committee changes. |
| 1995 amendment, evntid 3327 | **Pending TF/YGL proposals complete in 1998; separate party-support SFS 1995:345 accepted — RC-SWE-23.** |
| 1996 amendment, evntid 3328 | **Pending TF/YGL proposals complete in 1998; separate RO SFS 1996:1060 accepted — RC-SWE-24.** |
| 1997 amendment, evntid 3329 | **Pending TF/YGL proposals complete in 1998; separate Election Act accepted — RC-SWE-25.** |
| 1998 amendment, evntid 948 | **Accepted — RC-SWE-26:** special lawmaking and RO changes; TF/YGL alone not required. |
| 1999 non-event | **Zero:** no qualifying new general act established. |
| 2000 amendment, evntid 3330 | **Pending RF/RO proposals complete in 2002; separate RO SFS 2000:1062 accepted — RC-SWE-27.** |
| 2001 amendment, evntid 3331 | **Pending RF/RO proposals complete in 2002; separate RO SFS 2001:581 accepted — RC-SWE-28.** |
| 2002 amendment, evntid 2974 | **Accepted — RC-SWE-29:** EU, Lagråd, and audit authority. |
| 2003 amendment, evntid 2975 | **Accepted — RC-SWE-30:** replacement RO. |
| 2004 non-event | **Zero:** party-support amounts and routine administrative changes do not create a new general political mechanism. |
| 2005 non-event | **Accepted through replacement Election Act — RC-SWE-31.** |
| 2006 non-event | **Accepted through RO SFS 2006:885 — RC-SWE-32.** |
| 2007 non-event | **Accepted through RO SFS 2007:343–344 — RC-SWE-33.** |
| 2008 non-event | **Accepted through RO SFS 2008:757 — RC-SWE-34.** |
| 2009 amendment, evntid 3796 | **Pending RF proposals complete in 2010; separate RO SFS 2009:928 and 1332 accepted — RC-SWE-35.** |
| 2010 non-event | **Accepted through completed RF/RO/electoral instruments — RC-SWE-36.** |
| 2011 amendment, evntid 4015 | **Date-corrected to 2010:** the implemented RF/RO changes were issued in 2010 and are collapsed into RC-SWE-36; RO SFS 2011:745 is routine administration. |
| 2012 amendment, evntid 4016 | **Accepted — RC-SWE-37:** replacement budget process. |
| 2013 non-event | **Accepted through party-support SFS 2013:357 — RC-SWE-38.** |
| 2014 amendment, evntid 10029 | **Accepted — RC-SWE-39:** electoral composition, RO, and party transparency. |
| 2015 amendment, evntid 10030 | **Excluded:** TF SFS 2014:1360 changes media freedom and related rules without a demonstrated direct national access or checking allocation. |
| 2016 non-event | **Zero:** administrative-appeal and routine measures do not qualify. |
| 2017 non-event | **Zero:** no qualifying new general act established. |
| 2018 amendment, evntid 10261 | **CCP media content excluded; separate party-transparency Act 2018:90 accepted — RC-SWE-40.** |
| 2019 amendment, evntid 10262 | **Accepted — RC-SWE-41:** RO reallocates session-opening authority. |

The **24 covered non-event years remaining zero** are 1946–1948, 1950–1952, 1954–1956, 1959–1960, 1962–1964, 1966–1968, 1970, 1973, 1980, 1999, 2004, 2016, and 2017. Seven other non-event years are positive through the instruments in the ledger. All 44 events and 31 non-events are therefore dispositioned.

## 6. Additional non-CCP candidates and rejected formal acts

| Act/window | Determination |
|---|---|
| 1945–1952 elections, government formation, royal/political succession | Operation of existing rules and individual succession, not new general law. |
| 1958 tax-appeal amendment and priest-eligibility act | Tax procedure and occupational eligibility, excluded as described in the CCP disposition. |
| 1965 initial party-support appropriation | Parliamentary instrument supporting recurring party work, collapsed with RC-SWE-06. Actual 1966 operation is structural evidence, not another annual formal event. |
| 1969 local party-support Act 1969:596 | Local-only financing, excluded from the national variable. |
| 1971 TF changes | Press offenses, jury/procedure, discrimination, and publications, not national access or checking. |
| 1974 party-support SFS 1974:563 | Recalculation and extra-election support rules, collapsed with the 1974 constitutional replacement rather than treated as a new structural party-finance transformation. |
| 1977 reporting/motion changes | Routine procedure, not a new checking capacity. |
| 1981 RO SFS 1981:287 | Question/reporting mechanics are not independently needed; SFS 1981:1097 supplies the qualifying budget-checking component. |
| 1986 RO SFS 1986:261 | Internal election arrangements, not a new general check. |
| 1989 administrative-appeal Act 1989:186 | Routine administrative procedure, not a new national political checking allocation. |
| 1992 RO SFS 1992:86 | Internal constitutional-business handling, not a demonstrated new checking capacity. |
| 1995 party-support amount revision | SFS 1995:345 qualifies through calculation and phase-out rules, but does not restart structural dimension (c). |
| 1999 administrative and electoral maintenance | No new general national rule established. |
| 2002 party-support SFS 2002:70 | A benefit reduction for parties below two percent changes a durable rule but is not a new structural party–state financing mechanism. |
| 2004 party-support SFS 2004:702 | Amount revision of an existing mechanism, excluded. |
| 2006 administrative-appeal and security amendments | Routine administration/security, not a demonstrated new political check. |
| 2011 RO SFS 2011:745 | Routine parliamentary administration, not a new general political rule. |
| 2014 RF electoral composition | Formal selection/composition qualifies; seat arithmetic is not structural dimension (b). |
| 2015 TF SFS 2014:1360 | Media freedom and related rules alone, excluded. |
| 2016 administrative-appeal amendments | Routine administration, not a new national political check. |
| 2018 TF/YGL media rewrite | Rights and media regulation alone, excluded as a direct RegimeChange basis; the separate party-transparency act qualifies. |
| Routine court judgments, ordinary elections, appointments, government formation, and individual succession throughout | Operate existing authority; they are used only as expressly identified operative evidence. |
| Failed or still-pending constitutional, electoral, and parliamentary proposals throughout | A first decision awaiting the post-election decision is not a completed formal act. Rejected proposals are also excluded. |

## 7. Accepted StructuralChange episodes

### PS-SWE-01 — process [1964,1966], principal year 1966

**Effective pair: (a) 1965 + (c) 1966. Confidence: medium. Direction: stronger parliamentary checking alongside durable multiparty integration into public finance.**

- **(a) Parliamentary approval/checking — anchor:** the 1964:140 package, completed in 1965, creates the Riksdag Pay Delegation to advise on and approve collective agreements on behalf of Parliament (S9).
- **Effective evidence:** the delegation began operating in 1965; the Riksdag's own 1966 activity record reports approval of agreements transferred to it and the new negotiating structure (S9). This was a new operative checking capacity rather than ordinary public administration.
- **(c) Permanent party–state finance — anchor:** KU 1965:44 and BaU 1965:54 establish recurring general party and secretariat support for continuing organizations (S9).
- **Effective evidence:** the official party-finance history records the general party and secretariat subsidy beginning in 1966, and Proposition 1972:126 documents the original decision and subsequent payments (S9). The beneficiaries were continuing organizations, support concerned recurring ordinary work, the arrangement endured, and payments actually occurred. The 1972 statute is later consolidation, not the start of the relationship.
- **Window:** `1966-1965 = 1`.

**Review alternatives:** using the 1965 decision rather than first payment would produce a 1965 endpoint, while requiring a general statute would move the legal anchor to 1972 and defeat this episode. The retained 1966 endpoint follows the documented initial appropriation and operation, as in the other Nordic appropriation-based codings. Confidence is medium because the first support was an appropriation rather than a general statute.

### PS-SWE-02 — process [1968,1971], principal year 1971

**Effective pair: (b) 1970 + (a) 1971. Confidence: medium-high. Direction: changed party access to national mandates followed by unicameral legislative reconstitution.**

- **(b) Exclusion threshold and representative selection — anchor:** Proposition 1968:27 requires four percent of the national vote for a party to participate in mandate allocation, with a twelve-percent constituency exception, and supplies the new direct proportional selection system (S10).
- **Effective evidence:** the new rule governed the September 1970 election of all 350 members. The threshold directly governed party access to national representative mandates and actually operated; seat totals and party shares are not the basis (S10).
- **(a) Legislature reconstituted — anchor:** the same representation package abolishes the bicameral Riksdag and establishes the unicameral chamber, direct election, and associated authority (S10).
- **Effective evidence:** the new unicameral Riksdag first sat in January 1971, as recorded in the Riksdag's constitutional history and the 1973 committee report (S10).
- **Window:** `1971-1970 = 1`.

The threshold and unicameral reconstitution are independent substantive effects of the representation package. The principal year is the second dimension, the first session in 1971.

### PS-SWE-03 — process [1973,1976], principal year 1975

**Effective pair: (a) 1975 + (d) 1975. Confidence: medium-high. Direction: executive-lawmaking reallocation alongside parliamentary selection and control of rulers.**

- **(a) Executive-legislative allocation — anchor:** the 1974 RF transfers governing and lawmaking authority from the monarch to the Government and Riksdag, while retaining a ceremonial head of state and new parliamentary/checking institutions (S13).
- **Effective evidence:** the new allocation commenced on **1 January 1975**, replacing the prior order's formal governing channels (S13).
- **(d) Capacity to control rulers — anchor:** the RF requires the Speaker to propose a Prime Minister for Riksdag's approval and permits a majority no-confidence vote, replacing royal discretion in government formation and continuity (S13).
- **Effective evidence:** the rule was self-executing in 1975; the Riksdag first used it in October 1976 when it approved Thorbjörn Fälldin, and the Constitutional Committee expressly records that the new rules were then applied for the first time (S13). This corroborates operation without changing the legal-capacity year.
- **Window:** `1975-1975 = 0`.

**Alternative endpoint 1976:** requiring first demonstrated government-formation use would move the second dimension to 1976, satisfying `1976-1975 = 1`. The retained principal year uses the self-executing 1975 rule and the 1976 vote as corroboration.

### PS-SWE-04 — process [1994,1995], principal year 1995

**Effective pair: (a) 1995 + (b) 1995. Confidence: medium-high. Direction: operative EU parliamentary checking and a new direct channel of European representation.**

- **(a) EU parliamentary checking — anchor:** RO SFS 1994:1651 creates the EU committee and consultation/checking arrangements, effective 1 January 1995 (S25).
- **Effective evidence:** the Riksdag established the committee's secretariat on that date, and its records show EU consultations and government reporting in 1995 (S25).
- **(b) Direct representative channel — anchor:** RF SFS 1994:1375 provides for European Parliament elections, and Act 1995:374 supplies the direct party/candidate and preference-selection rules (S25).
- **Effective evidence:** Swedish voters directly elected their European Parliament delegation on **17 September 1995**, as recorded by the European Parliament (S25). The code concerns the new direct representative relationship, not delegation size or party shares.
- **Window:** `1995-1995 = 0`.

**Review alternative:** if the European Parliament is not treated as an independent representative channel, dimension (b) and the episode fail. Personal preference voting is not used as a second dimension here because it belongs to the same representation dimension.

### PS-SWE-05 — process [1996,1998], principal year 1998

**Effective pair: (a) 1996 + (b) 1998. Confidence: medium-high. Direction: stronger recurring parliamentary checking and altered candidate dependence on party leadership.**

- **(a) Parliamentary checking — anchor:** RO SFS 1996:1060 replaces the budget framework and introduces weekly oral questions with direct ministerial answers and written answers, creating recurring checking channels (S27).
- **Effective evidence:** the Riksdag's constitutional history records introduction of the weekly question-and-answer session in 1996 (S27).
- **(b) Candidate choice and party dependence — anchor:** the 1997 Election Act lets voters cast a special personal vote; candidates exceeding the eight-percent threshold take precedence over the party's list order (S28).
- **Effective evidence:** the rule was used for the first time in the **1998** Riksdag election, as documented by SOU 2007:68 (S28). This changes representatives' dependence on party leadership, not seat totals or party shares.
- **Window:** `1998-1996 = 2`.

**Alternative endpoint 1997:** immediate legal commencement would support a 1997 endpoint. The retained principal year uses first demonstrated national-election application in 1998, while the legal rule itself supplies the dimension.

### PS-SWE-06 — process [2009,2014], principal year 2011

**Effective pair: (a) 2011 + (b) 2011. Confidence: medium-high. Direction: stronger judicial/parliamentary checking and altered candidate dependence on party leadership.**

- **(a) Judicial and parliamentary checking — anchor:** RF SFS 2010:1408 removes the manifestness threshold in legal review, emphasizes independent courts, expands the Constitutional Committee's document access, and revises government formation and emergency rules (S38).
- **Effective evidence:** these self-executing judicial and checking allocations commenced on **1 January 2011**, changing legal capacity immediately (S38).
- **(b) Candidate choice and party dependence — anchor:** the 2010 Election Act lowers the personal-vote threshold from eight to five percent, making personal preference a more accessible route to national mandates (S38).
- **Effective evidence:** the threshold was legally effective in 2011 and was applied in the 2014 election, as confirmed by SOU 2012:94 (S38). The rule alters representatives' dependence on party leadership, not seat arithmetic.
- **Window:** `2011-2011 = 0`.

**Review alternatives:** requiring first election use in 2014 would make `2014-2011 = 3`, so the episode would fail. The retained code uses legal effectiveness in 2011 with 2014 as corroboration. An alternative construction using the new dissolution/early-election limits as dimension (d) is also plausible, but the retained (a)+(b) pair avoids treating two descriptions of parliamentary reform as one another's proof.

## 8. Rejected structural windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1945–1964 | Judicial, public-office, emergency, Ombudsman, franchise, and parliamentary changes | Predominantly dimension (a). Franchise/access alone is not (b), succession is not (d), and no permanent party–state relationship is demonstrated. |
| 1965–1968 | Pay Delegation, 1966 party subsidies, representation preparations | PS-SWE-01 uses (a) 1965 + (c) 1966. Later checking changes are same-dimension strengthening and do not create rolling episodes. |
| 1969–1972 | Threshold, unicameral Riksdag, TF changes, statutory party finance | PS-SWE-02 uses (b) 1970 + (a) 1971. The 1971 TF changes are excluded formally; the 1972 statute consolidates rather than restarts party finance. |
| 1972–1976 | Party Act, new RF, government formation | PS-SWE-03 uses (a)+(d) in 1975. First use in 1976 is an alternative endpoint, not an extra episode. Party-finance persistence cannot create another episode. |
| 1977–1982 | Rights reform, judicial review, equal succession, Ombudsman/public access | Repeated checking remains (a); equal succession is not (d); rights content alone does not establish another dimension. |
| 1983–1989 | Committee reform, public hearings, Riksbank and emergency changes | Repeated checking/authority changes remain (a). Internal elections and administrative appeals are not a new representation or party–state dimension. |
| 1990–1994 | JO transfer, YGL, EEA/EU scrutiny, four-year term and personal-vote law | Repeated checking remains (a). Personal preference voting was not operative until 1998 and cannot be paired with the 1995 EU transformation as a separate dimension. |
| 1995–1998 | EU committee/direct EP, budget questions, personal preference | PS-SWE-04 and PS-SWE-05 use new and different effective changes. EU checking is not reused to manufacture a later episode, and personal preference is not split into two dimensions. |
| 1999–2002 | Church/state, Riksbank, party-support adjustments, EU and audit reform | Specialized institutional and amount changes do not create another dimension. Riksrevisionen (a) in 2003 lacks a different new (b), (c), or (d). |
| 2003–2009 | Unified audit, replacement Election Act, Civil Committee, EU/budget reforms | Repeated checking remains (a). Electoral consolidation and amount revisions are not new dimensions, and party disclosure is not durable financing. |
| 2010–2014 | Judicial reform, lowered personal-vote threshold, budget process, party administration and transparency | PS-SWE-06 uses (a)+(b) in 2011. Requiring 2014 first-election operation fails the window. Electoral composition in 2014 is arithmetic, and party administration/disclosure is not a new permanent financing relationship. |
| 2015–2019 | Media rewrite, administrative-appeal changes, party transparency, session opening | Rights and routine administration do not create a second dimension; party disclosure is not durable financing, and session opening is repeated (a). |

All remaining windows have at most one supported new dimension, repeated dimension (a), access without changed representative independence, excluded local/policy content, seat arithmetic, dates outside the permitted window, or persistence of an earlier transformation.

## 9. Annual-file construction and interpretation

The SWE rows in `data_clean/regime_structural.csv` have exactly the six columns in the required order: `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`.

- 75 ordered SWE rows, one for each year 1945–2019;
- `regime_change = 1` for RC-SWE-01 through RC-SWE-41, otherwise 0;
- `structural_change = 1` only for PS-SWE-01 through PS-SWE-06 in **1966, 1971, 1975, 1995, 1998, and 2011**;
- formal and structural IDs are sequential and blank in corresponding zero rows;
- multiple acts in a year collapse into one annual formal ID;
- structural effective pairs satisfy `end-start <= 2`: 1965+1966, 1970+1971, 1975+1975, 1995+1995, 1996+1998, and 2011+2011.

A formal one marks a new qualifying national rule. A structural one marks the second different effective dimension of a specific episode, which need not be promulgation or first-election year. Thus 1974 is formal without being the structural principal year; 1995 and 1998 combine formal party/electoral changes with structural thresholds; and 2010 has the formal acts whose operative dimensions cross the threshold in 2011.

### Review-sensitive judgments and source limitations

1. **1966 party finance:** actual recurring support meets all four permanent-integration tests. The initial appropriation remains evidence of operation, not a general statute. Requiring a statute would defeat PS-SWE-01 or move analysis to 1972, where it would be consolidation rather than a new relationship.
2. **1971 representation:** the four-percent threshold supplies (b) because it directly governs party access to national mandates, while unicameral reconstitution independently supplies (a). First election in 1970 and first session in 1971 control the endpoint.
3. **1975 executive control:** the new Speaker/Prime Minister and no-confidence rules are self-executing. First use in 1976 is the stated alternative, not a second episode.
4. **1995 EU:** direct European representation is treated as an independent representative channel paired with operative EU checking. Rejecting that channel defeats the episode.
5. **1998 personal preference:** the retained endpoint is first national-election use in 1998. Legal commencement in 1997 is the alternative, not another event.
6. **2011 personal-vote threshold:** legal effectiveness in 2011 is used with 2014 as corroboration. Requiring first election use would fail the three-year rule. The dissolution rule offers a possible (d) alternative but is not needed.
7. **Formal mixed acts:** 1958, 1971, and 2015 remain zero because the identified content is procedural or rights-only. CCP pending years are not double-counted; separate official acts can nevertheless make 1981, 1984, 1987, 1990, 1993, 1995–1997, 2000–2001, 2005–2010, and 2018 positive.
8. **Formal versus structural scope:** general succession qualifies formally but is not dimension (d); electoral composition qualifies formally but seat arithmetic is excluded structurally; party disclosure qualifies formally but is not durable financing under (c).
9. **Source limitations:** CCP content is sparse for early Sweden events and imputed for most post-1974 events, and CCP often repeats the first of two constitutionally required decisions. The final SFS instrument therefore controls dating. Older Riksdag Act versions before 1974 are reconstructed from official proposals and decisions rather than a single consolidated historical text. Some scanned archives have OCR/title errors, including the 1945 volume's 1965 metadata label; document content and dates control. Structural implementation relies partly on later official institutional histories and election records, which are identified separately from the legal anchors and never substituted for them.
