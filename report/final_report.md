---
title: "Antimicrobial resistance-associated genes and mutations in ten complete uropathogenic *Escherichia coli* genomes from postmenopausal women with recurrent urinary tract infection"
author: "Nainish"
date: "December 2026"
---

# Abstract

*Escherichia coli* is the leading cause of urinary tract infection (UTI) and one of the pathogens most often linked to deaths associated with antimicrobial resistance (AMR). This project asked which known AMR-associated genes and point mutations are detected in a small, coherent set of public *E. coli* genomes, and how their profiles differ. Ten complete hybrid-assembled genomes from BioProject PRJNA636382 (urine isolates from postmenopausal women with recurrent UTI, Dallas, Texas, 2017 to 2019) were checked with QUAST 5.3.0 and screened with NCBI AMRFinderPlus 4.2.7 (database 2026-10-29.1) using the *E. coli* organism setting. All ten assemblies were closed (2 to 5 replicons, 4.62 to 5.28 Mb). Seven isolates carried at least one acquired AMR gene (19 distinct genes in total), and three carried none. The most frequent acquired determinants were *blaTEM-1*, sulfonamide (*sul1*, *sul2*, *sul3*), trimethoprim (*dfrA*) and aminoglycoside genes, each in six isolates, almost all on plasmid contigs and often in arrangements typical of class 1 integrons and the *sul2-aph(3'')-Ib-aph(6)-Id* cluster. Five isolates, including the published ST131 and ST1193 isolates, carried combinations of *gyrA* and *parC* mutations that are associated with fluoroquinolone resistance, and two carried frameshifts in *nfsA*. No extended-spectrum beta-lactamase, carbapenemase or plasmid-mediated quinolone resistance gene was detected. These are genotype findings only: no susceptibility testing was reported for these isolates, so no isolate can be called resistant or susceptible.

# 1. Introduction

Antimicrobial resistance is a major global health problem. A systematic analysis estimated that bacterial AMR was directly responsible for about 1.27 million deaths in 2019, and *E. coli* was the pathogen linked to the most deaths attributable to resistance (Antimicrobial Resistance Collaborators, 2022). *E. coli* is also the most common cause of UTI, both uncomplicated and complicated (Flores-Mireles et al., 2015). Recurrent UTI is especially common in postmenopausal women, and the De Nisco and Zimmern groups in Dallas have studied this population, including bacteria that persist in the bladder wall (De Nisco et al., 2019).

*E. coli* acquires resistance in two broad ways (Poirel et al., 2018): it can gain whole resistance genes, often carried on plasmids, transposons and integrons that move between strains (Carattoli, 2013; Partridge et al., 2018), and it can accumulate point mutations in its own chromosomal genes, such as the quinolone targets *gyrA* and *parC* (Hooper and Jacoby, 2016). Whole-genome sequencing finds both kinds of determinant in one step, and curated tools such as NCBI AMRFinderPlus compare a genome against a reviewed reference catalogue of genes and mutations (Feldgarden et al., 2021).

Genome screening has a clear limit: finding a resistance gene does not prove that it is expressed or that the isolate would grow in the presence of the drug. A EUCAST subcommittee concluded that genotype-based prediction cannot yet replace phenotypic susceptibility testing for routine use (Ellington et al., 2017).

**Aim.** To describe which known AMR-associated genes and mutations are detected in a coherent group of ten public *E. coli* genomes from recurrent UTI, how these profiles differ between isolates, and how the observations compare with published work. The project deliberately reports genotype only.

# 2. Materials and methods

## 2.1 Dataset selection

Genomes were chosen with these criteria: organism recorded as *E. coli* in NCBI; a current GenBank (GCA) assembly; assembly level "Complete Genome", so plasmid genes are not split across contigs; all isolates from one BioProject and clinical setting; and BioSample metadata that report source, host, date and place. BioProject PRJNA636382 (University of Texas at Dallas and UT Southwestern) met all criteria, and all ten of its complete *E. coli* genomes were used (Table 1). Seven were described by Sharon et al. (2020). Three (EcPNK004, EcPNK006 and EcPF20) were added in 2021, and no publication was found for them. Metadata were taken from the NCBI Datasets v2 genome reports on 5 December 2026. None of the sources reports antimicrobial susceptibility testing (AST).

