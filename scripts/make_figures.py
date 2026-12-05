#!/usr/bin/env python3
"""Make the three AMR figures for step 6 of the project guide.

Inputs  (read only): ../results/amr_hits_curated.tsv, ../results/amr_gene_by_isolate_matrix.tsv
Outputs (this folder): fig1_*, fig2_*, fig3_* as PNG (300 dpi), SVG and PDF,
                      plus fig3_drug_class_counts.tsv (the numbers behind figure 3).

Run from anywhere:  python3 make_figures.py
Needs: Python 3, pandas, matplotlib.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
ISOLATES = [f"EC{i:02d}" for i in range(1, 11)]
N = len(ISOLATES)

# Colours (colour-blind checked palette, first three categorical slots)
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "svg.fonttype": "none",
})
GENOTYPE_NOTE = ("Genotype only: AMRFinderPlus 4.2.7 (database 2026-10-29.1) detections. "
                 "No susceptibility testing data; detection does not mean the isolate is resistant.")


def save(fig, stem):
    for ext in ("png", "svg", "pdf"):
        fig.savefig(HERE / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


hits = pd.read_csv(RES / "amr_hits_curated.tsv", sep="\t")
matrix = pd.read_csv(RES / "amr_gene_by_isolate_matrix.tsv", sep="\t")

# Each isolate/element pair counted once (a gene present twice in a genome counts as 1)
uniq = hits.drop_duplicates(["Sample_ID", "Element symbol"]).copy()
uniq["Group"] = uniq["Kind"].map({"gene": "gene", "point mutation": "mutation"})
uniq.loc[(uniq["Kind"] == "gene") & (uniq["Scope"] == "plus"), "Group"] = "plus"

# ---------------- Figure 1: features per isolate (stacked bar) ----------------
GROUPS = [("gene", "Acquired AMR genes (core)", BLUE),
          ("mutation", "Point mutations (core)", ORANGE),
          ("plus", "Chromosomal 'plus' genes (intrinsic)", AQUA)]
counts = (uniq.groupby(["Sample_ID", "Group"]).size().unstack(fill_value=0)
          .reindex(index=ISOLATES, columns=[g for g, _, _ in GROUPS], fill_value=0))
counts.to_csv(HERE / "fig1_counts_per_isolate.tsv", sep="\t")

fig, ax = plt.subplots(figsize=(7.5, 4.2))
bottom = pd.Series(0, index=ISOLATES)
for key, label, col in GROUPS:
    ax.bar(ISOLATES, counts[key], bottom=bottom, color=col, label=label,
           width=0.62, edgecolor="white", linewidth=1.2)
    bottom += counts[key]
for x, tot in enumerate(bottom):
    ax.text(x, tot + 0.3, str(tot), ha="center", va="bottom", fontsize=8, color=INK)
ax.set_ylabel("Number of distinct AMR features detected")
ax.set_xlabel("Isolate")
ax.set_ylim(0, bottom.max() * 1.15)
ax.yaxis.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)
ax.set_title(f"Figure 1. AMR-associated features detected per isolate (n = {N} E. coli genomes)",
             loc="left", fontsize=10.5, color=INK)
ax.legend(frameon=False, fontsize=8, loc="upper right")
fig.text(0, -0.17, "Counts are distinct elements per isolate (a gene seen twice in one genome counts once). "
         "Only Type = AMR hits.\n" + GENOTYPE_NOTE, fontsize=7, color=MUTED, ha="left", va="top",
         transform=ax.transAxes)
save(fig, "fig1_amr_features_per_isolate")

# ---------------- Figure 2: presence/absence heatmap ----------------
sections = [("Acquired genes (core)", (matrix.Kind == "gene") & (matrix.Scope == "core")),
            ("Point mutations (core)", matrix.Kind == "point mutation"),
            ("'Plus' genes", (matrix.Kind == "gene") & (matrix.Scope == "plus"))]
blocks, row_labels, bounds = [], [], []
for title, mask in sections:
    sub = matrix[mask].sort_values(["Class", "Element"])
    bounds.append((title, len(row_labels), len(row_labels) + len(sub)))
    blocks.append(sub[ISOLATES])
    row_labels += [f"{e}  [{c.lower()}]" for e, c in zip(sub.Element, sub.Class)]
data = pd.concat(blocks).to_numpy()

fig, ax = plt.subplots(figsize=(6.8, 0.2 * len(row_labels) + 1.6))
ax.imshow(data, cmap=ListedColormap(["#f0f0f0", "#1c5cab"]), aspect="auto",
          interpolation="nearest", vmin=0, vmax=1)
ax.set_xticks(range(N)); ax.set_xticklabels(ISOLATES)
ax.xaxis.tick_top(); ax.tick_params(length=0)
ax.set_yticks(range(len(row_labels))); ax.set_yticklabels(row_labels, fontsize=7.5)
ax.set_xticks([x - 0.5 for x in range(1, N)], minor=True)
ax.set_yticks([y - 0.5 for y in range(1, len(row_labels))], minor=True)
ax.grid(which="minor", color="white", linewidth=1.5); ax.tick_params(which="minor", length=0)
for s in ax.spines.values(): s.set_visible(False)
for title, start, end in bounds:
    if start: ax.axhline(start - 0.5, color=INK, linewidth=1.4)
    ax.text(N - 0.3, (start + end - 1) / 2, title, rotation=270, va="center", ha="left",
            fontsize=8, color=INK)
ax.set_title(f"Figure 2. AMR gene and mutation presence/absence across {N} E. coli isolates",
             loc="left", fontsize=10.5, color=INK, pad=24)
ax.legend(handles=[Patch(color="#1c5cab", label="Detected"),
                   Patch(facecolor="#f0f0f0", edgecolor="#bbbbbb", label="Not detected")],
          frameon=False, fontsize=8, ncol=2, loc="upper left", bbox_to_anchor=(0, -0.01))
fig.text(0, -0.035 - 0.8 / len(row_labels), "Rows: AMRFinderPlus element [database drug class]. "
         "Source: amr_gene_by_isolate_matrix.tsv.\n" + GENOTYPE_NOTE,
         fontsize=7, color=MUTED, ha="left", va="top", transform=ax.transAxes)
save(fig, "fig2_amr_presence_absence_heatmap")

# ---------------- Figure 3: drug classes ----------------
core = uniq[uniq["Scope"] == "core"]
by_class = pd.DataFrame({
    "gene": core[core.Kind == "gene"].groupby("Class")["Sample_ID"].nunique(),
    "mutation": core[core.Kind == "point mutation"].groupby("Class")["Sample_ID"].nunique(),
}).fillna(0).astype(int)
by_class["any"] = core.groupby("Class")["Sample_ID"].nunique()
by_class = by_class.sort_values(["any", "gene"], ascending=True)
by_class.to_csv(HERE / "fig3_drug_class_counts.tsv", sep="\t")

fig, axes = plt.subplots(1, 2, figsize=(8.2, 0.34 * len(by_class) + 1.6), sharey=True)
y = range(len(by_class))
for ax, (col, label, colr) in zip(axes, [("gene", "Acquired AMR genes", BLUE),
                                        ("mutation", "Point mutations", ORANGE)]):
    ax.barh(y, by_class[col], color=colr, height=0.6)
    for yi, v in zip(y, by_class[col]):
        if v: ax.text(v + 0.15, yi, str(v), va="center", fontsize=8, color=INK)
    ax.set_xlim(0, N); ax.set_xticks(range(0, N + 1, 2))
    ax.xaxis.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)
    ax.set_title(label, fontsize=9.5, color=INK, loc="left")
    ax.set_xlabel(f"Isolates with ≥1 detection (of {N})")
axes[0].set_yticks(list(y))
axes[0].set_yticklabels([c.title().replace("/", " / ") for c in by_class.index])
fig.suptitle("Figure 3. Drug classes assigned by the AMRFinderPlus database to detected features",
             x=0.0, ha="left", fontsize=10.5, color=INK, y=1.0)
fig.tight_layout()
fig.text(0, -0.01, "Each bar: number of isolates with at least one core-scope feature in that class. "
         "Chromosomal 'plus' genes (blaEC, acrF, emrD, mdtM) excluded.\n"
         "Classes are database annotations, not susceptibility test results. " + GENOTYPE_NOTE.split(". ", 1)[0] + ".",
         fontsize=7, color=MUTED, ha="left", va="top")
save(fig, "fig3_amr_drug_classes")
print(counts.assign(total=counts.sum(axis=1))); print(by_class)
