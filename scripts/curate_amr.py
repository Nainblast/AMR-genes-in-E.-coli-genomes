"""Curate AMRFinderPlus output into a hit table and gene x isolate 0/1 matrix.
Usage: python3 curate_amr.py <amrfinder_dir> <fasta_dir> <metadata.csv> <out_dir>"""
import csv, glob, os, sys, collections
amr_dir, fa_dir, meta, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
acc = {r['Sample_ID']: r['Assembly_accession'] for r in csv.DictReader(open(meta))}
samples = sorted(acc)
# replicon label per contig from FASTA headers
rep = {}
for s in samples:
    for line in open(os.path.join(fa_dir, s + '.fna')):
        if line.startswith('>'):
            cid, desc = line[1:].split(' ', 1)
            if 'chromosome' in desc: rep[cid] = 'chromosome'
            elif 'plasmid' in desc: rep[cid] = 'plasmid ' + desc.split('plasmid ', 1)[1].split(',')[0]
            else: rep[cid] = 'unknown'
allrows = []
for s in samples:
    allrows += list(csv.DictReader(open(os.path.join(amr_dir, s + '.tsv')), delimiter='\t'))
with open(os.path.join(out, 'amrfinder_all_hits_combined.tsv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(allrows[0].keys()) + ['Replicon'], delimiter='\t')
    w.writeheader()
    for r in allrows: w.writerow({**r, 'Replicon': rep.get(r['Contig id'], 'unknown')})
def kind(r):
    if r['Subtype'].startswith('POINT'): return 'point mutation'
    return 'gene'
def note(r):
    n = []
    if r['Subtype'] == 'POINT_DISRUPT': n.append('disrupting mutation (frameshift/stop) in this gene')
    if r['Method'] == 'INTERNAL_STOP': n.append('gene detected but has an internal stop codon; likely not functional')
    if r['Method'].startswith('PARTIAL'): n.append('partial hit')
    if r['Scope'] == 'plus' and r['Subtype'] == 'AMR': n.append('plus-scope gene, usually chromosomal/intrinsic in E. coli')
    if r['Method'] == 'BLASTX' and r['Subtype'] == 'AMR': n.append('not an exact match; closest reference shown')
    return '; '.join(n)
hits = [r for r in allrows if r['Type'] == 'AMR']
cols = ['Sample_ID','Assembly_accession','Element symbol','Element name','Kind','Scope','Class','Subclass','Method',
        '% Coverage of reference','% Identity to reference','Contig id','Replicon','Start','Stop','Closest reference accession','Curation_note']
with open(os.path.join(out, 'amr_hits_curated.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(cols)
    for r in sorted(hits, key=lambda r: (r['Name'], r['Class'], r['Element symbol'])):
        w.writerow([r['Name'], acc[r['Name']], r['Element symbol'], r['Element name'], kind(r), r['Scope'], r['Class'], r['Subclass'],
                    r['Method'], r['% Coverage of reference'], r['% Identity to reference'], r['Contig id'], rep.get(r['Contig id'],'unknown'),
                    r['Start'], r['Stop'], r['Closest reference accession'], note(r)])
info = {}
pres = collections.defaultdict(set); where = collections.defaultdict(set); notes = collections.defaultdict(set)
for r in hits:
    e = r['Element symbol']
    info[e] = (kind(r), r['Scope'], r['Class'], r['Subclass'])
    pres[e].add(r['Name']); where[e].add(rep.get(r['Contig id'], 'unknown').split(' ')[0])
    if note(r): notes[e].add(r['Name'] + ': ' + note(r))
order = sorted(info, key=lambda e: (info[e][0] != 'gene', info[e][1] != 'core', info[e][2], e))
with open(os.path.join(out, 'amr_gene_by_isolate_matrix.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['Element','Kind','Scope','Class','Subclass'] + samples + ['N_isolates','Replicon(s)','Notes'])
    for e in order:
        w.writerow([e, *info[e]] + [1 if s in pres[e] else 0 for s in samples] + [len(pres[e]), '/'.join(sorted(where[e])), ' | '.join(sorted(notes[e]))])
with open(os.path.join(out, 'amr_counts_per_isolate.tsv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['Sample_ID','Assembly_accession','Acquired_core_genes','Plus_scope_genes','Point_mutations','Classes_of_core_genes'])
    for s in samples:
        hs = [r for r in hits if r['Name'] == s]
        core = {r['Element symbol'] for r in hs if kind(r)=='gene' and r['Scope']=='core'}
        plus = {r['Element symbol'] for r in hs if kind(r)=='gene' and r['Scope']=='plus'}
        pts = {r['Element symbol'] for r in hs if kind(r)!='gene'}
        cls = sorted({r['Class'] for r in hs if kind(r)=='gene' and r['Scope']=='core'})
        w.writerow([s, acc[s], len(core), len(plus), len(pts), ';'.join(cls)])