**Table 1.** Isolates analysed. ST and plasmid replicons are those reported by Sharon et al. (2020); "n.r." means not reported.

| ID | Strain | Assembly | BioSample | Collected | Replicons (contigs) | ST (published) |
|---|---|---|---|---|---|---|
| EC01 | EcPNK004 | GCA_017352035.1 | SAMN18131652 | 2017-08 | 2 | n.r. |
| EC02 | EcPNK006 | GCA_017352055.1 | SAMN18131653 | 2017-08 | 3 | n.r. |
| EC03 | EcPF5 | GCA_013372425.1 | SAMN15075992 | 2018-04 | 3 | 73 |
| EC04 | EcPF7 | GCA_013372405.1 | SAMN15075993 | 2018-05 | 4 | 2279 |
| EC05 | EcPF14 | GCA_013372385.1 | SAMN15075994 | 2018-06 | 2 | 73 |
| EC06 | EcPF15 | GCA_013372365.1 | SAMN15075995 | 2018-06 | 3 | 394 |
| EC07 | EcPF16 | GCA_013372345.1 | SAMN15075996 | 2018-07 | 3 | 216 |
| EC08 | EcPF18 | GCA_013372325.1 | SAMN15075997 | 2018-07 | 5 | 131 |
| EC09 | EcPF20 | GCA_017352075.1 | SAMN18131651 | 2018-08 | 3 | n.r. |
| EC10 | EcPF40 | GCA_013372305.1 | SAMN15075998 | 2019-04 | 5 | 1193 |

All isolates came from urine of postmenopausal women with recurrent UTI in Dallas, Texas, and were sequenced with Illumina NextSeq and Oxford Nanopore MinION and assembled with Unicycler (Sharon et al., 2020).

## 2.2 Data download and quality control

Genome FASTA files were downloaded from the NCBI Datasets API on 5 December 2026, renamed EC01 to EC10, and checksummed. Assembly statistics were computed with QUAST 5.3.0 (Gurevich et al., 2013), and contig counts and total lengths were compared with the NCBI records.

## 2.3 AMR detection

Each genome was screened with AMRFinderPlus 4.2.7 and database version 2026-10-29.1 (Feldgarden et al., 2021), with BLAST+ 2.12.0 and HMMER 3.4. The same command was used for every isolate: nucleotide input (`-n`), organism `Escherichia` (`-O`), which turns on the curated point-mutation screen, `--plus` for the extended gene set, and `--mutation_all` to report every screened mutation site. Default identity and coverage cut-offs were used.

## 2.4 Curation and visualisation

A Python script combined the outputs, added the replicon (chromosome or plasmid) from the FASTA headers, and kept only hits of type AMR; stress (metal, biocide) and virulence hits were kept in a separate table. Each hit was labelled as a gene or a point mutation and as "core" or "plus" scope. Plus-scope genes (*blaEC*, *blaEC-5*, *acrF*, *emrD*, *mdtM*) are chromosomal genes that nearly all *E. coli* carry; they were reported but not counted as acquired resistance. From the curated table, an element-by-isolate 0/1 matrix was built, and figures were drawn with pandas and matplotlib. Gene order on plasmids was read from the AMRFinderPlus coordinates only; no plasmid typing or integron annotation tool was run.

# 3. Results

## 3.1 Assembly quality

All ten genomes were closed assemblies of 2 to 5 contigs: one chromosome (4.56 to 5.15 Mb) plus 1 to 4 plasmids. Total length ranged from 4.62 to 5.28 Mb and GC content from 50.46 to 50.94 %, which is typical for *E. coli*. No assembly contained ambiguous bases (Ns), and contig counts and lengths matched the NCBI records. Because every chromosome is a single contig, N50 equals chromosome length and is not informative here. Assembly quality was uniform, so differences in AMR content are unlikely to come from fragmentation.

