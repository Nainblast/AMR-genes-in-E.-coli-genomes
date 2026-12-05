# Dataset selection (confirmed 2026-12-05)

## Selection criteria
1. Organism recorded in NCBI as *Escherichia coli*.
2. Public GenBank assembly (GCA) with a version, status "current".
3. Assembly level "Complete Genome" (hybrid Illumina + Nanopore), so plasmid-borne genes are not split across contigs.
4. All isolates from one BioProject, one lab and one clinical setting, so they form a coherent group.
5. BioSample metadata reports source, host, date and place, so few fields are "not reported".
6. No resistant/susceptible labels: none of the sources report phenotypic AST.

## Chosen set
BioProject PRJNA636382 (UT Southwestern / UT Dallas): 10 uropathogenic E. coli from urine of
postmenopausal women with recurrent UTI, Dallas, 2017-2019. All 10 complete genomes in that BioProject.
- 7 described in Sharon BM et al. 2020, Microbiol Resour Announc, doi:10.1128/MRA.00700-20.
- 3 (EcPF20, EcPNK004, EcPNK006) added to the same BioProject in 2021; no paper found for them yet (marked [GUESS] in metadata.csv).

## Metadata source
NCBI Datasets v2 genome dataset_report for PRJNA636382, accessed 2026-12-05.
Unicycler version differs per record (v0.4.8 to v0.4.14) as submitted; recorded as is.

## Alternatives considered
- PRJNA774636: 10 complete genomes, Dutch national CPE surveillance (RIVM), human, 2019-2021. Carbapenemase producers, so richer AMR profiles, but BioSample has no source and no paper identified.
- PRJNA823807: 10 complete genomes, bloodstream isolates, Duke, 2002-2014.
- PRJNA592372: 10 complete genomes, but mixes Antwerp blood isolates (2015-17) and US isolates (1981-1995).
