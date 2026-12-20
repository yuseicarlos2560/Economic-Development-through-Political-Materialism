# Vietnam Step 4 — RegimeChange and StructuralChange, 1945–2019

**Status: calibration pending user review.** VNM is the continuous panel unit
**Democratic Republic of Vietnam (DRV) → unified Vietnam**, including the Socialist
Republic of Vietnam after 1976. Republic of Vietnam/South Vietnamese legal events are
outside this series. The 1975–1976 all-Vietnam unification instruments enter only insofar
as the DRV National Assembly ratified them or the continuing, consecutively numbered
National Assembly enacted the unified order. Annual rows are merged into
`data_clean/regime_structural.csv`. No economic outcome, V-Dem, Polity, or CHISOLS
evidence was used.

## Result

- `RegimeChange = 1` in **30 country-years**: 1945, 1946, 1959, 1960, 1975,
  1976, 1980, 1981, 1992, 1993, 1995–1999, 2001–2008, 2010, 2012–2015,
  2018, and 2019.
- `StructuralChange = 1` in **1946 only**, for **PS-VNM-01 [1945,1946]**, with
  effective dimensions (b) and (a) both operative in 1946.
- CCP has no VNM rows before 1954, 66 rows for 1954–2019, and seven positive
  constitutional-event rows. Five are accepted, including the 1960 `new` row
  date-corrected to the Constitution's 31 December 1959 adoption; 1988 and 1989
  are excluded on legal content. The 1960 annual code independently rests on
  central-institution statutes, not on a second 1960 constitution.
- Đổi Mới from 1986 is not coded merely as a party-policy or economic-policy change.
  Later constitutional and statutory events are assessed by their own legal content.
  Constitutional recognition of party leadership is not by itself proof of a new
  *effective* party–state transformation.
- Elections are used only to show that legal institutions operated. Seat totals,
  apportionment, candidate numbers, incumbent succession, and election outcomes do
  not supply a structural dimension.

## Named source register

S1 supplies the complete candidate chronology and non-events. S2 was read with
`pandas.read_stata(..., convert_categoricals=False)`. The 1988, 1989, and 2013
content rows are imputed baseline reproductions, not amendment texts. CCP fields
and article labels therefore never substitute for the legal instruments below.