## 3.2 Overview of detected features

AMRFinderPlus reported 112 AMR-type hits across the ten genomes. Figure 1 counts the distinct features per isolate, split into acquired core genes, core point mutations and plus-scope chromosomal genes.

![Figure 1. Distinct AMR-associated features detected per isolate, split into acquired core genes, core point mutations and plus-scope chromosomal genes. Genotype only.](../figures/fig1_amr_features_per_isolate.png)

Acquired-gene content varied widely. EC01 carried the most (10 acquired core genes and 9 core point mutations), followed by EC03 and EC09 (7 acquired genes each), EC10 (6), EC04 (5), EC02 (4) and EC08 (1). EC05, EC06 and EC07 carried no acquired core gene and at most one core point mutation. All isolates carried two to four plus-scope chromosomal genes, including exactly one allele of the intrinsic *ampC*-family gene (*blaEC* in seven, *blaEC-5* in three).

![Figure 2. Presence (dark) or absence (light) of each AMR-associated gene and point mutation in each isolate. Rows are grouped by kind and drug class. Genotype only.](../figures/fig2_amr_presence_absence_heatmap.png)

## 3.3 Acquired genes

Nineteen distinct acquired core genes were detected (Figure 2). The most widespread, each in six of ten isolates, were *blaTEM-1* (a narrow-spectrum beta-lactamase), at least one sulfonamide gene (*sul1* in 3, *sul2* in 4, *sul3* in 1), at least one trimethoprim gene (*dfrA1*, *dfrA5*, *dfrA12* or *dfrA17*) and at least one aminoglycoside gene (*aph(3'')-Ib* and *aph(6)-Id* in 4, plus *aadA1*, *aadA2*, *aadA5*, *aac(3)-IId* and *aph(3')-Ia*). Tetracycline efflux genes (*tet(A)* or *tet(B)*) were found in four isolates. Macrolide genes *mph(A)* and *mrx(A)* occurred only in EC01. Ten genes were found in a single isolate.

![Figure 3. Number of isolates with at least one core gene or point mutation assigned to each drug class by the AMRFinderPlus database. Plus-scope genes are excluded. Genotype only.](../figures/fig3_amr_drug_classes.png)

Almost all acquired genes lay on plasmid contigs. In each isolate they were clustered on a single replicon, the largest plasmid, labelled p1. For the published isolates this is a 89 to 132 kb IncF-type plasmid (Sharon et al., 2020); the plasmids carrying genes in EC03 and EC10 also carry an IncQ1 replicon. EC04 was the exception: *aac(3)-IId*, *dfrA12*, *aadA2*, *sul1* and one copy of *blaTEM-1* lay together within about 11 kb of the chromosome, and a second *blaTEM-1* copy was on its plasmid.

The gene coordinates showed recurring arrangements. In EC01, EC03 and EC04, a *dfrA* gene and an *aadA* gene lay next to *qacEdelta1* and *sul1* (*dfrA17-aadA5* in EC01, *dfrA1-aadA1* in EC03, *dfrA12-aadA2* in EC04). This order matches the gene cassettes and 3' conserved segment of class 1 integrons (Partridge et al., 2018). In EC02, *dfrA12* and *aadA2* lay about 2 kb from *sul3*. In EC01, EC03, EC09 and EC10, *sul2*, *aph(3'')-Ib* and *aph(6)-Id* sat side by side, a cluster widely found on small mobilisable and IncQ-type elements. These arrangements are inferred from positions only.

## 3.4 Point mutations

Quinolone-associated mutations in the quinolone resistance-determining regions of *gyrA* and *parC* were the most common point mutations. Five isolates carried two *gyrA* substitutions and one *parC* substitution: EC01, EC02, EC08 and EC10 had *gyrA* S83L + D87N with *parC* S80I (EC08 also *parC* E84V), and EC04 had *gyrA* S83L + D87G with *parC* S80R. EC09 had a single *gyrA* S83A and EC05 a single *gyrA* D87G. Several isolates also had *parE* substitutions.

Other mutations included frameshifts in the nitroreductase gene *nfsA* (EC01 and EC10), disruption of the efflux repressors *marR* (EC01, frameshift) and *acrR* (EC08, premature stop), *marR* S3N (EC10), *uhpT* E350Q (four isolates) and *ptsI* V25I (two) linked to fosfomycin in the database, *cyaA* S352T (two), and a *blaTEM* promoter variant (C32T) upstream of *blaTEM-1* in EC03.

## 3.5 What was not detected

AMRFinderPlus did not detect any extended-spectrum beta-lactamase (for example *blaCTX-M*), carbapenemase, plasmid-mediated quinolone resistance gene (*qnr*, *aac(6')-Ib-cr*, *qepA*), *mcr* colistin gene or *fosA* gene in any of the ten genomes.

# 4. Discussion

## 4.1 Interpretation

In this selected dataset, acquired AMR genes clustered in seven isolates and on one large plasmid per isolate, and the same small set of genes recurred: *blaTEM-1*, *sul*, *dfrA*, *aadA* and *strA/strB*-type aminoglycoside genes. These are among the most common acquired determinants reported in *E. coli* worldwide (Poirel et al., 2018). Their drug classes (beta-lactams, sulfonamides, trimethoprim and aminoglycosides) include the older agents used for UTI, such as ampicillin and trimethoprim-sulfamethoxazole. The co-location of *sul1*, *dfrA* and *aadA* in integron-like arrays means that these genes are likely to move together, which helps explain why sulfonamide and trimethoprim genes appear in the same isolates (Partridge et al., 2018). Because several determinants share one plasmid, selection by one drug could in principle co-select for the others (Carattoli, 2013), but this dataset cannot test that.

Five isolates carried the *gyrA* double plus *parC* single mutation pattern. Published work shows that high-level fluoroquinolone resistance in *E. coli* usually requires such stepwise target mutations (Hooper and Jacoby, 2016), but the level of resistance in these isolates is unknown.

Two isolates had *nfsA* frameshifts. Nitrofurantoin is a first-line drug for cystitis, and loss of *nfsA* is the usual first step towards nitrofurantoin resistance, with loss of *nfsB* often needed for clinical-level resistance (Sandegren et al., 2008; Wan et al., 2021). Neither isolate has a database-flagged *nfsB* change, so the phenotype cannot be predicted from these results. Similarly, the fosfomycin-linked *uhpT* and *ptsI* substitutions are listed in the database, but their effect on fosfomycin susceptibility on their own is uncertain (Castañeda-García et al., 2013). The *marR* and *acrR* disruptions could raise expression of the AcrAB-TolC efflux pump, but expression was not measured.

Three isolates (EC05, EC06 and EC07) carried no acquired gene, a reminder that urinary *E. coli* from one clinical setting can differ greatly in resistance gene content.

The plus-scope genes (*blaEC*, *acrF*, *emrD*, *mdtM*) are part of the normal *E. coli* chromosome and should not be read as acquired resistance. Their apparent absence from a few genomes (for example *acrF* in EC07) more likely reflects alleles falling below the detection cut-off than true loss.

## 4.2 Comparison with published studies

Sharon et al. (2020) reported the sequence types and plasmid replicons of seven of these isolates but did not describe their AMR genes, so this analysis adds a resistance genotype to their data. Their typing helps explain two of the patterns seen here.

EC08 (EcPF18) belongs to ST131, the globally dominant extraintestinal pathogenic *E. coli* lineage. Its fluoroquinolone-resistant subgroup carries *gyrA* S83L and D87N with *parC* S80I and E84V (Nicolas-Chanoine et al., 2014), exactly the combination detected in EC08. ST131 is also strongly associated with *blaCTX-M-15* (Nicolas-Chanoine et al., 2014), but EC08 carried only *blaTEM-1*, a reminder that not every ST131 strain carries an ESBL.

EC10 (EcPF40) belongs to ST1193, a more recent pandemic uropathogenic clone. Tchesnokova et al. (2019) showed that ST1193 gained its *gyrA* S83L + D87N and *parC* S80I mutations together through homologous recombination. EC10 carries exactly these three mutations, consistent with that report.

EC01 and EC02 show the same triple mutation pattern, but their sequence types have not been published; running MLST would show whether they too belong to a fluoroquinolone-resistant clone. EC03 and EC05 are both ST73, a common UTI lineage, yet one carries seven acquired genes on an IncF/IncQ1 plasmid and the other none, which shows how plasmid content can vary within one lineage.

Flores-Oropeza et al. (2023) compared recurrent-UTI strains from bladder biopsies in Mexico and also found an ST1193 strain and resistance genes on plasmids, similar to the plasmid-centred picture seen here, though that study had phenotypic data and this one does not.

## 4.3 Technical limitations

1. **Genotype only.** No AST was reported for these isolates. A detected gene or mutation may not be expressed, and resistance can arise from mechanisms outside the database. AMRFinderPlus predictions matched 98.4 % of phenotypes in one validation set, but that set was mostly *Salmonella* and held only 47 *E. coli* (Feldgarden et al., 2019).
2. **One tool, one database version.** A different tool (such as CARD RGI) or database release could give different gene names or calls. Counts should not be compared directly with studies that used other tools.
3. **Small, selected sample.** Ten isolates from one city and one patient group cannot represent *E. coli* in general, and no statistical comparison between groups is meaningful.
4. **No plasmid or integron typing.** Plasmid assignments come from the assembly labels and the published replicon types; integron structures were inferred from gene order and were not confirmed with a dedicated tool.
5. **Incomplete metadata.** Three isolates have no publication, so their sequence types and clinical context are unknown.

# 5. Conclusion

In ten complete genomes of uropathogenic *E. coli* from postmenopausal women with recurrent UTI, AMRFinderPlus detected acquired genes in seven isolates, mostly *blaTEM-1*, *sul*, *dfrA* and aminoglycoside genes clustered on one large plasmid and often in class 1 integron-like arrays. Five isolates carried *gyrA* and *parC* mutation combinations associated in published work with fluoroquinolone resistance, including the ST131 and ST1193 isolates, in agreement with what is known about those lineages. No ESBL or carbapenemase gene was detected. These results describe genotype only. A sensible next step is to obtain matched susceptibility data for these isolates, and to add MLST, plasmid typing (for example MOB-suite) and a second AMR tool to test how robust the gene calls are.

# Data and code availability

Assembly accessions are in Table 1. Curated tables, raw AMRFinderPlus output, QUAST reports, figures and scripts are in the project's GitHub repository. Genome sequences are not redistributed; download them from NCBI by accession.

# References

Antimicrobial Resistance Collaborators. 2022. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. *Lancet* 399:629-655. doi:10.1016/S0140-6736(21)02724-0

Carattoli A. 2013. Plasmids and the spread of resistance. *Int J Med Microbiol* 303:298-304. doi:10.1016/j.ijmm.2013.02.001

Castañeda-García A, Blázquez J, Rodríguez-Rojas A. 2013. Molecular mechanisms and clinical impact of acquired and intrinsic fosfomycin resistance. *Antibiotics (Basel)* 2:217-236. doi:10.3390/antibiotics2020217

De Nisco NJ, Neugent M, Mull J, Chen L, Kuprasertkul A, de Souza Santos M, Palmer KL, Zimmern P, Orth K. 2019. Direct detection of tissue-resident bacteria and chronic inflammation in the bladder wall of postmenopausal women with recurrent urinary tract infection. *J Mol Biol* 431:4368-4379. doi:10.1016/j.jmb.2019.04.008

Ellington MJ, Ekelund O, Aarestrup FM, Canton R, Doumith M, Giske C, et al. 2017. The role of whole genome sequencing in antimicrobial susceptibility testing of bacteria: report from the EUCAST Subcommittee. *Clin Microbiol Infect* 23:2-22. doi:10.1016/j.cmi.2016.11.012

Feldgarden M, Brover V, Haft DH, Prasad AB, Slotta DJ, Tolstoy I, et al. 2019. Validating the AMRFinder tool and resistance gene database by using antimicrobial resistance genotype-phenotype correlations in a collection of isolates. *Antimicrob Agents Chemother* 63:e00483-19. doi:10.1128/AAC.00483-19

Feldgarden M, Brover V, Gonzalez-Escalona N, Frye JG, Haendiges J, Haft DH, et al. 2021. AMRFinderPlus and the Reference Gene Catalog facilitate examination of the genomic links among antimicrobial resistance, stress response, and virulence. *Sci Rep* 11:12728. doi:10.1038/s41598-021-91456-0

Flores-Mireles AL, Walker JN, Caparon M, Hultgren SJ. 2015. Urinary tract infections: epidemiology, mechanisms of infection and treatment options. *Nat Rev Microbiol* 13:269-284. doi:10.1038/nrmicro3432

Flores-Oropeza MA, Ochoa SA, Cruz-Córdova A, Chavez-Tepecano R, Martínez-Peñafiel E, et al. 2023. Comparative genomic analysis of uropathogenic *Escherichia coli* strains from women with recurrent urinary tract infection. *Front Microbiol* 14:1340427. doi:10.3389/fmicb.2023.1340427

Gurevich A, Saveliev V, Vyahhi N, Tesler G. 2013. QUAST: quality assessment tool for genome assemblies. *Bioinformatics* 29:1072-1075. doi:10.1093/bioinformatics/btt086

Hooper DC, Jacoby GA. 2016. Topoisomerase inhibitors: fluoroquinolone mechanisms of action and resistance. *Cold Spring Harb Perspect Med* 6:a025320. doi:10.1101/cshperspect.a025320

Nicolas-Chanoine MH, Bertrand X, Madec JY. 2014. *Escherichia coli* ST131, an intriguing clonal group. *Clin Microbiol Rev* 27:543-574. doi:10.1128/CMR.00125-13

Partridge SR, Kwong SM, Firth N, Jensen SO. 2018. Mobile genetic elements associated with antimicrobial resistance. *Clin Microbiol Rev* 31:e00088-17. doi:10.1128/CMR.00088-17

Poirel L, Madec JY, Lupo A, Schink AK, Kieffer N, Nordmann P, Schwarz S. 2018. Antimicrobial resistance in *Escherichia coli*. *Microbiol Spectr* 6(4). doi:10.1128/microbiolspec.ARBA-0026-2017

Sandegren L, Lindqvist A, Kahlmeter G, Andersson DI. 2008. Nitrofurantoin resistance mechanism and fitness cost in *Escherichia coli*. *J Antimicrob Chemother* 62:495-503. doi:10.1093/jac/dkn222

Sharon BM, Nguyen A, Arute AP, Hulyalkar NV, Nguyen VH, Zimmern PE, De Nisco NJ. 2020. Complete genome sequences of seven uropathogenic *Escherichia coli* strains isolated from postmenopausal women with recurrent urinary tract infection. *Microbiol Resour Announc* 9:e00700-20. doi:10.1128/MRA.00700-20

Tchesnokova V, Radey M, Chattopadhyay S, Larson L, Weaver JL, Kisiela D, Sokurenko EV. 2019. Pandemic fluoroquinolone resistant *Escherichia coli* clone ST1193 emerged via simultaneous homologous recombinations in 11 gene loci. *Proc Natl Acad Sci U S A* 116:14740-14748. doi:10.1073/pnas.1903002116

Wan Y, Mills E, Leung RCY, Vieira A, Zhi X, Croucher NJ, et al. 2021. Alterations in chromosomal genes *nfsA*, *nfsB*, and *ribE* are associated with nitrofurantoin resistance in *Escherichia coli* from the United Kingdom. *Microb Genom* 7:000702. doi:10.1099/mgen.0.000702

**Software and databases:** QUAST 5.3.0 (https://github.com/ablab/quast); AMRFinderPlus 4.2.7 and database 2026-10-29.1 (https://github.com/ncbi/amr); BLAST+ 2.12.0; HMMER 3.4; Python 3 with pandas and matplotlib; NCBI Datasets v2 API (accessed 5 December 2026).
