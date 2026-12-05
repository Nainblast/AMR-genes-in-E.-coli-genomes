# Step 6: Figures — what they show and how they were made

This folder holds the three figures for step 6 of the project guide ("Visualise your findings"), the script that draws them, and the small tables behind them.

| File | What it is |
|---|---|
| `fig1_amr_features_per_isolate.png / .svg / .pdf` | Figure 1: bar chart of AMR features per isolate |
| `fig2_amr_presence_absence_heatmap.png / .svg / .pdf` | Figure 2: gene and mutation presence/absence heatmap |
| `fig3_amr_drug_classes.png / .svg / .pdf` | Figure 3: drug classes the database assigns to the detected features |
| `fig1_counts_per_isolate.tsv` | The numbers plotted in Figure 1 |
| `fig3_drug_class_counts.tsv` | The numbers plotted in Figure 3 |
| `make_figures.py` | The Python script that makes all of the above |

Use the PNG (300 dpi) in Word or Google Docs, and the PDF or SVG if you want sharp vector images (for example in LaTeX or for a poster).

> **Important, for every figure:** these are *genotype* results. AMRFinderPlus found DNA that matches known resistance genes or mutations. No antibiotic susceptibility tests were reported for these 10 isolates, so none of the figures show that an isolate *is* resistant to a drug. A gene can be present but silent, and resistance can come from things the database does not cover.

---

## Where the data came from

1. **Genomes:** 10 complete *E. coli* genomes from urine of women with recurrent UTI in Dallas (BioProject PRJNA636382), labelled EC01 to EC10. Details: `../metadata.csv`.
2. **AMR detection:** each genome was screened with NCBI **AMRFinderPlus 4.2.7** (database 2026-10-29.1) using the *E. coli* setting (`-O Escherichia`) and `--plus`. Full method: `../results/README_methods_and_notes.md`.
3. **Curated tables (the input to this step):**
   - `../results/amr_hits_curated.tsv`: one row per AMR hit (112 rows).
   - `../results/amr_gene_by_isolate_matrix.tsv`: one row per gene or mutation, one column per isolate, `1` = detected, `0` = not detected.

Only hits that AMRFinderPlus labels **Type = AMR** are used. Stress hits (metals, biocides, heat, acid) and virulence genes are left out of all three figures.

## Three kinds of "feature"

AMRFinderPlus reports different kinds of things, and mixing them up is the most common beginner mistake, so every figure keeps them apart:

| Kind | Meaning | Colour in Fig 1 and 3 |
|---|---|---|
| **Acquired AMR gene (core)** | A whole resistance gene, often carried on a plasmid, that many *E. coli* do not have, e.g. `blaTEM-1`, `sul2`, `tet(A)`. | blue |
| **Point mutation (core)** | A one-letter change in a normal *E. coli* gene that is linked to resistance, e.g. `gyrA_S83L` (amino acid 83 of GyrA changed from S to L). | orange |
| **"Plus" chromosomal gene** | Genes almost every *E. coli* has on its chromosome (`blaEC`, `blaEC-5`, `acrF`, `emrD`, `mdtM`). AMRFinderPlus only reports them because `--plus` was used. They are **not** acquired resistance. | aqua |

---

## Figure 1: AMR features per isolate

![Figure 1](fig1_amr_features_per_isolate.png)

**What it shows.** One bar per isolate. The height is the number of *distinct* AMR features found in that genome, split by colour into the three kinds above. The number on top is the total.

**What is being counted.** Distinct elements per isolate: if the same gene appears twice in one genome it counts once. This happened once: EC04 has two copies of `blaTEM-1`, one on the chromosome and one on a plasmid (112 hits become 111 counted features). The guide asks you to say clearly what you count; this is it.

**How to read it.**
- EC01 has the most features (23: 10 acquired genes, 9 point mutations, 4 plus genes).
- EC05, EC06 and EC07 have **no** acquired AMR genes. Their bars are almost all aqua (intrinsic chromosomal genes).
- EC08 has only one acquired gene but 8 point mutations, so its total is high for a different reason than EC01's. This is why the bar is split by kind instead of showing one number.

**How it was made (step by step).**
1. Read `amr_hits_curated.tsv` with pandas.
2. Remove duplicate rows with the same isolate and same gene name, so each gene counts once per isolate.
3. Label each row: `gene` + `core` → acquired gene; `point mutation` → mutation; `gene` + `plus` → plus gene.
4. Count rows per isolate and label (`groupby(...).size()`), filling 0 where nothing was found. These counts match `../results/amr_counts_per_isolate.tsv`.
5. Draw three stacked bars with matplotlib (`ax.bar(..., bottom=...)`), write the total above each bar, add a legend, axis labels, a title with n = 10, and a footnote saying it is genotype only.

