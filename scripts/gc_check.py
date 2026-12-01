"""Project 2 check script: GC content of the teaching sequence in data/toy.fasta.

Expected result: 55.6% (ATGCGTACG: 9 bases, 5 of them G or C — verified
base by base in Course 1, Lecture 5). Any other number means something is
wrong: stop and find out why before continuing.
"""
def gc_content(seq):
    seq = seq.upper()
    if len(seq) == 0:
        return 0.0
    return 100.0 * (seq.count("G") + seq.count("C")) / len(seq)

with open("data/toy.fasta") as f:
    seq = "".join(line.strip() for line in f if not line.startswith(">"))

print(gc_content(seq))
