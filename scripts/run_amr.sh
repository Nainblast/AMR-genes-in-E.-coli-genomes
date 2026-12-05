#!/bin/bash
s=$1
~/src/amr/amrfinder -d ~/amrdb/latest -n fasta/$s.fna -O Escherichia --plus --name $s --threads 2 -o amrfinder/$s.tsv --mutation_all amrfinder/$s.mutall.tsv > amrfinder/$s.log 2>&1
echo "$s exit=$?"
