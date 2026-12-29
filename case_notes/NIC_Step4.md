# Nicaragua (NIC), Step 4: RegimeChange and StructuralChange, 1945–2019

**Status:** calibration pending user review. The validated annual rows are merged into `data_clean/regime_structural.csv`, the canonical panel.

## 1. Continuity, legal baseline, and scope

NIC is one continuous country in all 75 annual rows. The 1939 Constitution supplies the pre-period baseline: a bicameral national Congress, a directly elected president, six-year tenure, national succession, emergency authority, judicial review, and national electoral rules. Those provisions remain baseline rather than becoming an artificial event in 1945 [C1939]. The 1948 and 1950 Constitutions, their amendments through 1971, the 1972–1974 interim constituent order and 1974 Constitution, the revolutionary order from July 1979, the 1987 Constitution, and subsequent reforms are successive legal orders in that same series. They do not create additional panel countries.

The revolutionary break is explicit. Article 3 of the Fundamental Statute repealed the 1974 Constitution and constitutional laws; Articles 4–5 dissolved Congress and the Somoza-era courts and removed the special minority-party provisions. Articles 9–31 assigned the Junta executive and shared legislative authority, created the corporatist Council of State, and supplied judicial appointments [R1979]. The Council installed on 4 May 1980, the elected 1984 Constituent Assembly, and the 1987 Constitution are interim and replacement orders in that continuing NIC series [ICJ1980; OAS1990; C1987].

Formal years use promulgation or the legal order's formal entry-into-force convention. Where an act expressly permits publication in any written medium, that first proven publication controls; Law 606 therefore enters in 2006, not its later *La Gaceta* year [L606]. Structural years use actual operation. Municipal and Caribbean regional autonomy, rights and socioeconomic policy without a direct national political rule, ordinary criminal/civil procedure, routine court organization and public administration, technical electoral administration, individual succession, failed proposals, and judgments operating existing authority do not independently qualify for RegimeChange. National voting and candidacy, parties, national officers, electoral administration, emergency authority, constitutional adjudication, judicial appointment/discipline, ombudsman, prosecution, audit, and parliamentary checking are decided on content. No economic outcome, V-Dem, Polity, or CHISOLS evidence was used.

For StructuralChange, each accepted dimension has an independent legal anchor and operative evidence. Seat totals alone are not dimension (b); campaign/election-cost financing is not permanent party–state integration (c); repeated checking changes remain (a); later elections and alternation only corroborate; and a prior dimension is never carried forward to create a rolling episode.

## 2. Results

- Annual rows: **75**, ordered 1945–2019.
- `regime_change = 1`: **42 country-years**, `RC-NIC-01`–`RC-NIC-42`.
- `structural_change = 1`: **10 principal years**, `PS-NIC-01`–`PS-NIC-10`.
- Formal years: **1948, 1950, 1955, 1959, 1962, 1966, 1971, 1972, 1974, 1979, 1980, 1981, 1982, 1983, 1984, 1987, 1988, 1989, 1990, 1991, 1995, 1996, 1997, 1998, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2017, 2018**.
- Structural years: **1963, 1972, 1974, 1980, 1984, 1988, 1995, 2001, 2009, 2014**.
- CCP coverage is `True` in all 75 supplied chronology rows. All **18/18** content-event rows are dispositioned below. Non-events were independently screened through constitutional, electoral, party/party-finance, judicial, emergency, audit, ombudsman, and parliamentary sources.

The main review-sensitive judgments are the effective dates in 1963, 1980 and 2001; treating the 2000 ex officio legislative seats as a change in the form of representation; using the 2008 delayed operation of Law 520; and separating the new 2009 continuity change from the distinct 2014 reform rather than manufacturing a 2010 episode from persistence.

## 3. Named source register

### CCP candidate inputs

- **CCP-CHRON:** Comparative Constitutions Project chronology, original raw path `data_raw/CCP/ccpcce_v6/ccpcce/ccpcce_v6.csv`. Candidate years and coverage only.
- **CCP-CONTENT:** original CCP content file, `data_raw/CCP/ccpcnc_v3/ccpcnc_v3_small.dta`, used with coded values and `convert_categoricals=False`. Navigation only; official legal text decides. The supplied extracts were used instead of reloading these files.

### Constitutions and early amendments

