# Ecoli-AMR-Genome-Analysis

Screening ten complete, publicly available *Escherichia coli* genomes for known antimicrobial resistance (AMR) associated genes and point mutations, and comparing the profiles between isolates.

The ten isolates are uropathogenic *E. coli* from the urine of postmenopausal women with recurrent urinary tract infection (UTI) in Dallas, Texas, 2017 to 2019 (NCBI BioProject [PRJNA636382](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA636382)). Each genome was quality-checked with QUAST and screened with NCBI AMRFinderPlus, and the results were curated into a hit table, a gene-by-isolate presence/absence matrix and three figures. This repository holds the metadata, the raw tool output, the curated results, the figures, the scripts and the final report. The genome sequences themselves are **not** redistributed here; accessions and a download script are provided instead.

> **Genotype only.** This is an in-silico database screen. No antimicrobial susceptibility testing (AST) was reported for these isolates, so nothing here shows that an isolate *is* resistant or susceptible to any drug. A gene can be present and silent, and resistance can come from mechanisms the database does not cover.

## Research question and objectives

**Question:** Which known AMR-associated genes and mutations are detected in a coherent set of ten public *E. coli* genomes from recurrent UTI, and how do the profiles differ between isolates?

Objectives:
1. Select a coherent set of complete *E. coli* assemblies with usable metadata.
2. Record assembly quality statistics.
3. Screen every genome with one AMR tool, one database version and identical settings.
4. Build a curated hit table and a gene-by-isolate matrix.
5. Visualise the profiles and interpret them against published literature.

## Data sources

All assemblies are from BioProject PRJNA636382 (University of Texas at Dallas / UT Southwestern). Metadata were taken from the NCBI Datasets v2 genome reports and the FASTA files were downloaded on **5 December 2026**.

| ID | Strain | Assembly accession | BioSample | Collected | ST (published) |
|---|---|---|---|---|---|
| EC01 | EcPNK004 | GCA_017352035.1 | SAMN18131652 | 2017-08 | not reported |
| EC02 | EcPNK006 | GCA_017352055.1 | SAMN18131653 | 2017-08 | not reported |
| EC03 | EcPF5 | GCA_013372425.1 | SAMN15075992 | 2018-04 | 73 |
| EC04 | EcPF7 | GCA_013372405.1 | SAMN15075993 | 2018-05 | 2279 |
| EC05 | EcPF14 | GCA_013372385.1 | SAMN15075994 | 2018-06 | 73 |
| EC06 | EcPF15 | GCA_013372365.1 | SAMN15075995 | 2018-06 | 394 |
| EC07 | EcPF16 | GCA_013372345.1 | SAMN15075996 | 2018-07 | 216 |
| EC08 | EcPF18 | GCA_013372325.1 | SAMN15075997 | 2018-07 | 131 |
| EC09 | EcPF20 | GCA_017352075.1 | SAMN18131651 | 2018-08 | not reported |
| EC10 | EcPF40 | GCA_013372305.1 | SAMN15075998 | 2019-04 | 1193 |

