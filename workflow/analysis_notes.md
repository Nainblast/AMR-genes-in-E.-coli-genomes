# QC and AMR detection: methods and curation notes

Run date: 2026-12-05. Isolates: EC01 to EC10 from BioProject PRJNA636382 (see `../metadata.csv`).

## Inputs
- Genome FASTA downloaded 2026-12-05 from the NCBI Datasets API (`/datasets/v2/genome/accession/.../download?include_annotation_type=GENOME_FASTA`), one file per accession, renamed `EC01.fna` to `EC10.fna`. MD5 checksums: `fasta_md5.txt`. Raw genomes are not stored here; re-download them by accession.

## Software and database versions
| Item | Version |
|---|---|
| QUAST | 5.3.0 (github ablab/quast, commit 9d9a86e) |
| AMRFinderPlus | 4.2.7 (github ncbi/amr, commit 9f09870, built from source) |
| AMRFinderPlus database | 2026-10-29.1 |
| BLAST+ | 2.12.0 |
| HMMER | 3.4 |

## Commands (identical for every isolate)
```
quast.py -o quast_out -t 4 fasta/EC*.fna
amrfinder -d <db>/2026-10-29.1 -n fasta/ECxx.fna -O Escherichia --plus --name ECxx --threads 2 \
  -o ECxx.tsv --mutation_all ECxx.mutall.tsv
```
Default AMRFinderPlus identity and coverage cut-offs were used. `scripts/curate_amr.py` builds the tables below.

## Assembly QC (QUAST)
All 10 are complete genomes: 2 to 5 contigs (one chromosome plus 1 to 4 plasmids), 4.62 to 5.28 Mb, GC 50.46 to 50.94 %, no Ns. Contig counts and total lengths match the NCBI metadata for all 10. N50 equals the chromosome length, so N50 says little for closed genomes. See `quast/quast_summary.tsv`.

## Output files
- `amrfinder_raw/`: unedited AMRFinderPlus output per isolate, plus the `--mutation_all` reports.
- `amrfinder_all_hits_combined.tsv`: every hit from all isolates (AMR, STRESS and VIRULENCE), with a Replicon column added from the FASTA headers.
- `amr_hits_curated.tsv`: only Type = AMR hits, one row per hit, with kind, scope, replicon and a curation note.
- `amr_gene_by_isolate_matrix.tsv`: element by isolate 0/1 matrix (1 = detected by AMRFinderPlus), with number of isolates, replicon(s) and notes.
- `amr_counts_per_isolate.tsv`: per isolate counts of core acquired genes, plus-scope genes and point mutations.

## Curation rules
1. The matrix includes only Type = AMR. STRESS (metal, biocide, acid, heat) and VIRULENCE hits are kept in the combined file but left out of the matrix.
2. Genes and point mutations are separate rows, labelled in the Kind column.
3. Core scope means AMRFinderPlus's curated AMR set. Plus scope genes (blaEC, blaEC-5, acrF, emrD, mdtM) are chromosomal genes most E. coli carry; they are listed after the core genes and should not be read as acquired resistance.
4. blaEC and blaEC-5 are alleles of the chromosomal ampC family. Every isolate has exactly one of the two.
5. Hits are kept as reported. No hit had coverage or identity below 90 %. Flags in the notes:
   - EC03 acrF: internal stop codon (method INTERNAL_STOP), probably not functional.
   - BLASTX hits are close but not exact matches to the reference (closest reference given).
   - POINT_DISRUPT rows (marR, nfsA, acrR) are frameshift or stop mutations that disrupt that gene.
6. Not seeing a plus-scope chromosomal gene (for example acrF in EC07) may just mean the allele fell below the cut-off. Do not over-interpret it.

## Limits
These are genotype detections only. No phenotypic susceptibility data were reported for these isolates, so nothing here shows that an isolate is clinically resistant. A detected gene can be silent, and resistance can come from mechanisms the database does not cover.