- **C1939:** Biblioteca Enrique Bolaños, [1939 Constitution](https://www.enriquebolanos.org/articulo/constitucion_nicaragua_1939), primary-text reproduction.
- **C1948:** Biblioteca Enrique Bolaños, [1948 Constitution](https://www.enriquebolanos.org/articulo/constitucion_nicaragua_1948).
- **C1950:** Biblioteca Enrique Bolaños, [1950 Constitution](https://www.enriquebolanos.org/articulo/constitucion_nicaragua_1950).
- **A1955:** [Decree of 20 April 1955](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1955), including party prohibition, congressional and Supreme Court allocation, and presidential eligibility.
- **A1959:** [Decree 438, published 29 August 1959](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1959), restoring the prohibition on immediate presidential succession and adding family restrictions.
- **A1962:** [Decree 688 of 26 May 1962](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1962), creating the Electoral Power, regional proportional selection, four-year legislative terms, and the transitional 1963 electoral tribunal.
- **A1966:** [Decrees 1189–1190 of 1966](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1966), including five-year presidential/legislative terms, two vice presidents, impeachment, electoral bodies, and municipal/education exclusions.
- **A1971-1818:** [Decree 1818 of 29 May 1971](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1971_decreto1818), electoral-body and constituent-procedure reforms.
- **A1971-1914:** [Decree 1914 of 3 September 1971](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1971_decreto1914), dissolving Congress and prescribing the Constituent Assembly and three-member Junta.
- **J1972:** Asamblea Nacional Constituyente, [Decree creating the Junta Nacional de Gobierno](https://docs.nicaragua.justia.com/static/pdf-js/web/index.html?file=/nacionales/decretos-legislativos/crease-junta-nacional-de-gobierno-apr-26-1972.pdf), with its formal selection and commencement record.
- **C1974:** Biblioteca Enrique Bolaños, [1974 Constitution](https://www.enriquebolanos.org/articulo/constitucion_nicaragua_1974).

### Revolutionary order, party law, and 1984 elections

- **R1979:** [Fundamental Statute of 20 July 1979](https://nicaragua.justia.com/nacionales/decretos-ley/estatuto-fundamental-aug-22-1979/gdoc/), primary-text reproduction; the Statute on Rights and Guarantees is identified in [Envío's contemporaneous party-law review](https://www.revistaenvio.org/articulo/78), including Article 25 on party organization, election, and public office.
- **R374:** [Decree 374 of 16 April 1980](https://nicaragua.justia.com/nacionales/decretos-ley/consejo-de-estado-reforma-al-estatuto-fundamental-de-la-republica-apr-22-1980/gdoc/), reorganizing the Council of State.
- **ICJ1980:** International Commission of Jurists, [*Derechos Humanos en Nicaragua*](https://www.icj.org/wp-content/uploads/1980/07/Nicaragua-human-rights-yesterday-and-today-fact-finding-mission-report-1980-spa.pdf), documenting the Junta, party pluralism, and the Council's installation on 4 May 1980.
- **CGR625:** [Decree 625, Organic Law of the Contraloría](https://sajurin.enriquebolanos.org/docs/JGRN_0625.pdf), with publication in *La Gaceta* 16 of 22 January 1981; [Contraloría legal repository](https://www.cgr.gob.ni/index.php/repositorio/category/27-leyes) for institutional operation.
- **R812:** [Decree 812, economic and social emergency, published 10 September 1981](https://docs.nicaragua.justia.com/nacionales/decretos-ley/ley-de-estado-de-emergencia-economica-y-social-sep-10-1981.pdf).
- **R996:** [Decree 996, National Emergency Law of 15 March 1982](https://docs.nicaragua.justia.com/static/pdf-js/web/index.html?file=/nacionales/decretos-ley/ley-de-emergencia-nacional-mar-20-1982.pdf).
- **P1983:** Asamblea Digesto, [constitutional timeline identifying Decree 1312, Party Law, published 13 September 1983](https://digesto.asamblea.gob.ni/pub/cn/embed/index.html); P1983-REVIEW supplies [the drafting record](https://www.revistaenvio.org/articulo/78).
- **E1984:** [Decree 1413, Electoral Law of 26 March 1984](https://docs.nicaragua.justia.com/nacionales/decretos-ley/ley-electoral-mar-28-1984.pdf); [Decree 1472 amendments](https://docs.nicaragua.justia.com/nacionales/decretos-ley/reformas-a-la-ley-electoral-jul-20-1984.pdf).
- **OAS1990:** OAS, [*Observación electoral en Nicaragua: elecciones generales de 1990*](https://www.oas.org/sap/publications/1990/moe/nicaragua/pbl_00_1990_spa.pdf), including the 1984 results, party competition, CSE composition and operation, and the later electoral reforms.

### 1987 Constitution and statutes through 1998

- **C1987:** Asamblea Nacional, [1987 Constitution](http://legislacion.asamblea.gob.ni/normaweb.nsf/bbe90a5bb646d50906257265005d21f8/8339762d0f427a1c062573080055fa46).
- **A1987-28:** Asamblea Nacional, [Law 28, Caribbean regional autonomy](http://legislacion.asamblea.gob.ni/normaweb.nsf/($All)/9F88A9114C4CA12F062570A100578099?OpenDocument), screened as subnational.
- **E1988-43:** Asamblea Nacional, [Law 43, Electoral Law](http://legislacion.asamblea.gob.ni/normaweb.nsf/9e314815a08d4a6206257265005d21f9/6e4436160fcd9f56062570a60064a123?OpenDocument).
- **E1988-44:** RESDAL primary text, [Law 44, Emergency Law](https://www.resdal.org/caeef-resdal/assets/nicaragua----ley-no-44,-ley-de--emergencia.pdf).
- **A1988-49:** IFRC primary text, [Law 49, Amparo](https://www.ifrc.org/docs/IDRL/Nicaragua/Ley_de_Amparo_y_reformas.pdf).
- **E1989-56:** [Law 56, electoral reforms published 25 April 1989](https://docs.nicaragua.justia.com/nacionales/leyes/reformas-a-la-ley-electoral-apr-25-1989.pdf).
- **M1989-57:** [Law 57, General Media and Social Communication Law](https://docs.nicaragua.justia.com/nacionales/leyes/ley-general-sobre-los-medios-y-la-comunicacion-social-apr-27-1989.pdf); [Law 64 amendments](https://nicaragua.justia.com/nacionales/leyes/reformas-a-la-ley-general-sobre-los-medios-y-comunicacion-social-oct-26-1989/gdoc/).
- **C1990:** Asamblea Nacional, [constitutional reform for the 25 February 1990 election](http://legislacion.asamblea.gob.ni/normaweb.nsf/($All)/750E20D0698FEB21062577C2006A3D0A?OpenDocument).
- **I1990-83:** [Law 83, Immunity](https://www2.congreso.gob.pe/sicr/cendocbib/con5_uibd.nsf/0FF5ACADF3D03E7A052581B5005BED62/$FILE/ley_83_inmunidad_Nicaragua.pdf).
- **E1990-96:** [Law 96, electoral reform](https://nicaragua.justia.com/nacionales/leyes/ley-de-reforma-a-la-ley-electoral-may-22-1990/gdoc/).
- **I1990-110:** Asamblea Digesto, [Law 110, immunity reform](https://digesto.asamblea.gob.ni/consultas/util/pdf.php?type=rdd&rdd=2frltan3wvY%3D).
- **E1991-138:** [Law 138, addition to the Electoral Law](https://nicaragua.justia.com/nacionales/leyes/ley-que-adiciona-a-la-ley-electoral-dec-24-1991/gdoc/).
- **A1994-173:** [Law 173, amendment-procedure reform published 6 September 1994](https://www.leybook.com/doc/4786), reviewed as routine procedure.
- **C1995-192:** [Law 192, 1995 constitutional reform](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1995_ley192).
- **C1995-199:** [Law 199, implementation framework](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_1995_ley199).
- **A1995-205:** [Law 205, amparo reform](https://docs.nicaragua.justia.com/static/pdf-js/web/index.html?file=/nacionales/leyes/ley-de-reforma-a-los-articulos-6-y-51-de-la-ley-de-amparo-nov-30-1995.pdf).
- **E1996-211:** Georgetown PDBA primary text, [Law 211, 1996 Electoral Law](https://pdba.georgetown.edu/Electoral/Nica/ley1996.html).
- **PDDH1996-212:** [Law 212, Procuraduría for the Defence of Human Rights](https://docs.nicaragua.justia.com/static/pdf-js/web/index.html?file=/nacionales/leyes/ley-de-la-procuraduria-para-la-defensa-de-los-derechos-humanos-jan-10-1996.pdf).
- **E1997-266:** Georgetown PDBA, [Law 266, Caribbean regional electoral reform](https://pdba.georgetown.edu/Electoral/Nica/ley1997.html), screened as subnational.
- **I1997-269:** Asamblea Nacional, [Law 269, Citizen Initiative](http://legislacion.asamblea.gob.ni/normaweb.nsf/b34f77cd9d23625e06257265005d21fa/3c75c7e3bfd429df062570a100577905?OpenDocument).
- **J1998-260:** Asamblea Nacional, [Law 260, Organic Judiciary Law](http://legislacion.asamblea.gob.ni/normaweb.nsf/9e314815a08d4a6206257265005d21f9/05386fad7049367606258a5f00595e33?OpenDocument).
- **X1998-290:** OAS, [Law 290, Executive Organization, Competence and Procedures](https://www.oas.org/juridico/spanish/mesicic2_nic_anexo21.pdf).

### 2000–2010 legal instruments and operation

- **C2000-330:** Asamblea Nacional, [Law 330, constitutional reform](http://legislacion.asamblea.gob.ni/normaweb.nsf/9e314815a08d4a6206257265005d21f9/e2f88797af88d2f6062571b100511276?OpenDocument).
- **E2000-331:** Asamblea Nacional, [Law 331, Electoral Law](http://legislacion.asamblea.gob.ni/normaweb.nsf/9e314815a08d4a6206257265005d21f9/7328efceee3f756b062586ce0075bebe?OpenDocument).
- **MP2000-346:** OAS, [Law 346, Organic Public Ministry](http://www.oas.org/juridico/spanish/mesicic3_nic_ley346.pdf).
- **CA2000-350:** Asamblea Nacional, [Law 350, administrative-review jurisdiction](http://legislacion.asamblea.gob.ni/normaweb.nsf/b34f77cd9d23625e06257265005d21fa/b28d19ba95038708062572440064b575?OpenDocument).
- **C2001-361:** [Law 361, Contraloría reform](https://www.leybook.com/doc/713/pdf).
- **PG2001-411:** OAS, [Law 411, Organic Procuraduría General](http://www.oas.org/juridico/spanish/mesicic2_nic_anexo10.pdf).
- **PR2002-438:** OAS, [Law 438, Public-Servant Probity](https://www.oas.org/juridico/spanish/mesicic2_nic_anexo22.pdf).
- **PC2003-475:** Asamblea Nacional, [Law 475, Citizen Participation](http://legislacion.asamblea.gob.ni/normaweb.nsf/9e314815a08d4a6206257265005d21f9/3b43a114a8413a1f0625872f007716bd?OpenDocument).
- **C2004-490:** [Law 490, treaty-consent reform](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_2004).
- **C2005-520:** [Law 520, legislative/executive checking reform](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_2005_ley520).
- **C2005-521:** Asamblea Nacional, [Law 521, Article 140 reform](http://legislacion.asamblea.gob.ni/normaweb.nsf/b34f77cd9d23625e06257265005d21fa/ceccb0178450825e062570a10058505b?OpenDocument).
- **C2005-527:** [Law 527, press-import and military-jurisdiction reform](https://www.enriquebolanos.org/articulo/reforma_constitucion_nicaragua_2005_ley527), excluded as rights/ordinary jurisdiction.
- **CJ2005-501:** OAS, [Law 501, Judicial Career](http://www.oas.org/juridico/spanish/mesicic2_nic_anexo5.pdf).
- **C2005-558:** Georgetown PDBA, [Law 558, implementation suspension](https://pdba.georgetown.edu/Constitutions/Nica/leymarco2005.html).
- **L2006-606:** Asamblea Nacional, [Law 606, Organic Legislative Power](https://pdba.georgetown.edu/Legislative/Nica/NicaLey_org.pdf), including its 29 December 2006 publication and later official-gazette record.
- **C2007-610:** [Law 610, further implementation suspension](https://nicaragua.justia.com/nacionales/leyes/ley-de-reforma-a-la-ley-no-558-ley-marco-para-la-estabilidad-y-gobernabilidad-del-pais-jan-19-2007/gdoc/).
- **X2007-612:** [Law 612, amendment to Law 290 on the executive](https://dpej.rae.es/eli/ni/l/2013/02/13/290), with the official consolidation recording the 2007 reform.
- **I2007-621:** Banco Central, [Law 621, Access to Public Information](https://www.bcn.gob.ni/sites/default/files/Ley_621.pdf).
- **A2008-643:** [Law 643, Amparo reform](https://www.leybook.com/doc/1142).
- **CSJ2008:** Asamblea Nacional, [Supreme Court certification of 20 February 2008 declaring Laws 558 and 610 unconstitutional](http://legislacion.asamblea.gob.ni/normaweb.nsf/bbe90a5bb646d50906257265005d21f8/a24828a7a0cd64e606258363005f5a7f?OpenDocument).
- **RAT2008:** INEJ, [*Parlamentarización del sistema político nicaragüense*](https://inej.net/wp-content/uploads/2026/05/Parlamentarizaciyn-del-Sistema-Polytico-nicaragyense-2008.pdf.pdf), documenting ministerial and ambassadorial submissions for ratification under the restored checking rule.
- **C2009-681:** OAS, [Law 681, Organic Contraloría](https://www.oas.org/juridico/spanish/mesicic3_nic_ley681.pdf).
- **CSJ2009-504:** Corte Suprema de Justicia, Sentencia 504 of 19 October 2009, identified and reproduced in the OAS's [Article 20 foundational record](http://scm.oas.org/pdfs/2019/CP40741SFUNDAMENTOSNICARAGUA.pdf); CIDH's [contemporaneous 2010 review](https://www.corteidh.or.cr/tablas/29333.pdf) supplies the institutional record.
- **D2010-3:** [Decree 3-2010, extension of judicial/electoral and checking-office tenure](https://www.itanica.org/itanica/documenti/DECRETO%20NO.%203-2010.pdf); the Supreme Court's response is in [La Gaceta 9 of 17 January 2011](https://digesto.asamblea.gob.ni/consultas/util/pdf.php?type=rdd&rdd=L0IiC4VhNWo%3D).
- **C2010-TEXT:** ACE, [2010 consolidated constitutional publication](https://aceproject.org/ero-en/regions/americas/NI/constitucion/nicaragua-constitucion-politica-de-la-republica-2010/at_download/file), showing no new amendment.

### 2011–2019 legal instruments and operation

- **PG2011-744:** [Law 744, addition of Article 15 bis to Law 411](https://nicaragua.justia.com/nacionales/leyes/), identified in the official index and read with PG2001-411.
- **E2012-790:** Asamblea Nacional, [Law 790, Electoral Law reform](http://legislacion.asamblea.gob.ni/Normaweb.nsf/4c9d05860ddef1c50625725e0051e506/3a4008061c4902f706257a100074cc9f); [candidate-list text and alternation](https://www.leybook.com/doc/16226).
- **L2012-824:** Asamblea Nacional, [Law 824, Organic Legislative Power reform](http://legislacion.asamblea.gob.ni/normaweb.nsf/b92aaea87dac762406257265005d21f7/7d8c7bcd03f2753f06257afc006df39a?OpenDocument).
- **A2013-831:** [Law 831, Amparo reform including habeas data](https://www.leybook.com/doc/1392).
- **C2014-854:** Asamblea Nacional, [Law 854, constitutional reform](http://legislacion.asamblea.gob.ni/normaweb.nsf/b92aaea87dac762406257265005d21f7/a0c959ffe15fdf4906257c7e0059f947?OpenDocument).
- **L2014-888:** Asamblea Nacional, [Law 888, Organic Legislative Power reform](http://legislacion.asamblea.gob.ni/normaweb.nsf/b92aaea87dac762406257265005d21f7/b906ba74501216d406257d9c007f7216?OpenDocument).
- **CSE2014:** Asamblea Nacional, [election and swearing-in of seven CSE magistrates and three substitutes on 9 April 2014](https://noticias.asamblea.gob.ni/asamblea-nacional-elige-a-funcionarios-del-cse/).
- **PDDH2015-906:** Asamblea Nacional, [Law 906, Procuraduría for the Defence of Human Rights](http://legislacion.asamblea.gob.ni/normaweb.nsf/3133c0d121ea3897062568a1005e0f89/2a1587648333b5d606258a75006d7b52?OpenDocument).
- **A2016-926:** [Law 926, Caribbean autonomy reform](https://www.leybook.com/doc/18120), screened as subnational.
- **E2017-958:** [Law 958, Electoral Law reform](https://www.leybook.com/doc/5331).
- **J2018-983:** [Law 983, Constitutional Justice](https://dpej.rae.es/eli/ni/l/2018/12/11/983).
- **M2018-977:** [Law 977, money-laundering and terrorism financing](https://www.leybook.com/doc/23587), screened as criminal/financial regulation.

### Structural corroboration

- **OP1963:** A1962 itself supplies the transitional 1963 tribunal and election rule; its actual commencement is recorded in the official legal text.
- **CEJIL2017:** CEJIL, [*Nicaragua: ¿Cómo se reformó la institucionalidad para concentrar el poder?*](https://cejil.org/wp-content/uploads/pdfs/informe_cejil_sobre_nicaragua_-_derechos_politicos.pdf), documenting the 2000 expansion and party allocation of the CSE, Supreme Court and Contraloría, and the 2014 appointments.
- **Q2002-2006:** Biblioteca Enrique Bolaños, [*Quién es quién en la Asamblea Nacional 2002–2006*](https://www.enriquebolanos.org/media/publicacion/Qui%C3%A9n_es_qui%C3%A9n_en_la_Asamblea_Nacional_2002-2006_Final.pdf), documenting ex officio deputies under Article 133.
- **OAS2011:** European Union/OAS, [final report on the 2011 general elections](https://aceproject.org/ero-en/regions/americas/NI/nicaragua-eo-reports/nicaragua-informe-final-elecciones-generales-del-6), used only to corroborate operation of Article 133 and the continuity judgment, never to decide an election's political meaning.
- **PARITY2012:** International IDEA, [*La apuesta por la paridad*](https://www.idea.int/sites/default/files/publications/la-apuesta-por-la-paridad.pdf), used to evaluate the 2012 rule without treating candidate access as automatic dimension (b).

## 4. Accepted formal-event ledger

“Non-event” means no CCP constitutional event, not absence of a qualifying statute. Multiple qualifying acts in a year collapse into one annual ID.

| ID | Year | CCP status | Formal act and qualifying national content | Sources |
|---|---:|---|---|---|
| RC-NIC-01 | 1948 | new, 725 | Replacement Constitution: direct national selection, six-year presidency, succession, emergency authority, and judicial/legislative checks. | CCP-CHRON/CONTENT; C1948 |
| RC-NIC-02 | 1950 | new, 726 | Replacement Constitution: national suffrage and selection, minority representation, six-year presidency, emergency and judicial authority. | CCP-CHRON/CONTENT; C1950 |
| RC-NIC-03 | 1955 | amendment, 3649 | Article 116 prohibited communist/similar and international parties and barred their members from public functions; Article 127 allocated national congressional seats and Article 214 Supreme Court seats. | CCP-CHRON/CONTENT; A1955 |
| RC-NIC-04 | 1959 | amendment, 3650 | Decree 438 prohibited election to the immediately following presidential term and restricted relatives and specified officials, directly changing executive tenure/eligibility. | CCP-CHRON/CONTENT; A1959 |
| RC-NIC-05 | 1962 | amendment, 1526 | Decree 688 created a fourth, Electoral Power; replaced fixed national majority/minority allocation with regional proportional selection and four-year terms; amended the Electoral Law and created the 1963 tribunal. | CCP-CHRON/CONTENT; A1962 |
| RC-NIC-06 | 1966 | amendment, 3651 | Decree 1189 introduced two vice presidents, five-year executive/legislative terms, impeachment and electoral-body rules; Decree 1190 is excluded as education policy. | CCP-CHRON/CONTENT; A1966 |
| RC-NIC-07 | 1971 | amendment, 3652 | Decree 1818 changed electoral-body composition, party access, and constituent selection; Decree 1914 dissolved Congress, prescribed Constituent selection, created the three-member executive Junta, and allocated interim legislative authority. | CCP-CHRON/CONTENT; A1971-1818; A1971-1914 |
| RC-NIC-08 | 1972 | non-event | Constituent Decree established the Junta's three members and selection, replacing the directly elected national executive from 1 May. | J1972 |
| RC-NIC-09 | 1974 | new, 727 | Replacement Constitution restored a single presidency with a six-year/no-immediate-succession rule, direct national legislative selection, interpellation/investigation, and judicial/electoral checks. | CCP-CHRON/CONTENT; C1974 |
| RC-NIC-10 | 1979 | suspension, 1527 | Fundamental Statute repealed the prior order, dissolved Congress/courts, assigned Junta executive and shared legislative authority, and recognized political organization; the companion rights statute expressly protected parties, electoral participation, and public-office access. | CCP-CHRON/CONTENT; R1979; P1983-REVIEW |
| RC-NIC-11 | 1980 | non-event | Decree 374 replaced Council membership and apportioned it among political parties, popular, labour, professional, military and private organizations, directly changing national representation and checking authority. | R374; ICJ1980 |
| RC-NIC-12 | 1981 | non-event | Decree 625 created the national Contraloría/control system; Decree 812 allocated economic/social emergency powers. | CGR625; R812 |
| RC-NIC-13 | 1982 | non-event | Decree 996 established a general national emergency framework and allocation of emergency authority. | R996 |
| RC-NIC-14 | 1983 | non-event | Decree 1312 regulated national party constitution, rights, authorization, suspension and cancellation. | P1983; P1983-REVIEW |
| RC-NIC-15 | 1984 | non-event | Decree 1413 supplied national presidential/vice-presidential/Assembly elections, party competition, and the Supreme Electoral Council; Decree 1472 adjusted those bodies. | E1984; OAS1990 |
| RC-NIC-16 | 1987 | new, 730 | Replacement Constitution restored direct national Assembly/presidential selection, a six-year/no-immediate-succession rule, and national judicial/electoral/legislative checks. Law 28 is separately excluded as regional autonomy. | CCP-CHRON/CONTENT; C1987; A1987-28 |
| RC-NIC-17 | 1988 | non-event | Law 43 replaced national electoral/party rules; Law 44 allocated emergency powers; Law 49 created general inconstitutionality review and amparo/exhibición procedures. | E1988-43; E1988-44; A1988-49 |
| RC-NIC-18 | 1989 | non-event | Law 56 substantively changed national electoral/party administration; Law 57 and Law 64 changed national media/electoral-competition rules. | E1989-56; M1989-57; OAS1990 |
| RC-NIC-19 | 1990 | non-event | Constitutional reform advanced the national election; Law 83 and Law 110 regulated national official immunity/removal; Law 96 changed national electoral/candidacy rules. | C1990; I1990-83; E1990-96; I1990-110 |
| RC-NIC-20 | 1991 | non-event | Law 138 substantively supplemented national electoral/candidacy and party rules. | E1991-138 |
| RC-NIC-21 | 1995 | amendment, 731 | Law 192 changed five-year executive/legislative tenure and immediate-succession restrictions, judicial/electoral/Contraloría appointments, and national checks; Law 199 implemented those allocations; Law 205 changed amparo jurisdiction and excluded electoral decisions. | CCP-CHRON/CONTENT; C1995-192; C1995-199; A1995-205 |
| RC-NIC-22 | 1996 | non-event | Law 211 replaced the Electoral Law, including national selection, party registration, campaign finance and CSE authority; Law 212 created an independent national human-rights Procurator. | E1996-211; PDDH1996-212 |
| RC-NIC-23 | 1997 | non-event | Law 269 created national citizen legislative-initiative access. Law 266 is excluded as Caribbean regional electoral administration. | I1997-269; E1997-266 |
| RC-NIC-24 | 1998 | non-event | Law 260 reorganized national judicial appointment, tenure, administration and review; Law 290 allocated executive organization, appointment and decision authority. | J1998-260; X1998-290 |
| RC-NIC-25 | 2000 | amendment, 733 | Law 330 changed presidential selection thresholds, legislative ex officio membership, immunity, CSE/CSJ/Contraloría composition and appointment, and party-cancellation thresholds; Law 331 replaced the Electoral Law; Law 346 created the independent Public Ministry; Law 350 created national administrative review. | CCP-CHRON/CONTENT; C2000-330; E2000-331; MP2000-346; CA2000-350 |
| RC-NIC-26 | 2001 | non-event | Law 361 strengthened national audit and control; Law 411 organized the Procuraduría General's national representation and checking functions. Law 406 is excluded as ordinary criminal procedure. | C2001-361; PG2001-411 |
| RC-NIC-27 | 2002 | non-event | Law 438 created a national probity, declaration, investigation and responsibility framework for senior officials including the president, ministers and legislators. | PR2002-438 |
| RC-NIC-28 | 2003 | non-event | Law 475 created general national citizen-initiative, consultation and participation mechanisms, replacing Law 269. Municipal transfer and communal-property statutes are excluded. | PC2003-475 |
| RC-NIC-29 | 2004 | amendment, 4337 | Law 490 eliminated treaty approval by omission and required affirmative legislative approval, directly changing treaty-consent checking. | CCP-CHRON/CONTENT; C2004-490 |
| RC-NIC-30 | 2005 | amendment, 2684 | Laws 520–521 expanded legislative ratification, removal, appointment and veto checking; Law 501 created national judicial appointment/evaluation/discipline and administration. Law 558 deferred that reform and is included in this annual collapse; Law 527 is excluded as press/tax and ordinary military-jurisdiction content. | CCP-CHRON/CONTENT; C2005-520; C2005-521; CJ2005-501; C2005-558; C2005-527 |
| RC-NIC-31 | 2006 | non-event | Law 606, first published 29 December, codified legislative organization, member tenure/removal, investigative commissions, treaty consent and national checking. | L2006-606 |
| RC-NIC-32 | 2007 | amendment excluded; separate statutes accepted | Law 610 is excluded as a further deferral of the 2005 allocation, not a new general rule. Law 612 substantively revised executive appointment/authority; Law 621 created national information-access and review obligations across all powers. | CCP-CHRON/CONTENT; C2007-610; X2007-612; I2007-621 |
| RC-NIC-33 | 2008 | non-event | Law 643 revised inconstitutionality, amparo, exhibición and conflict-of-power procedures and sanctions. | A2008-643 |
| RC-NIC-34 | 2009 | non-event | Law 681 replaced the Contraloría framework with national audit, information, responsibility and enforcement powers. | C2009-681 |
| RC-NIC-35 | 2010 | amendment excluded; separate act accepted | The consolidated constitutional publication supplied no new amendment. Decree 3-2010 independently extended the tenure of judicial/electoral and checking officers pending Assembly selection, directly changing national tenure and checking allocation. | CCP-CHRON/CONTENT; C2010-TEXT; D2010-3 |
| RC-NIC-36 | 2011 | non-event | Law 744 added Article 15 bis to the Procuraduría framework, changing national checking representation and authority. | PG2011-744; PG2001-411 |
| RC-NIC-37 | 2012 | non-event | Law 790 changed national party registration, list composition, campaign/electoral rules and candidate access; Law 824 revised legislative organization and checking. | E2012-790; L2012-824 |
| RC-NIC-38 | 2013 | non-event | Law 831 revised constitutional review and introduced habeas data, changing national judicial checking. Law 839 is excluded as energy policy. | A2013-831 |
| RC-NIC-39 | 2014 | amendment, 4312 | Law 854 removed immediate/relative presidential re-eligibility restrictions and changed presidential/legislative/judicial/electoral appointment, tenure and checking; Law 888 revised legislative organization and checking. | CCP-CHRON/CONTENT; C2014-854; L2014-888; CSE2014 |
| RC-NIC-40 | 2015 | non-event | Law 906 replaced the Procuraduría framework with an independent national human-rights ombudsman and investigation/oversight authority. | PDDH2015-906 |
| RC-NIC-41 | 2017 | non-event | Law 958 revised national electoral financing and administration. Law 926 is excluded as Caribbean regional autonomy. | E2017-958; A2016-926 |
| RC-NIC-42 | 2018 | non-event | Law 983 replaced constitutional-justice rules, including inconstitutionality, omission, power conflicts, amparo and habeas data. Law 977 is excluded as criminal/financial regulation. | J2018-983; M2018-977 |

## 5. Complete CCP disposition (18/18)

1. **1948 new, 725:** accepted, RC-NIC-01, replacement national constitution [C1948].
2. **1950 new, 726:** accepted, RC-NIC-02 [C1950].
3. **1955 amendment, 3649:** accepted, RC-NIC-03, through party prohibition and national officer allocation [A1955].
4. **1959 amendment, 3650:** accepted, RC-NIC-04, through presidential eligibility [A1959].
5. **1962 amendment, 1526:** accepted, RC-NIC-05, through the Electoral Power, representation, tenure and electoral statutes [A1962].
6. **1966 amendment, 3651:** accepted in part, RC-NIC-06, through executive/legislative tenure, succession and checking; education is excluded [A1966].
7. **1971 amendment, 3652:** accepted, RC-NIC-07, through electoral and interim executive/legislative changes [A1971-1818; A1971-1914].
8. **1974 new, 727:** accepted, RC-NIC-09 [C1974].
9. **1979 suspension, 1527:** accepted, RC-NIC-10, through repeal, dissolution, interim allocation and party rights [R1979].
10. **1987 new, 730:** accepted, RC-NIC-16 [C1987].
11. **1994 amendment, 3653:** **excluded.** Law 173 concerns amendment procedure and does not directly change national political access or authority; it was published only by the Assembly President. No separate qualifying 1994 act was established [A1994-173].
12. **1995 amendment, 731:** accepted, RC-NIC-21 [C1995-192].
13. **2000 amendment, 733:** accepted, RC-NIC-25 [C2000-330].
14. **2004 amendment, 4337:** accepted, RC-NIC-29, through affirmative treaty consent [C2004-490].
15. **2005 amendment, 2684:** accepted in part, RC-NIC-30, through Laws 520–521 and 501. Law 527 is excluded separately [C2005-520; CJ2005-501].
16. **2007 amendment, 3786:** **excluded as a CCP amendment; accepted through separate statutes**, RC-NIC-32. Law 610 merely further defers Law 520 and creates no new general national rule; Laws 612 and 621 independently qualify [C2007-610; X2007-612; I2007-621].
17. **2010 amendment, 4338:** **excluded as a CCP amendment; accepted through a separate act**, RC-NIC-35. The consolidated-text publication is not an amendment; Decree 3-2010 independently changes national tenure [C2010-TEXT; D2010-3].
18. **2014 amendment, 4312:** accepted, RC-NIC-39 [C2014-854].

All remaining chronology years are covered non-events. Their statutory screening produced the non-CCP acts above and the rejections below; no non-event was treated as proof of absence.

## 6. Additional non-CCP candidates and rejected formal acts

- **1945–1947:** the 1939 order is baseline. The 1947 presidential succession and political contest operated existing rules rather than creating a new general national act [C1939].
- **1948–1954:** the 1948–1950 replacement orders and ordinary succession/election administration were screened. No additional qualifying electoral, party-finance, judicial, emergency or parliamentary act was established beyond the ledger [C1948; C1950].
- **1955–1961:** the 1955 party prohibition is formal. The 1959 eligibility rule qualifies, but 1960–1961 budget transfers and routine administration do not. The 1959 reform of judicial organization/amparo supplies no demonstrated general new national allocation beyond the 1962 act [A1955; A1959; A1962].
- **1966:** Decree 1190 (education) and university autonomy/finance are excluded; Decree 1189's executive/legislative and electoral components qualify [A1966].
- **1971–1973:** municipal changes are excluded. The 1972 Constituent act independently qualifies [A1971-1914; J1972].
- **1979–1981:** economic expropriation, agrarian reform, nationality and ordinary security administration are excluded. The 1980 Council and 1981 Contraloría/emergency acts are included [R1979; CGR625; R812].
- **1983–1986:** the party-law debate and the 1982 emergency were reviewed. Law 1312 is accepted in 1983; no qualifying new general act was established for 1985–1986 [P1983-REVIEW; R996].
- **1987–1989:** Law 28 and municipal statutes are subnational. Law 49 is constitutional adjudication rather than routine procedure; the media and electoral changes are assessed on actual national content [A1987-28; A1988-49; E1989-56].
- **1990–1994:** the 1990 immunity and electoral statutes qualify; 1991 Law 138 qualifies. Law 152 (citizen identification), nationality/aliens, municipal boundaries and ordinary administration are excluded. Law 173's amendment procedure is the only 1994 CCP candidate and is rejected [I1990-83; E1991-138; A1994-173].
- **1995–1999:** Law 205 is a direct adjudication change, not a general rights exclusion. Law 266 is regional; Law 269 is national access. Law 261 and other municipal reforms are excluded. No qualifying 1999 act was established [A1995-205; E1997-266; I1997-269].
- **1998–2001:** Law 337 (ministry inventory), routine civil-service administration, professional regulation, ordinary criminal procedure and budget acts are excluded. Laws 260, 290, 330, 331, 346, 350, 361 and 411 qualify on national authority/checking [J1998-260; X1998-290; C2000-330; MP2000-346; CA2000-350; C2001-361; PG2001-411].
- **2002–2004:** Law 438 is a specific national accountability mechanism. Municipal transfer/budget rules and communal property are excluded. Law 501 is dated by its January 2005 publication, not its 2004 approval [PR2002-438; PC2003-475; C2004-490; CJ2005-501].
- **2005–2007:** Law 527 is excluded as press-import/tax and ordinary military jurisdiction. Law 558 and Law 610 are recorded for the authority-allocation chronology, with the 2005 annual collapse; Law 610 adds only another deferral and no new rule. Police, civil-service, identification and ordinary public-administration statutes are excluded [C2005-527; C2005-558; C2007-610; X2007-612].
- **2008–2010:** the 2008 Code of Criminal Procedure and rights/equality statutes are excluded. The 2009 Citizen Power councils are advisory organization, not a new allocation of national governing authority. Law 705/732 (defence/central banking) and routine security administration are excluded [A2008-643; C2009-681; D2010-3].
- **2011–2013:** data-protection, health careers, energy, canal, family and ordinary judicial/criminal-procedure statutes are excluded. Laws 744, 790, 824 and 831 qualify directly [PG2011-744; E2012-790; L2012-824; A2013-831].
- **2014–2016:** casino/gaming and investment-promotion statutes are excluded. Law 926 is subnational. The 2014 constitutional/legislative reforms and the 2015 ombudsman qualify [C2014-854; L2014-888; PDDH2015-906; A2016-926].
- **2017–2019:** Law 958 changes general electoral finance/administration and qualifies; Laws 976–977 concern financial investigation and criminal policy and are excluded. Law 1004 concerns electricity, and no qualifying national political act was established for 2019 [E2017-958; M2018-977; J2018-983].
- **Elections, appointments and court judgments:** where they merely implement existing rules they remain zero for RegimeChange. The 2009 continuity judgment is used as a structural legal anchor, not as a new general statute. Failed constitutional/electoral proposals are excluded.

## 7. Accepted structural episodes

### PS-NIC-01 — 1963: operative Electoral Power and regional representation

- **Process interval:** 26 May 1962 through the 1963 national election.
- **Effective pair:** (a) and (b), both operative by 1963; difference 0. **Principal year: 1963.**
- **(a) Electoral separation/checking:** Decree 688 made the Electoral Power a fourth organ and supplied its composition, appointment and adjudication rules. A transitional Supreme Electoral Tribunal was constituted for the 1963 election and administered that process [A1962; OP1963]. This was actual institutional operation, not merely a constitutional label.
- **(b) Territorial/independent representation:** Article 127 replaced fixed national majority/minority seats with direct regional constituencies and quotient allocation. The 1963 election administered those new territorial rules [A1962; OP1963]. This is a changed representative relationship, not a seat-count inference.
- **Direction:** mixed-positive institutional differentiation and more direct territorial representation. **Confidence: medium-high.** **Alternative principal year: 1962** if review treats the tribunal's legal commencement as sufficient; 1963 is retained because the protocol prioritizes administered operation.

### PS-NIC-02 — 1972: collegial executive and loss of direct continuity control

- **Process interval:** 3 September 1971–1 May 1972.
- **Effective pair:** (a) and (d), both 1972; difference 0. **Principal year: 1972.**
- **(a) Interim authority:** Decree 1914 dissolved Congress, transferred ordinary legislation to the Constituent Assembly and established a three-member executive with equal powers. The Assembly selected the Junta, which began governing on 1 May [A1971-1914; J1972].
- **(d) Control of rulers:** the same order replaced the directly elected presidency and its electoral continuity mechanism with an Assembly-selected executive ending on a constitutionally specified transition. The actual transfer demonstrates that this was operative. This is a separate loss of electoral control, not a relabelling of legislative concentration [A1971-1914; J1972].
- **Direction:** negative direct electoral accountability with a negotiated interim allocation. **Confidence: medium-high.** **Alternative:** zero if the executive change is viewed only as selection; the accepted reading uses the independent removal of direct electoral continuity.

### PS-NIC-03 — 1974: restored national checks and presidential electoral control

- **Process interval:** constituent approval on 14 March, publication on 24 April, election in September, and commencement on 1 December 1974.
- **Effective pair:** (a) and (d), both 1974; difference 0. **Principal year: 1974.**
- **(a) Legislative/judicial checking:** the 1974 text gave Congress ministerial interpellation and executive/autonomous-body investigation and retained separate judicial/electoral institutions. The new bicameral order operated after the election and installation [C1974].
- **(d) Electoral control of rulers:** the single presidency returned with a six-year term and a prohibition on election after service in the preceding period. The September election and 1 December presidential transfer implemented that continuity rule [C1974].
- **Direction:** positive restoration of checking and electoral continuity within the negotiated order. **Confidence: medium-high.** This is a new restoration after PS-NIC-02, not persistence of the interim Junta.

### PS-NIC-04 — 1980: Junta concentration and restored party competition

- **Process interval:** 20–21 August 1979–4 May 1980.
- **Effective pair:** (a) 1979 and (b) 1980; difference 1 year. **Principal year: 1980.**
- **(a) Concentration and allocation of authority:** the Fundamental Statute dissolved the old Congress and courts and gave the Junta executive and shared legislative authority and judicial appointment. The Junta issued the new order and appointed the new institutions in 1979 [R1979].
- **(b) Independence of representation through party competition:** the Statute removed the special minority-party framework and the rights statute guaranteed party organization and electoral/public-office participation, ending the 1955 prohibition on communist and similar parties. Political parties across the spectrum actually operated and were represented in the Council installed on 4 May 1980 [R1979; P1983-REVIEW; ICJ1980].
- **Direction:** concentrated interim authority alongside restored lawful opposition access. **Confidence: high.** The party dimension is documented by actual organization and Council participation, not by an ideological rating.

### PS-NIC-05 — 1984: independent electoral administration and restored direct representation

- **Process interval:** Decree 1413 of 26 March through the 4 November election; the Assembly installed on 9 January 1985.
- **Effective pair:** (a) and (b), both 1984; difference 0. **Principal year: 1984.**
- **(a) Electoral administration/checking:** Decree 1413 created the CSE's national organization, adjudication and administration. Magistrates were selected and the CSE administered the 1984 process, including party lists and regional/local bodies [E1984; OAS1990]. This transferred durable administration out of the Junta's interim framework.
- **(b) Direct national representation:** the law restored direct election of president, vice president and Assembly in place of the appointed corporatist Council of State. The election occurred on 4 November and the Assembly installed on 9 January [E1984; OAS1990]. This is a change in selection, not seat arithmetic.
- **Direction:** positive independent electoral governance and direct representation. **Confidence: medium-high.** **Alternative principal year: 1985** if installation is required; the administered 1984 election itself supplies the operative evidence.

### PS-NIC-06 — 1988: presidential continuity control and operative constitutional review

- **Process interval:** 9 January 1987–20 December 1988.
- **Effective pair:** (d) 1987 and (a) 1988; difference 1 year. **Principal year: 1988.**
- **(d) Electoral control of rulers:** the 1987 Constitution established a six-year presidency and prohibited election after service in the preceding term and specified relatives. This self-executing capacity began with the constitutional order [C1987].
- **(a) Constitutional adjudication:** Law 49 supplied general inconstitutionality, amparo and exhibición procedures and the competent courts. The Supreme Court exercised this jurisdiction from the new framework; the certified 2008 inconstitutionality decision demonstrates the durable capacity, while earlier electoral litigation corroborates that the mechanism was operating [A1988-49; OAS1990; CSJ2008].
- **Direction:** strengthened formal continuity control and judicial checking. **Confidence: medium-high.** **Alternative principal year: 1987** if review treats the Constitution's own review as immediately operative; 1988 is retained to use the implemented Law 49 mechanism and avoid duplicating the 1984 representation change.

### PS-NIC-07 — 1995: checking/appointment reform and executive continuity restriction

- **Process interval:** 1 February–4 July 1995, with the first general-election cycle in 1996.
- **Effective pair:** (a) and (d), both 1995; difference 0. **Principal year: 1995.**
- **(a) Legislative and independent checking:** Law 192 required 60% Assembly support for Supreme Court, CSE and Contraloría appointments and expanded national reporting/oversight. The CSE took office under the new order on 4 July, and subsequent judicial and audit appointments used the revised procedure [C1995-192; OAS1990]. This is an operative allocation, not only text.
- **(d) Control of rulers:** the reform reduced the presidential/legislative term to five years and barred election after service in the preceding term and specified relatives. The restriction immediately changed legal capacity [C1995-192].
- **Direction:** strengthened appointment/checking and continuity control. **Confidence: high.** **Alternative principal year: 1996** if the first full election cycle is required; the CSE's July 1995 appointment already supplies institutional operation.

### PS-NIC-08 — 2001: expanded judicial/electoral bodies and ex officio representation

- **Process interval:** 19 January 2000 through installation of the 2002–2006 Assembly.
- **Effective pair:** (a) 2000 and (b) 2001; difference 1 year. **Principal year: 2001.**
- **(a) Judicial/electoral/checking reallocation:** Law 330 enlarged the Supreme Court from 12 to 16, the CSE from five to seven, and created a collegial Contraloría, with appointments and immediate assumption required within 60 days. Those appointments occurred and produced the new party-allocated bodies [C2000-330; CEJIL2017]. This is court/electoral-body packing, not a mere numerical change.
- **(b) Form of representation:** Article 133 automatically seated the outgoing president and vice president and the second-place presidential/vice-presidential candidates as Assembly members. Those ex officio positions supplemented direct constituencies with office-derived national representation and actually operated in the 2002–2006 Assembly [C2000-330; Q2002-2006]. This is not ordinary seat arithmetic because the legal representative relationship itself changed.
- **Direction:** negative/mixed: party-pact allocation of checking bodies and office-derived legislative influence. **Confidence: medium-high.** **Alternative principal year: 2000** if the immediate appointment/transition is accepted; 2001 is retained to document operation of both dimensions. **Alternative: zero** if ex officio membership is treated as composition alone; the accepted reading relies on its appointed, non-constituency character.

### PS-NIC-09 — 2009: delayed checking reform and removal of continuity prohibition

- **Process interval:** Law 520 of 2005, the 10 January 2008 judgment, and Sentencia 504 of 19 October 2009.
- **Effective pair:** (a) 2008 and (d) 2009; difference 1 year. **Principal year: 2009.**
- **(a) Legislative ratification/removal and appointment checks:** Law 520 expanded Assembly ratification/removal, appointment and veto powers. Laws 558 and 610 delayed operation until the Supreme Court invalidated them on 10 January 2008. The restored mechanism was used for ministerial and ambassadorial submissions for ratification [C2005-520; C2007-610; CSJ2008; RAT2008]. The effective year is therefore 2008, not 2005.
- **(d) Control of rulers:** Sentencia 504 declared the immediate presidential/related re-eligibility prohibition inapplicable, immediately changing legal capacity. The 2010 plenary treatment and 2011 registration corroborate implementation without supplying a new dimension [CSJ2009-504; OAS2011].
- **Direction:** strengthened legislative checking alongside weakened electoral continuity control. **Confidence: medium.** **Alternative: zero** if review finds the restored checking rule was never effectively used; RAT2008 is the operative record supporting retention. The 2009 judgment is used only once and is not carried into a further episode.

### PS-NIC-10 — 2014: removed continuity restriction and altered checking/appointment rules

- **Process interval:** 29 January–10 February 2014, with CSE appointment on 9 April and the 2016 presidential election as corroboration only.
- **Effective pair:** (a) and (d), both 2014; difference 0. **Principal year: 2014.**
- **(a) Altered checking and appointment allocation:** Law 854 changed the Assembly's qualified-majority requirements and the composition/selection of the Supreme Court, CSE and Contraloría and expanded executive decree authority. On 9 April, the Assembly elected seven CSE magistrates and three substitutes under the new framework; the 2014 Supreme Court appointments also implemented it [C2014-854; CSE2014; CEJIL2017].
- **(d) Control of rulers:** Article 147 removed the prohibition on immediate presidential re-election and relative restrictions, immediately restoring that legal capacity. The 2016 candidacy is corroboration only [C2014-854].
- **Direction:** weakened electoral continuity control and altered checking/appointment allocation. **Confidence: high.** **Alternative principal year: 2015** if a completed judicial-appointment cycle is required; the April 2014 CSE process and the self-executing eligibility change already establish both dimensions.

## 8. Rejected structural windows

- **1948–1954:** constitutional replacement alone did not demonstrate two effective dimensions. The 1950 succession was individual operation of an existing rule. Minority-representation formulas did not supply independent proof of a second dimension.
- **1955–1959:** the 1955 party ban supports (b), but the immediate-succession prohibition arrived only in 1959 (`1959-1955 = 4`), outside the window. Congressional/judicial allocation and seat arithmetic do not supply an independent (a); no accepted episode.
- **1962–1971 beyond PS-NIC-01:** the 1966 five-year rule supports (d), but it is four years after the 1962 representation/checking change and five years before the 1971 interim authority change. Education/university and municipal provisions supply no partner. PS-NIC-01 is used once, not rolled forward.
- **1972–1979:** PS-NIC-02 and PS-NIC-03 are distinct interim/restoration changes. The 1974 re-election under the restored rules is corroboration only. The 1979 concentration supplies (a) but the party-competition dimension became operative with the 1980 Council, so no additional 1979 principal-year episode is needed.
- **1980–1987:** PS-NIC-04 and PS-NIC-05 are retained. Emergency/economic administration and audit creation add (a) only; the 1987 presidential rule supplies (d) and pairs with the implemented 1988 review in PS-NIC-06. The 1987 Constitution is not counted as another episode merely because it restates representation.
- **1988–1994:** immunity/electoral and media changes remain (a) or technical administration. The 1994 amendment-procedure act supplies no different dimension, and no second dimension is inferred from the 1990 election.
- **1995–2000:** PS-NIC-07 is retained. Citizen initiative and the 1997 Caribbean statute do not create another national representation change; the 1998 executive/judicial framework is (a). PS-NIC-08 uses the distinct 2000 expansion and ex officio representation rather than treating those earlier changes as persistent stock.
- **2002–2008:** probity, treaty consent, citizen participation and judicial career rules supply only (a). Law 520 could not pair by promulgation in 2005 because Laws 558/610 delayed implementation; it becomes eligible only in 2008 and pairs with the new 2009 continuity change. Police, identification and routine administration supply no other dimension.
- **2009–2013:** the 2010 decree extends judicial/electoral tenure and supports only (a). The 2009 continuity judgment was already used in PS-NIC-09 and cannot be reused to create a separate 2010 episode. The 2012 50% candidate-list/alternation rule changes candidacy access but does not establish independence of representation; it therefore cannot pair with the 2010 extension. Laws 744, 790, 824 and 831 remain (a), and campaign/election-cost financing fails the permanent-party integration test for (c).
- **2014–2019:** PS-NIC-10 is retained. The 2015 ombudsman and 2018 constitutional-justice reform are repeated (a); 2016 autonomy is subnational; 2017 campaign/election financing is not durable permanent-party integration; 2018 money-laundering rules are criminal policy; and 2019 adds no distinct operative dimension. Persistence after 2014 is not another episode.

## 9. Annual-file construction and interpretation

The NIC rows in `data_clean/regime_structural.csv` use exactly `iso3,year,regime_change,structural_change,regime_event_id,structural_episode_id`, with `NIC` throughout and 75 ordered years. Flags are binary. Every zero has an empty corresponding ID. Formal IDs are sequential and appear only in formal positive years; structural IDs appear only in the ten principal years. Multiple acts in one year collapse into one annual RC ID. Structural one can coexist with formal zero (1963), and formal one can coexist with structural zero where no independent two-dimension pair is proven.

The definitive formal sequence is: 1948(01), 1950(02), 1955(03), 1959(04), 1962(05), 1966(06), 1971(07), 1972(08), 1974(09), 1979(10), 1980(11), 1981(12), 1982(13), 1983(14), 1984(15), 1987(16), 1988(17), 1989(18), 1990(19), 1991(20), 1995(21), 1996(22), 1997(23), 1998(24), 2000(25), 2001(26), 2002(27), 2003(28), 2004(29), 2005(30), 2006(31), 2007(32), 2008(33), 2009(34), 2010(35), 2011(36), 2012(37), 2013(38), 2014(39), 2015(40), 2017(41), 2018(42).

The structural IDs are **1963 (`PS-NIC-01`), 1972 (`PS-NIC-02`), 1974 (`PS-NIC-03`), 1980 (`PS-NIC-04`), 1984 (`PS-NIC-05`), 1988 (`PS-NIC-06`), 1995 (`PS-NIC-07`), 2001 (`PS-NIC-08`), 2009 (`PS-NIC-09`), and 2014 (`PS-NIC-10`)**. Each effective pair satisfies `end-start <= 2`; anchors and operative evidence are in §7. A formal one marks a new general national rule; a structural one marks the year the second effective dimension became operative. No economic performance, party label, incumbency, or electoral winner decided either variable, and persistence is never recoded annually.
