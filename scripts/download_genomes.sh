#!/usr/bin/env bash
# Download the 10 genome assemblies analysed in this project from NCBI Datasets.
# Usage: bash scripts/download_genomes.sh [outdir]      (default: data/raw_genomes)
# Needs: curl, unzip. Checksums of the files used here: results/fasta_md5.txt
set -euo pipefail
OUT=${1:-data/raw_genomes}
mkdir -p "$OUT"
i=0
while read -r acc; do
  i=$((i+1))
  id=$(printf "EC%02d" "$i")
  echo "[$id] $acc"
  curl -fsSL -o "$OUT/$id.zip" \
    "https://api.ncbi.nlm.nih.gov/datasets/v2/genome/accession/$acc/download?include_annotation_type=GENOME_FASTA"
  unzip -o -q -d "$OUT/${id}_unz" "$OUT/$id.zip"
  find "$OUT/${id}_unz" -name '*.fna' -exec mv {} "$OUT/$id.fna" \;
  rm -rf "$OUT/${id}_unz" "$OUT/$id.zip"
done < metadata/accessions.txt
echo "Done. Verify with: md5sum -c results/fasta_md5.txt   (run from $OUT)"