Sequence types are those reported by Sharon et al. 2020 ([doi:10.1128/MRA.00700-20](https://doi.org/10.1128/MRA.00700-20)), which describes seven of the ten isolates. EcPNK004, EcPNK006 and EcPF20 were added to the same BioProject in 2021 and no publication was found for them. Full metadata: [`metadata/genome_metadata.csv`](metadata/genome_metadata.csv).

### Selection criteria

1. Organism recorded as *Escherichia coli* in NCBI.
2. Current public GenBank (GCA) assembly.
3. Assembly level "Complete Genome" (hybrid Illumina + Nanopore), so plasmid-borne genes are not split across contigs.
4. All isolates from one BioProject, one laboratory and one clinical setting.
5. BioSample metadata report source, host, collection date and place.
6. No phenotypic AST reported, so no isolate is labelled resistant or susceptible anywhere in this project.

Criteria, the alternatives considered and the reason for the final choice: [`metadata/selection_notes.md`](metadata/selection_notes.md).

## Software, versions and settings

| Item | Version |
|---|---|
| QUAST | 5.3.0 |
| AMRFinderPlus | 4.2.7 |
| AMRFinderPlus database | 2026-10-29.1 |
| BLAST+ | 2.12.0 |
| HMMER | 3.4 |
| Python | 3 with pandas, matplotlib |

Identical commands for every isolate:

```bash
quast.py -o quast_out -t 4 fasta/EC*.fna

amrfinder -d <db>/2026-10-29.1 -n fasta/ECxx.fna -O Escherichia --plus \
  --name ECxx --threads 2 -o ECxx.tsv --mutation_all ECxx.mutall.tsv
```

`-O Escherichia` turns on the curated point-mutation screen, `--plus` adds the extended gene set and `--mutation_all` reports every screened mutation site. Default identity and coverage cut-offs were used. Database version is recorded in [`workflow/amrfinder_db_version.txt`](workflow/amrfinder_db_version.txt).

## How to reproduce the workflow

```bash
git clone https://github.com/Nainblast/AMR-genes-in-E.-coli-genomes.git
cd AMR-genes-in-E.-coli-genomes

# 1. Download the 10 genomes from NCBI (not stored in this repo)
bash scripts/download_genomes.sh data/raw_genomes
cd data/raw_genomes && md5sum -c ../../results/fasta_md5.txt && cd ../..

# 2. Assembly QC
quast.py -o quast_out -t 4 data/raw_genomes/EC*.fna

# 3. AMR screening (AMRFinderPlus 4.2.7, db 2026-10-29.1)
mkdir -p amrfinder
for s in EC01 EC02 EC03 EC04 EC05 EC06 EC07 EC08 EC09 EC10; do
  bash scripts/run_amr.sh $s           # edit the paths at the top for your install
done

# 4. Curate: combined hits, curated AMR table, matrix, per-isolate counts
python3 scripts/curate_amr.py amrfinder data/raw_genomes \
    metadata/genome_metadata.csv results

# 5. Figures (reads ../results, writes beside the script)
python3 scripts/make_figures.py
```

Step-by-step notes, curation rules and caveats: [`workflow/analysis_notes.md`](workflow/analysis_notes.md).

## Repository contents

```
Ecoli-AMR-Genome-Analysis/
├── metadata/
│   ├── genome_metadata.csv      # per-isolate metadata, accessions, download date
│   ├── accessions.txt           # the 10 assembly accessions, in EC01..EC10 order
│   └── selection_notes.md       # selection criteria and alternatives considered
├── workflow/
│   ├── analysis_notes.md        # methods, commands, curation rules, limits
│   └── amrfinder_db_version.txt
├── results/
│   ├── amrfinder_raw/           # unedited AMRFinderPlus output per isolate
│   ├── amrfinder_all_hits_combined.tsv   # all hits (AMR, STRESS, VIRULENCE)
│   ├── amr_hits_curated.tsv     # AMR-type hits, one row per hit
│   ├── amr_gene_by_isolate_matrix.tsv    # element x isolate 0/1 matrix
│   ├── amr_gene_summary.csv     # the same matrix as CSV
│   ├── amr_counts_per_isolate.tsv
│   ├── assembly_quality.csv     # QUAST summary as CSV
│   ├── quast/                   # QUAST reports
│   └── fasta_md5.txt            # checksums of the FASTA files used
├── figures/                     # three figures (PNG/PDF/SVG) + README + source tables
├── scripts/                     # download, AMR run, curation, figure scripts
└── report/final_report.md       # 1,500-2,500 word report
```

## Figures

| Figure | File |
|---|---|
| 1. AMR features per isolate (acquired genes, point mutations, plus-scope genes) | [`figures/fig1_amr_features_per_isolate.png`](figures/fig1_amr_features_per_isolate.png) |
| 2. Gene and mutation presence/absence heatmap | [`figures/fig2_amr_presence_absence_heatmap.png`](figures/fig2_amr_presence_absence_heatmap.png) |
| 3. Drug classes assigned to the detected features | [`figures/fig3_amr_drug_classes.png`](figures/fig3_amr_drug_classes.png) |

What each figure shows and how it was made: [`figures/README_figures.md`](figures/README_figures.md).

## Main findings

All findings below are detections by AMRFinderPlus 4.2.7 (database 2026-10-29.1) in this set of ten genomes.

- **Assemblies.** All ten are closed genomes: 2 to 5 contigs (one chromosome plus 1 to 4 plasmids), 4.62 to 5.28 Mb, GC 50.46 to 50.94 %, no ambiguous bases. Contig counts and lengths match the NCBI records, so assembly quality is uniform across the set.
- **112 AMR-type hits** in total; **19 distinct acquired ("core") genes**.
- **Seven of ten isolates carried at least one acquired AMR gene**; EC05, EC06 and EC07 carried none. EC01 carried the most (10 acquired genes, 9 point mutations).
- **Most frequent acquired determinants, each in 6 of 10 isolates:** `blaTEM-1`; a sulfonamide gene (`sul1`, `sul2` or `sul3`); a trimethoprim gene (`dfrA1`, `dfrA5`, `dfrA12` or `dfrA17`); an aminoglycoside gene (`aph(3'')-Ib`/`aph(6)-Id`, `aadA1`, `aadA2`, `aadA5`, `aac(3)-IId`, `aph(3')-Ia`). Tetracycline efflux genes `tet(A)` or `tet(B)` in 4 isolates; `mph(A)`/`mrx(A)` in EC01 only.
- **Acquired genes were almost all on plasmid contigs**, clustered on the single largest plasmid of each isolate. EC04 is the exception: five of its acquired genes lie within ~11 kb of the chromosome, with a second `blaTEM-1` copy on a plasmid.
- **Gene order suggests mobile elements.** In EC01, EC03 and EC04 a `dfrA` and an `aadA` gene sit next to `qacEdelta1` and `sul1`, the arrangement of class 1 integron cassettes; in EC01, EC03, EC09 and EC10 `sul2`, `aph(3'')-Ib` and `aph(6)-Id` are adjacent. Inferred from coordinates only, no integron or plasmid typing tool was run.
- **Quinolone target mutations.** Five isolates carried two `gyrA` plus one `parC` substitution: `gyrA` S83L + D87N with `parC` S80I (EC01, EC02, EC08 which also has `parC` E84V, EC10) and `gyrA` S83L + D87G with `parC` S80R (EC04). EC09 had `gyrA` S83A and EC05 `gyrA` D87G alone. These patterns match published descriptions of the ST131 (EC08) and ST1193 (EC10) fluoroquinolone-resistant lineages.
- **Other mutations.** `nfsA` frameshifts (EC01, EC10), disrupted efflux repressors `marR` (EC01) and `acrR` (EC08), `uhpT` E350Q (4 isolates) and `ptsI` V25I (2), and a `blaTEM` promoter variant C32T in EC03.
- **Not detected in any genome:** extended-spectrum beta-lactamase (for example `blaCTX-M`), carbapenemase, plasmid-mediated quinolone resistance (`qnr`, `aac(6')-Ib-cr`, `qepA`), `mcr` or `fosA`.
- **Plus-scope genes** (`blaEC`/`blaEC-5`, `acrF`, `emrD`, `mdtM`) were found in every isolate. These are intrinsic chromosomal *E. coli* genes and are **not** acquired resistance; they are reported separately throughout.

## Limitations

- Genotype only; no phenotypic AST exists for these isolates, so no claim of clinical or phenotypic resistance is made anywhere in this project.
- One tool and one database release. A different tool (for example CARD RGI) or database version could give different calls, and counts here should not be compared directly with studies that used other tools.
- Ten isolates from one city and one patient group cannot represent *E. coli* populations in general, and the sample is far too small for statistical comparison between groups.
- Plasmid assignments come from the assembly contig labels and the published replicon types; no plasmid typing (for example MOB-suite) or integron annotation was performed.
- Three isolates have no associated publication, so their sequence types and clinical context are unknown.
- Absence of a hit can mean the allele fell below the detection cut-off rather than true absence of the gene.

## Report

[`report/final_report.md`](report/final_report.md) — title, abstract, introduction, materials and methods, results, discussion (interpretation, literature comparison, limitations), conclusion and references.

## References

- Antimicrobial Resistance Collaborators. 2022. Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. *Lancet* 399:629-655. [doi:10.1016/S0140-6736(21)02724-0](https://doi.org/10.1016/S0140-6736(21)02724-0)
- Carattoli A. 2013. Plasmids and the spread of resistance. *Int J Med Microbiol* 303:298-304. [doi:10.1016/j.ijmm.2013.02.001](https://doi.org/10.1016/j.ijmm.2013.02.001)
- Castañeda-García A, Blázquez J, Rodríguez-Rojas A. 2013. Molecular mechanisms and clinical impact of acquired and intrinsic fosfomycin resistance. *Antibiotics* 2:217-236. [doi:10.3390/antibiotics2020217](https://doi.org/10.3390/antibiotics2020217)
- De Nisco NJ, et al. 2019. Direct detection of tissue-resident bacteria and chronic inflammation in the bladder wall of postmenopausal women with recurrent urinary tract infection. *J Mol Biol* 431:4368-4379. [doi:10.1016/j.jmb.2019.04.008](https://doi.org/10.1016/j.jmb.2019.04.008)
- Ellington MJ, et al. 2017. The role of whole genome sequencing in antimicrobial susceptibility testing of bacteria: report from the EUCAST Subcommittee. *Clin Microbiol Infect* 23:2-22. [doi:10.1016/j.cmi.2016.11.012](https://doi.org/10.1016/j.cmi.2016.11.012)
- Feldgarden M, et al. 2019. Validating the AMRFinder tool and resistance gene database. *Antimicrob Agents Chemother* 63:e00483-19. [doi:10.1128/AAC.00483-19](https://doi.org/10.1128/AAC.00483-19)
- Feldgarden M, et al. 2021. AMRFinderPlus and the Reference Gene Catalog. *Sci Rep* 11:12728. [doi:10.1038/s41598-021-91456-0](https://doi.org/10.1038/s41598-021-91456-0)
- Flores-Mireles AL, et al. 2015. Urinary tract infections: epidemiology, mechanisms of infection and treatment options. *Nat Rev Microbiol* 13:269-284. [doi:10.1038/nrmicro3432](https://doi.org/10.1038/nrmicro3432)
- Flores-Oropeza MA, et al. 2023. Comparative genomic analysis of uropathogenic *Escherichia coli* strains from women with recurrent urinary tract infection. *Front Microbiol* 14:1340427. [doi:10.3389/fmicb.2023.1340427](https://doi.org/10.3389/fmicb.2023.1340427)
- Gurevich A, et al. 2013. QUAST: quality assessment tool for genome assemblies. *Bioinformatics* 29:1072-1075. [doi:10.1093/bioinformatics/btt086](https://doi.org/10.1093/bioinformatics/btt086)
- Hooper DC, Jacoby GA. 2016. Topoisomerase inhibitors: fluoroquinolone mechanisms of action and resistance. *Cold Spring Harb Perspect Med* 6:a025320. [doi:10.1101/cshperspect.a025320](https://doi.org/10.1101/cshperspect.a025320)
- Nicolas-Chanoine MH, Bertrand X, Madec JY. 2014. *Escherichia coli* ST131, an intriguing clonal group. *Clin Microbiol Rev* 27:543-574. [doi:10.1128/CMR.00125-13](https://doi.org/10.1128/CMR.00125-13)
- Partridge SR, et al. 2018. Mobile genetic elements associated with antimicrobial resistance. *Clin Microbiol Rev* 31:e00088-17. [doi:10.1128/CMR.00088-17](https://doi.org/10.1128/CMR.00088-17)
- Poirel L, et al. 2018. Antimicrobial resistance in *Escherichia coli*. *Microbiol Spectr* 6(4). [doi:10.1128/microbiolspec.ARBA-0026-2017](https://doi.org/10.1128/microbiolspec.ARBA-0026-2017)
- Sandegren L, et al. 2008. Nitrofurantoin resistance mechanism and fitness cost in *Escherichia coli*. *J Antimicrob Chemother* 62:495-503. [doi:10.1093/jac/dkn222](https://doi.org/10.1093/jac/dkn222)
- Sharon BM, et al. 2020. Complete genome sequences of seven uropathogenic *Escherichia coli* strains isolated from postmenopausal women with recurrent urinary tract infection. *Microbiol Resour Announc* 9:e00700-20. [doi:10.1128/MRA.00700-20](https://doi.org/10.1128/MRA.00700-20)
- Tchesnokova V, et al. 2019. Pandemic fluoroquinolone resistant *Escherichia coli* clone ST1193 emerged via simultaneous homologous recombinations in 11 gene loci. *PNAS* 116:14740-14748. [doi:10.1073/pnas.1903002116](https://doi.org/10.1073/pnas.1903002116)
- Wan Y, et al. 2021. Alterations in chromosomal genes *nfsA*, *nfsB*, and *ribE* are associated with nitrofurantoin resistance in *Escherichia coli* from the United Kingdom. *Microb Genom* 7:000702. [doi:10.1099/mgen.0.000702](https://doi.org/10.1099/mgen.0.000702)

Software: [QUAST](https://github.com/ablab/quast) · [AMRFinderPlus](https://github.com/ncbi/amr) · [NCBI Datasets](https://www.ncbi.nlm.nih.gov/datasets/)

## Licence

Code and documentation in this repository: MIT (see [LICENSE](LICENSE)). The underlying genome assemblies are public NCBI records and are not redistributed here.