- **S1 — Comparative Constitutions Project, Chronology v6, Vietnam (Democratic
  Republic of Vietnam), COW-code 816:** local file
  `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
  COW-code 817, Vietnam, Republic of, was excluded from the VNM series.
- **S2 — Comparative Constitutions Project, Content v3:** local file
  `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, VNM event rows;
  [CCP data downloads](https://comparativeconstitutionsproject.org/ccp-data-downloads/).
- **S3 — Government of Vietnam, official constitutional history and amendment
  dispositions:** [Hiến pháp Việt Nam qua các thời kỳ](https://xaydungchinhsach.chinhphu.vn/hien-phap-viet-nam-qua-cac-thoi-ky-119250506164837894.htm).
  It records the 1946 adoption and wartime non-promulgation, the 31 December 1959
  adoption and 1 January 1960 promulgation, the 1980/1992/2001/2013 acts, the
  preamble-only 1988 amendment, and the seven-item 1989 amendment.
- **S4 — Primary constitutional-text reproductions:** [1946 Constitution](https://en.wikisource.org/wiki/Constitution_of_Vietnam_(1946));
  [1959 Constitution](https://en.wikisource.org/wiki/Constitution_of_North_Vietnam_(1959));
  [1980 Constitution](https://en.wikisource.org/wiki/Constitution_of_Vietnam_(1980));
  [1992 Constitution as amended in 2001, Embassy of Vietnam in the United States](https://vietnamembassy-usa.org/news/2002/10/constitution-1992-amended-2001).
- **S5 — Official 2013 constitutional texts:** [National Assembly, 2013 Constitution](https://quochoi.vn/content/tintuc/Lists/News/Attachments/30174/Hien%20phap%202013.pdf);
  [National Assembly Resolution 64/2013/QH13 on implementation](https://quochoi.vn/content/tintuc/Lists/News/Attachments/28887/NQ64-QH%20thi%20hanh%20Hien%20phap%202013.pdf),
  fixing entry into force on 1 January 2014 and continued operation of incumbent organs.
- **S6 — National Assembly, first general election and constituent institutions:**
  [Lịch sử Quốc hội Việt Nam, volume 1 (1946–1960)](https://quochoi.vn/tulieuquochoi/anpham/Pages/anpham.aspx?AnPhamItemID=1047).
  This official history reproduces Decree 14-SL of 8 September 1945, Decree 51-SL
  of 17 October 1945, the related candidacy rules, the 6 January 1946 election,
  and the National Assembly's first sitting on 2 March 1946. See also the
  [National Assembly constitutional review](http://tailieu.quochoi.vn:8080/index.php/tai-lieu/chuyen-de-chuyen-sau/item/2479-khai-quat-v-ch-nghia-hi-n-phap-trong-th-c-ti-n-d-i-s-ng-chinh-tr-va-phap-ly).
- **S7 — National election statutes, primary-text reproductions:** [1959 Law 3/SL](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-bau-cu-Dai-bieu-Quoc-hoi-1959-3-SL-36856.aspx);
  [1980 Law 250-LCT](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-bau-cu-Dai-bieu-Quoc-hoi-1980-250-LCT-36949.aspx);
  [1992 Law 67-LCT/HĐNN8](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bau-cu-Dai-bieu-Quoc-hoi-1992-67-LCT-HDNN8-38239.aspx);
  [1997 Law 56/1997/L-CTN](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bau-cu-Dai-bieu-Quoc-hoi-1997-56-1997-L-CTN-40541.aspx).
- **S8 — 1960 central-institution legislation:** National Assembly's
  [official 1960 legal-document index](https://vietlaw.quochoi.vn/Pages/danh-sach-van-ban.aspx?year=1960&Page=3);
  [Law 17/LCT on Organization of the National Assembly](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-to-chuc-Quoc-hoi-1960-17-LCT-36861.aspx);
  [Government institutional record for Laws 17–20/LCT](https://chinhphu.vn/giai-doan-1955-1975-xay-dung-cnxh-va-dau-tranh-thong-nhat-dat-nuoc/2-hoan-thanh-cai-tao-xa-hoi-chu-nghia-buoc-dau-phat-trien-kinh-te-va-van-hoa-dua-mien-bac-vao-th-10001575).
- **S9 — DRV National Assembly Resolution of 27 December 1975:** [official record](https://vanban.chinhphu.vn/?pageid=27160&docid=172460)
  and [primary-text reproduction](https://luatvietnam.vn/linh-vuc-khac/nghi-quyet-khong-so-quoc-hoi-6839-d1.html),
  ratifying the political consultative conference and the universal election of a
  unified National Assembly.
- **S10 — Unified National Assembly Resolution of 2 July 1976:** [official record](https://vanban.chinhphu.vn/?pageid=27160&docid=135);
  [primary-text reproduction](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Nghi-quyet-to-chuc-va-hoat-dong-cua-Nha-nuoc-trong-khi-chua-co-Hien-phap-moi-36925.aspx);
  [State and Law Research Institute institutional history](http://vietnamlawmagazine.vn/the-vietnam-states-structure-and-operation-during-the-1975-1986-period-4503.html).
  The resolution enumerates central institutions, provides two state vice-presidents,
  and expressly continues the 1959 Constitution pending a replacement.
- **S11 — 1981 central-institution legislation:** [Law 1-LCT/HĐNN7 on the National
  Assembly and Council of State](https://phapluat.gov.vn/legal-documents/4092);
  [primary-text reproduction](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-to-chuc-Quoc-hoi-va-Hoi-dong-Nha-nuoc-1981-1-LCT-HDNN7-36955.aspx).
- **S12 — Other 1992 central-institution statutes:** [Law on Organization of the
  Government](https://vi.wikisource.org/wiki/Lu%E1%BA%ADt_T%E1%BB%95_ch%E1%BB%A9c_Ch%C3%ADnh_ph%E1%BB%A7_n%C6%B0%E1%BB%9Bc_C%E1%BB%99ng_h%C3%B2a_x%C3%A3_h%E1%BB%99i_ch%E1%BB%A7_ngh%C4%A9a_Vi%E1%BB%87t_Nam_1992);
  [Law 2/L-CTN on Organization of People's Courts](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-To-chuc-Toa-an-nhan-dan-1992-2-L-CTN-38247.aspx);
  [Law on Organization of People's Procuracies](https://vi.wikisource.org/wiki/Lu%E1%BA%ADt_T%E1%BB%95_ch%E1%BB%A9c_Vi%E1%BB%87n_ki%E1%BB%83m_s%C3%A1t_nh%C3%A2n_d%C3%A2n_n%C6%B0%E1%BB%9Bc_C%E1%BB%99ng_h%C3%B2a_x%C3%A3_h%E1%BB%99i_ch%E1%BB%A7_ngh%C4%A9a_Vi%E1%BB%87t_Nam_1992).
- **S13 — 1993 and 1995 judicial-authority amendments:** [Law 29-L/CTN of 28 December
  1993](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-To-chuc-Toa-an-nhan-dan-1993-sua-doi-29-L-CTN-38696.aspx);
  [Law 43-L/CTN of 28 October 1995](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-to-chuc-Toa-an-nhan-dan-1995-sua-doi-43-L-CTN-39370.aspx).
  The former moved economic disputes from state economic arbitration into people's
  courts; the latter established administrative-court panels and judicial review of
  administrative decisions. The 1994 publication record is the same 1993 amendment.
- **S14 — 1996 national lawmaking and administrative-review instruments:**
  [Law 52/CTN on Promulgation of Legal Normative Documents](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=3261);
  [Ordinance 49-L/CTN on Administrative Case Procedure](https://chinhphu.vn/default.aspx?pageid=27160&docid=3170).
- **S15 — Administrative-review amendments:** [Ordinance 10/PL-UBTVQH10 of 25 December
  1998](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=7090);
  [Ordinance 29/2006/PL-UBTVQH11](https://chinhphu.vn/default.aspx?pageid=27160&docid=55817).
  These changed standing/exhaustion requirements and the classes and levels of
  administrative acts subject to judicial review.
- **S16 — Vietnam Fatherland Front statutes:** [1999 promulgation record](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=7876);
  [Law 75/2015/QH13](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=180639).
  The national provisions include political-organization membership, electoral
  consultation and supervision, and participation in state institutional activity.
- **S17 — 2001 constitutional and institutional package:** [Resolution 51/2001/NQ-QH10,
  primary-text reproduction](https://vanbanphapluat.co/51-2001-nq-qh10);
  [Law 30/2001/QH10 on Organization of the National Assembly](https://chinhphu.vn/default.aspx?pageid=27160&docid=10440);
  [Law 31/2001/QH10 amending the National Assembly election law](https://chinhphu.vn/default.aspx?pageid=27160&docid=10484);
  [Law 32/2001/QH10 on Organization of the Government](https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-To-chuc-Chinh-phu-2001-32-2001-QH10-48836.aspx).
- **S18 — 2002 national institutional statutes:** [Law 33/2002/QH10 on People's Courts](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=10795);
  [Law 34/2002/QH10 on People's Procuracies](https://chinhphu.vn/default.aspx?pageid=27160&docid=10796);
  [Law 02/2002/QH11 amending the legal-normative-document law](https://vanban.chinhphu.vn/?pageid=27160&docid=80238).
- **S19 — National Assembly oversight:** [Law 05/2003/QH11](https://chinhphu.vn/default.aspx?pageid=27160&docid=93603),
  including review of the President, Standing Committee, Government, Supreme Court
  and Supreme Procuracy, questions, investigation and oversight programmes.
- **S20 — National inspection/accountability:** [Law 22/2004/QH11 on Inspection](https://vanban.chinhphu.vn/?pageid=27160&docid=31755),
  establishing the general inspection system, Government Inspectorate authority,
  inspector tenure/accountability, conclusions and implementation measures.
- **S21 — State Audit:** [Law 37/2005/QH11](https://thuvienphapluat.vn/van-ban/Ke-toan-Kiem-toan/Luat-kiem-toan-Nha-nuoc-2005-37-2005-QH11-2347.aspx);
  [official 2005 audit report](https://hoatdongkiemtoan.sav.gov.vn/SMPT_Publishing_UC/TinTuc/PrintTL.aspx?ItemID=232&l=/noidung/tintuc/Lists/Tinhoatdongkiemtoan).
- **S22 — 2007 National Assembly legislation:** [Law 83/2007/QH11](https://vanban.chinhphu.vn/?pageid=27160&docid=55582),
  changing National Assembly organization, committees, oversight and confidence
  procedures. Full-time-deputy ratios alone are treated as arithmetic.
- **S23 — 2008 national lawmaking authority:** [Law 17/2008/QH12](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=70677),
  specifying national legal-document hierarchy, competence, legislative initiative,
  ordinance-making, promulgation and legal effect.
- **S24 — 2010 national electoral, inspection and judicial-review statutes:**
  [Law 63/2010/QH12](https://chinhphu.vn/default.aspx?pageid=27160&docid=98640);
  [Law 56/2010/QH12 on Inspection](https://chinhphu.vn/default.aspx?pageid=27160&docid=98567);
  [Law 64/2010/QH12 on Administrative Procedures](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=98569).
- **S25 — 2012 public-official accountability:** [Law 27/2012/QH13 amending the
  Anti-Corruption Law](https://chinhphu.vn/default.aspx?pageid=27160&docid=164953),
  including asset/income control, institutional verification and responsibility of
  officeholders and heads of agencies.
- **S26 — 2014 central-institution replacements:** [Law 57/2014/QH13 on the National
  Assembly](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=178126);
  [Law 62/2014/QH13 on People's Courts](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=178131);
  [Law 63/2014/QH13 on People's Procuracies](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=178132).
- **S27 — 2015 national institutional package:** [Law 75/2015/QH13, Fatherland Front](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=180639);
  [Law 76/2015/QH13, Government](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=180613);
  [Law 80/2015/QH13, legal normative documents](https://vanban.chinhphu.vn/?pageid=27160&docid=180583);
  [Law 81/2015/QH13, State Audit](https://chinhphu.vn/default.aspx?pageid=27160&docid=180628);
  [Law 85/2015/QH13, national elections](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=180582);
  [Law 87/2015/QH13, oversight](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=183197);
  [Law 96/2015/QH13, referendums](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=183213).
  Law 93/2015/QH13 on Administrative Procedures is also included in this annual event.
- **S28 — 2018 public-official accountability:** [Law 36/2018/QH14 on Anti-Corruption](https://vanban.chinhphu.vn/?docid=206104&pageid=27160),
  replacing the general regime for declarations, verification, asset/income control,
  institutional responsibilities and accountability of heads of agencies.
- **S29 — 2019 central-government and audit amendments:** [Law 47/2019/QH14](https://vanban.chinhphu.vn/?pageid=27160&docid=198544);
  [Law 55/2019/QH14](https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=198542).
- **S30 — Operative National Assembly histories:** [National Assembly in 1975–1986](https://vietnamlawmagazine.vn/vietnams-national-assembly-in-pre-renewal-years-1975-86-4444.html),
  including the 1976 unified legislature and the 1981 legislature's first session;
  [brief official-party press institutional history](https://en.nhandan.vn/a-brief-history-of-vietnams-national-assembly-post42220.html).

## 1. Continuity and national-scope application

The pre-1959 baseline is the DRV order created in 1945–1946. The 1954 Geneva
settlement did not make Republic of Vietnam statutes or constitutions part of VNM.
The DRV's legal claim to represent the whole country is recorded as that state's
position, while actual territorial limits are retained as a limitation on operative
evidence. In 1975 the DRV National Assembly ratified the all-country election decision;
in 1976 the unified legislature continued the DRV's numbering as legislature VI and
kept the 1959 Constitution in force. Thus neither South Vietnam's separate legal order
nor a fictional new 1976 constitution is imported into VNM.

A formal positive requires a new general rule directly governing national political
access or authority. Constituent and electoral decrees, national institutional statutes,
administrative judicial review, national legislative oversight/audit, and national
public-official accountability can qualify. Local People's Council/People's Committee
rules, territorial changes, ministry inventories, economic and social policy, general
rights without a direct national access/check, routine judicial procedure, and pure
implementation do not qualify alone. Mixed acts qualify through a national component.

The formal date is the constitutional adoption or act's promulgation year under the
Vietnamese convention. The 1959 Constitution was adopted on 31 December 1959 and
promulgated on 1 January 1960; the ledger uses its official constitutional year, 1959,
and preserves the CCP discrepancy. The 2013 Constitution is a formal event in 2013,
although Resolution 64/2013/QH13 delayed its legal effect until 1 January 2014.

## 2. Accepted formal-event ledger

For CCP events, S1+S2 supply the candidate and the listed legal source supplies content.
For non-CCP acts, S1 records no qualifying CCP constitutional event in that year and
the cited official act or primary-text reproduction supplies the legal basis.

| Event | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-VNM-01 | 1945 | No CCP row | Decrees 14-SL and 51-SL created universal national suffrage/candidacy and direct, secret election of a constituent National Assembly; related Decree 71-SL facilitated candidacy | S1, S2, S6 |
| RC-VNM-02 | 1946 | No CCP row | Constitution adopted 9 November: national voting/candidacy, recall and referendum; National Assembly tenure, law/budget/treaty powers and Standing Committee; presidential and ministerial selection, confidence and accountability | S1, S2, S3, S4, S6 |
| RC-VNM-03 | 1959 | CCP non-event; 1960 `new` date-corrected here | Constitution adopted 31 December plus Election Law 3/SL: four-year legislature, national candidacy, Standing Committee decree/oversight authority, selection/removal of President, ministers, court and procuracy leadership | S1, S2, S3, S4, S7 |
| RC-VNM-04 | 1960 | CCP `new` assigned to 1959; separate statutes accepted | Laws 17–20/LCT supplied general organization, competence, selection and accountability rules for the National Assembly, Government Council, People's Courts and People's Procuracies | S1, S2, S8 |
| RC-VNM-05 | 1975 | Non-event | DRV National Assembly Resolution of 27 December ratified universal election of a unified National Assembly with authority to select national leadership and determine the unified constitutional order | S1, S2, S9, S10 |
| RC-VNM-06 | 1976 | Non-event | Unified National Assembly Resolution of 2 July specified central institutions and their operation pending a new constitution, including two vice-presidents; it expressly continued the 1959 Constitution | S1, S2, S10 |
| RC-VNM-07 | 1980 | New | Constitution adopted 18 December and Election Law 250-LCT: five-year National Assembly, collective Council of State replacing the presidency/Standing Committee arrangement, Council of Ministers, national judicial/procuracy authority, and Article 4's formal party-state rule | S1, S2, S3, S4, S7 |
| RC-VNM-08 | 1981 | Non-event | Law 1-LCT/HĐNN7 and associated central-institution legislation implemented general National Assembly/Council of State organization, tenure, authority and accountability | S1, S2, S11, S30 |
| RC-VNM-09 | 1992 | New | Replacement Constitution and Election Law 67-LCT/HĐNN8 restored a separate presidency and recast NA/PM/emergency/treaty/judicial authority; Government, court and procuracy organization laws supplied new general central rules | S1, S2, S3, S4, S7, S12 |
| RC-VNM-10 | 1993 | Non-event | Law 29-L/CTN transferred economic disputes from state economic arbitration to people's courts and reorganized national judicial authority | S1, S2, S13 |
| RC-VNM-11 | 1995 | Non-event | Law 43-L/CTN created administrative-court panels and national judicial review of administrative decisions | S1, S2, S13 |
| RC-VNM-12 | 1996 | Non-event | Law 52/CTN supplied general national lawmaking/ordinance competence and hierarchy; Ordinance 49-L/CTN made the new administrative-review jurisdiction operative through general standing and procedure | S1, S2, S14 |
| RC-VNM-13 | 1997 | Non-event | Law 56/1997/L-CTN replaced general National Assembly constituency, nomination/candidacy, consultation, electoral-body and mandate-selection rules | S1, S2, S7 |
| RC-VNM-14 | 1998 | Non-event | Ordinance 10/PL-UBTVQH10 changed access to administrative justice and reviewable administrative acts, including relaxation of prior-complaint requirements | S1, S2, S15 |
| RC-VNM-15 | 1999 | Non-event | Fatherland Front Law supplied general national political-organization, electoral-consultation, candidate-access and state-supervision rules | S1, S2, S16 |
| RC-VNM-16 | 2001 | Amendment | Resolution 51/2001/NQ-QH10 changed NA appointment/removal, confidence, emergency, treaty and governmental authority; Laws 30–32/2001/QH10 recast NA organization, national elections and Government selection/authority | S1, S2, S4, S17 |
| RC-VNM-17 | 2002 | Non-event | Laws 33/34/2002/QH10 replaced national court/procuracy organization, jurisdiction and officer rules; Law 02/2002/QH11 changed national lawmaking competence/procedure | S1, S2, S18 |
| RC-VNM-18 | 2003 | Non-event | Law 05/2003/QH11 created a general statutory regime for supreme National Assembly oversight, questioning, investigation and review of national organs | S1, S2, S19 |
| RC-VNM-19 | 2004 | Non-event | Law 22/2004/QH11 established general national inspection organization and Government Inspectorate powers, conclusions and accountability | S1, S2, S20 |
| RC-VNM-20 | 2005 | Non-event | Law 37/2005/QH11 established the general independent State Audit framework reporting to the National Assembly, with national audit jurisdiction and reporting duties | S1, S2, S21 |
| RC-VNM-21 | 2006 | Non-event | Ordinance 29/2006/PL-UBTVQH11 materially expanded reviewable administrative acts and access to courts and reallocated review among court levels | S1, S2, S15 |
| RC-VNM-22 | 2007 | Non-event | Law 83/2007/QH11 changed National Assembly committees, oversight, questioning and confidence procedures; deputy ratios are not the qualifying basis | S1, S2, S22 |
| RC-VNM-23 | 2008 | Non-event | Law 17/2008/QH12 replaced the general hierarchy, competence, initiative, promulgation and effect rules for national legal instruments | S1, S2, S23 |
| RC-VNM-24 | 2010 | Non-event | Law 63/2010/QH12 changed national electoral administration/candidacy; Laws 56/2010/QH12 and 64/2010/QH12 replaced general inspection and administrative judicial-review regimes | S1, S2, S24 |
| RC-VNM-25 | 2012 | Non-event | Law 27/2012/QH13 substantively changed national asset/income declaration, verification and accountability rules for public officeholders and agency heads | S1, S2, S25 |
| RC-VNM-26 | 2013 | Amendment; replacement text accepted | Constitution adopted 28 November: national selection/removal, confidence and referendum authority; two-consecutive-term limits for leading offices; National Election Council and State Audit constitutional status. Formal year 2013, legal effect 2014 | S1, S2, S3, S5 |
| RC-VNM-27 | 2014 | Non-event | Laws 57/2014/QH13 and 62–63/2014/QH13 replaced general NA, court and procuracy organization, including national judge selection/supervision, appointment, tenure, discipline and oversight | S1, S2, S26 |
| RC-VNM-28 | 2015 | Non-event | National replacements for Government, elections, Fatherland Front, legal instruments, State Audit, oversight, administrative procedure and referendum rules; all collapse into one annual ID | S1, S2, S16, S27 |
| RC-VNM-29 | 2018 | Non-event | Law 36/2018/QH14 replaced the general national anti-corruption and public-official asset/income accountability regime | S1, S2, S28 |
| RC-VNM-30 | 2019 | Non-event | Law 47/2019/QH14 changed central Government/Prime Minister organization and authority; Law 55/2019/QH14 changed State Audit jurisdiction, complaints and enforcement rules | S1, S2, S29 |

All other years have `regime_change = 0`. Multiple acts in one year remain one annual
formal event. In particular, the 1959/1960 dating treatment does not erase the separate
qualifying 1960 statutes, and the 1994 publication of the 1993 court amendment is not
another event.

## 3. Complete CCP disposition and non-event coverage

### Positive CCP events

| CCP year/event | Disposition and legal reason |
|---|---|
| 1960 `new`, evntid 1087 | **Accepted but date-corrected to RC-VNM-03 (1959):** the National Assembly adopted the replacement Constitution on 31 December 1959; promulgation followed on 1 January 1960. Separate central-institution statutes support RC-VNM-04 in 1960 |
| 1980 `new`, evntid 1088 | **Accepted — RC-VNM-07:** replacement national selection, executive, legislative, judicial and formal party-state rules |
| 1988 amendment, evntid 1836 | **Excluded:** the amendment revised the preamble's foreign-policy historical narrative, without changing national access, selection, tenure, emergency power or checks |
| 1989 amendment, evntid 1837 | **Excluded:** Article 57 retained the existing 18/21 voting/candidacy ages and national/local offices while clarifying wording; the remaining six items concerned local People's Council/Committee tenure, standing bodies and executive organization. No substantive new national rule was demonstrated |
| 1992 `new`, evntid 1089 | **Accepted — RC-VNM-09:** replacement national constitutional order |
| 2001 amendment, evntid 1857 | **Accepted — RC-VNM-16:** Resolution 51/2001/NQ-QH10 expressly changed NA confidence/removal, emergency, treaty and interinstitutional authority |
| 2013 amendment, evntid 4161 | **Accepted — RC-VNM-26:** despite CCP's `amendment` label, the officially adopted replacement text changed national institutional selection/checking and introduced term limits; formal 2013, effective 2014 |

### Non-events and missing early rows

Every CCP non-event year was screened for national statutes and parliamentary
instruments. The ranges below account for all 66 chronology rows and the pre-coverage
period. A range description does not treat CCP silence as proof that no statute exists;
the accepted non-CCP acts are listed in the ledger.

| CCP rows | Disposition |
|---|---|
| 1945–1953, no CCP rows | Official DRV instruments screened independently: 1945 and 1946 accepted; other years zero after national-scope exclusions |
| 1954–1958 non-events | No qualifying constitutional event; local-election/organization and constituent-preparation instruments excluded. The official 1959 adoption overrides CCP's following non-event |
| 1959 non-event | **Accepted through official Constitution and Election Law — RC-VNM-03**; paired with the date-corrected 1960 CCP row |
| 1961–1974 non-events | No qualifying constitutional event. Routine elections, local institutions and the 1974 population/seat adjustment do not create additional positives |
| 1975–1979 non-events | **1975 and 1976 accepted through national resolutions — RC-VNM-05/06**; 1977–1979 zero after territorial/local/administrative exclusions |
| 1981–1987 non-events | **1981 accepted through central-institution statutes — RC-VNM-08**; other years zero. The 1986 party-policy turn is not itself a legal event |
| 1990–1991 non-events | Economic/regulatory and press/civil laws screened; no qualifying new national political rule established |
| 1993–2000 non-events | **1993, 1995, 1996, 1997, 1998 and 1999 accepted through statutes — RC-VNM-10 through RC-VNM-15**; 1994 and 2000 zero |
| 2002–2012 non-events | **2002–2008, 2010 and 2012 accepted through statutes — RC-VNM-17 through RC-VNM-25**; 2009 and 2011 zero after exclusions |
| 2014–2019 non-events | **2014, 2015, 2018 and 2019 accepted through statutes — RC-VNM-27 through RC-VNM-30**; 2016 and 2017 zero after exclusions |

Thus all **seven positive CCP events**, all **59 CCP non-events**, and the absence of
1945–1953 rows have explicit dispositions.

## 4. Additional non-CCP candidates and rejected formal acts

Accepted non-CCP national acts are in the ledger. The principal rejected candidates
and reasons are retained here to prevent CCP non-events from becoming automatic zeros
without an audit trail.

| Year/window | Candidate | Determination |
|---|---|---|
| 1945 | Decrees 34-SL/39-SL creating drafting commissions; Decrees 63-SL/77-SL on local administration | Drafting commissions are preparatory/technical; local institutions are outside national scope. Decrees 14/51/71-SL instead qualify through national access/selection |
| 1946 | Drafting committees and implementation of the first election | Preparatory acts collapse into the constituent process; the adopted Constitution supplies the event |
| 1957 | Resolution to revise the Constitution and establish a drafting body | No new general political rule yet; subsequent 1959 text supplies the event |
| 1957, 1962, 1983, 1989, 1994, 2003, 2004 | Local-election, People's Council/Committee and local legal-document statutes | Subnational selection, tenure and administration excluded; no qualifying national component established |
| 1974 | Electoral adjustments connected to population and deputy numbers | Population-driven seat/apportionment maintenance without a demonstrated new general selection/access rule; not used as an event or a representation dimension |
| 1976 | Country/city renaming, flag/emblem decisions and constitutional-drafting committee | Territorial/symbolic and preparatory content excluded. The separate central-institution resolution is accepted |
| 1986 | Sixth Party Congress and Đổi Mới programme | Party/economic policy is not itself a new national legal rule of political access or authority |
| 1988–1989 | CCP constitutional amendments | Excluded for the specific content reasons in §3; no inference from CCP's imputed baseline content fields |
| 1994 | Law 29/L-CTN publication metadata | Promulgation/publication of the December 1993 court amendment, not a second substantive act |
| 1998, 2005, 2011, 2018 | General complaints/denunciations legislation | General petition rights and handling procedures alone do not create a new national access rule or operative interbranch check; the 1998 administrative-court amendment is separately accepted |
| 2009, 2017 | State compensation legislation | Civil liability/compensation for unlawful official action without a demonstrated new allocation of national checking authority |
| 2011 | Amendments to judge/assessor/procurator ordinances | Qualifications, categories and administration within existing appointment/governance authority; no material new national checking transfer established |
| 2016 | Law on Access to Information; entry into operation of 2014–2015 statutes | General information rights alone excluded; implementation is not redated as another formal event |
| 2017 | Local-government amendments | Subnational institutional content excluded |
| 2016–2019 | Economic, labor, civil, criminal, cybersecurity and routine administrative statutes | Policy/regulatory/procedural content without a qualifying national political component |

No general national party-registration or multiparty party-finance statute was found.
The Fatherland Front laws qualify through their own national electoral/consultation
content, not by being relabelled a party law. Every finance candidate was tested for:
(1) a continuing party beneficiary; (2) permanent/ordinary activity or a recurring
institutional role; (3) rule-based durability; and (4) operative payments,
appropriations, tax mechanisms or audit. Election-campaign administration, candidate
support and general state support for the Front did not satisfy all four requirements.
Accordingly, no durable party-finance change supplies dimension (c).

## 5. Accepted StructuralChange episode

### PS-VNM-01 — process interval [1945,1946], effective pair 1946–1946, principal year 1946

**Confidence: medium-high.** The finding is an operative constituent transformation
from provisional revolutionary authority to a functioning elected national legislature
and an executive constituted through it. War, incomplete territorial control and the
Constitution's lack of separate formal promulgation limit the inference; they do not
erase the documented election, first sitting and formation/operation of national organs.
The episode does not assert democratic completion.

#### Dimension (b): independence and form of representation — direct national election

- **Legal anchors:** Decree 14-SL established universal male/female suffrage and
  candidacy for a National Assembly; Decree 51-SL required universal, direct and secret
  voting, with Decree 71-SL facilitating candidate applications. The 1946 Constitution
  Articles 17–25 subsequently constitutionalized direct elections and national
  representative tenure (S4, S6).
- **Effective date:** **6 January 1946**, when the new form of national representation
  was implemented.
- **Operative evidence:** the official National Assembly history records voting across
  the DRV's accessible territory, 333 elected deputies, participation by different
  parties and non-party candidates, and the resulting first National Assembly (S6).
  Reserved/coalition seats and wartime restrictions are limitations, but do not turn
  the documented direct territorial election into seat arithmetic.
- **Direction:** toward direct and less appointed national representation.

#### Dimension (a): separation/checking — operative National Assembly and accountable executive

- **Legal anchors:** Decree 14-SL gave the constituent assembly authority to determine
  the Constitution and national government. The 1946 Constitution Articles 22–39 and
  43–56 then allocated law, budget, treaty, standing-committee, confidence, questioning
  and executive-selection authority between the legislature and Government (S4, S6).
- **Effective date:** **2 March 1946**, when the elected National Assembly first sat
  and began exercising constituent and executive-constituting authority; the November
  constitutional adoption consolidated that allocation in the same effective year.
- **Operative evidence:** the National Assembly actually convened, organized its
  leadership and constitutional drafting, and acted as the national constituent body;
  it adopted the Constitution on 9 November. These are institutional acts, not an
  inference from an election winner or turnout (S3, S4, S6).
- **Direction:** toward operative legislative constitution/checking of executive power,
  within severe wartime constraints.

Dimensions (b) and (a) are substantively different: one created directly elected
representation; the other made national legislative/executive authority operate through
that assembly. The effective pair satisfies `1946 - 1946 = 0`. The principal panel year
is therefore **1946**. An endpoint in 1945 was rejected because the decrees had not yet
produced an elected and sitting assembly.

## 6. Rejected StructuralChange windows

| Window | Candidate evidence | Determination |
|---|---|---|
| 1959–1960 | Replacement Constitution, self-nomination/election law and central-organ statutes | National institutional redesign supports (a); direct territorial representation already existed, and self-nomination/candidate numbers did not demonstrate independence from party-led consultation. No new (c) or (d) pair |
| 1974–1976 | Seat/apportionment changes, unified general election and transitional central institutions | Territorial extension and seat totals do not establish (b); the continuing 1959 constitutional framework limits the new effective transformation. At most (a), without an independent second dimension |
| 1980–1981 | Council of State concentration and Article 4's sole CPV leadership | (a) is supported by operative central reconstitution in 1981. Article 4 newly constitutionalized party leadership but largely restated an already operating party-state relationship; persistence is not a new effective (c). Formal RC remains positive |
| 1986–1989 | Đổi Mới, preamble amendment and local-government reform | Policy/economic change is outside both variables; 1988 has no qualifying national content and 1989's operative institutional change is subnational. No structural pair |
| 1992–1994 | Presidency/PM/NA reorganization, election law and economic-court transfer | Executive-legislative/judicial changes remain (a). Continued direct territorial elections and seat/candidate changes do not supply (b); Article 4 continuity does not supply new (c) |
| 1995–1998 | Administrative courts, 1996 procedure and 1997 election law | Administrative judicial review and its procedural strengthening are one (a) complex. National candidate/consultation reforms did not demonstrate representatives' independence from party leadership; no (b)+(a) episode |
| 1999–2003 | Fatherland Front law, 2001 confidence text, judicial laws and 2003 oversight | Front consultation did not establish opposition competition or independent representation. Confidence/removal and oversight are not split into (a)+(d) by relabelling, and no operative confidence removal established a distinct new (d) within the window |
| 2004–2008 | Inspection, State Audit, expanded administrative review and NA organization | These are checking/accountability changes within (a). Full-time-deputy ratios and seat arithmetic are not (b). No durable permanent-party public-finance mechanism or independent (c)/(d) change |
| 2009–2012 | Compensation/complaints, replacement inspection/admin-procedure laws and 2012 integrity rules | General rights are excluded; the operative institutional evidence remains (a). The 2012 amendments incrementally strengthened an existing accountability regime without demonstrating a separate control-of-rulers transformation |
| 2001–2004 confidence/oversight alternative | 2001 constitutional confidence capacity and 2003 oversight statute | The text supplies a serious candidate, but no operative new confidence removal is documented in the window; inquiry/review and confidence are also one executive-accountability complex here. Rejected rather than backdated from later votes |
| 2013–2016 | Two-term limits, National Election Council, State Audit, NA confidence/oversight, referendum and 2014–2015 implementing laws | New term limits support **(d), effective 2014**. The election council/audit changes did not demonstrate a material transfer out of executive control: electoral administration was already under NA-linked bodies and State Audit had operated since 2005. Other checking changes remain (a) at most, with no sufficiently demonstrated new effective capacity. Referendum access is not automatically (b) or (d) |
| 2013–2016 `(a)+(d)` alternative | Constitutional independence language plus term limits | Formal independence wording and continued operation are insufficient to manufacture (a). The 2016 election and later sessions corroborate implementation only; they do not supply the missing dimension or move a threshold |
| 2017–2019 | Anti-corruption replacement, Government and State Audit amendments | Continued/strengthened accountability is (a) at most and partly persistence of earlier machinery. No new (b), durable party-finance (c), or additional (d) change established a pair |

No rolling persistence is used. In particular, later elections, party congresses,
leadership successions, votes under pre-existing rules and continued State Audit/court
operation do not create additional annual structural events.

## 7. Annual-file construction and interpretation

`data_clean/regime_structural.csv` contains exactly 75 rows for 1945–2019 and the six required
columns:

- `regime_change = 1` for the 30 ledger years, otherwise 0;
- `structural_change = 1` only in 1946;
- `regime_event_id` is the sequential RC-VNM-01 through RC-VNM-30 identifier and is
  empty in formal zero years;
- `structural_episode_id` is PS-VNM-01 only in 1946 and empty everywhere else.

The country rows are merged into the canonical file and remain pending calibration
review. A formal one records a national rule change, while the single structural one
records the second effective dimension of the 1945–1946 episode; neither series is a
democracy score.

## 8. Validation record

Validation passed for: exact schema and ordered 75-year coverage; binary values;
unique VNM country-years; sequential formal IDs; empty IDs on corresponding zero rows;
30 formal positives and one structural positive; PS-VNM-01 only in its principal year;
effective-pair arithmetic `0 <= 2`; all seven positive CCP events and all 59 non-events
covered; and named sources on every accepted formal row and structural dimension.
`git diff --check` also passed for both deliverables.