## Figure 2: presence/absence heatmap

![Figure 2](fig2_amr_presence_absence_heatmap.png)

**What it shows.** A grid. Each row is one gene or mutation, each column is one isolate. A dark blue square means AMRFinderPlus detected that feature in that isolate; a light grey square means it did not. The drug class the database gives each row is in square brackets.

The rows are split into three blocks by black lines: acquired genes (top), point mutations (middle) and plus genes (bottom). Inside each block, rows are sorted by drug class, then by name, so related genes sit together.

**How to read it.**
- Look along a **row** to see how widespread a feature is. `blaTEM-1` is in 6 isolates; `mph(A)` and `mrx(A)` are only in EC01.
- Look down a **column** to see one isolate's profile. EC05, EC06 and EC07 are empty in the top block.
- Some features travel together. For example `gyrA_S83L` and `parC_S80I` both appear in EC01, EC02, EC08 and EC10, a pattern often reported for quinolone-associated mutations (worth checking in the literature for step 7).
- Every isolate has exactly one of `blaEC` or `blaEC-5`: these are two versions of the same chromosomal gene family.
- A grey square in the plus block (for example `acrF` in EC07) can mean the gene version fell below the detection cut-off, not that it is truly missing. Do not over-read it.

**How it was made (step by step).**
1. Read `amr_gene_by_isolate_matrix.tsv` (already 0/1, built in step 5).
2. Split the rows into the three blocks using the `Kind` and `Scope` columns, and sort each by `Class` then `Element`.
3. Stack the blocks into one table of 0s and 1s (47 rows × 10 isolates).
4. Draw it with matplotlib `imshow` using just two colours (grey = 0, blue = 1), white grid lines between cells, black lines between blocks, and a legend for the two values (the guide requires a legend for heatmap values).

All rows are kept, including features seen only once. Nothing was removed to make the picture cleaner.

## Figure 3: drug classes

![Figure 3](fig3_amr_drug_classes.png)

**What it shows.** For each drug class, how many of the 10 isolates have **at least one** core feature that the AMRFinderPlus database links to that class. The left panel counts acquired genes, the right panel counts point mutations. The scale goes to 10 on both panels, so bar lengths are directly comparable and differences are not exaggerated.

We count *isolates*, not genes, because one isolate can carry several genes for the same class (for example EC01 has three aminoglycoside genes). Counting isolates answers the simpler question "how many genomes have anything linked to this class?".

**How to read it.**
- Aminoglycoside, beta-lactam, sulfonamide and trimethoprim genes are each found in 6 of 10 isolates; tetracycline genes in 4; macrolide genes in 1.
- Quinolone-associated features come only from point mutations (6 isolates), not from acquired genes.
- Fosfomycin, nitrofuran, fosmidomycin and "multidrug" (e.g. `marR`, `acrR`) also appear only as mutations.
- The class names are **database annotations**. "Beta-lactam: 6" means 6 genomes carry a gene the database files under beta-lactams. It does not mean 6 isolates are resistant to beta-lactam drugs.

The plus genes (`blaEC`, `blaEC-5`, `acrF`, `emrD`, `mdtM`) are left out of this figure because almost every *E. coli* has them, and including them would make every isolate look like it has beta-lactam and efflux features.

**How it was made (step by step).**
1. Start from the de-duplicated hits used in Figure 1 and keep only `Scope = core`.
2. For acquired genes and for point mutations separately, count the number of different isolates in each `Class` (`groupby("Class")["Sample_ID"].nunique()`).
3. Sort the classes by how many isolates have them.
4. Draw two horizontal bar panels side by side, sharing the class labels, both on a 0 to 10 scale, with the number written at the end of each bar. The counts are saved in `fig3_drug_class_counts.tsv`.

---

## How to re-make the figures yourself

You need Python 3 with **pandas** and **matplotlib**:

```bash
pip install pandas matplotlib
cd data/figures
python3 make_figures.py
```

The script only reads the two files in `../results/` and writes into this folder, so you can run it as many times as you like. On Windows, use `python` instead of `python3`.

The colours are blue, orange and aqua from a colour-blind-checked palette, and every colour also has a text label, so the figures still read in black and white.

## Checklist from the guide

- [x] Informative titles and labelled axes
- [x] Number of isolates and what is counted stated on each figure
- [x] Legend for the heatmap values
- [x] Same gene names and isolate labels (EC01 to EC10) as the tables
- [x] No results dropped; scales start at zero and Figure 3 panels share a 0 to 10 scale
- [x] Saved as PNG (300 dpi), PDF and SVG
