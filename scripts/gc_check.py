"""Project 2 check script: GC content of the teaching sequence in data/toy.fasta.

Expected result: 55.6% (ATGCGTACG: 9 bases, 5 of them G or C — verified
base by base in Course 1, Lecture 5). Any other number means something is
wrong: stop and find out why before continuing.

The path is resolved from this file, not from the working directory, so the
script gives the same answer whichever folder you run it from. That is part of
what "a colleague can rebuild this without asking a single question" means.

Only A, T, G and C are counted. N and the other IUPAC ambiguity codes are
counted in the denominator but never as G or C, which is the right behaviour
for a clean teaching sequence and the wrong one for real reads.
"""
from pathlib import Path

FASTA = Path(__file__).resolve().parents[1] / "data" / "toy.fasta"


def read_sequence(path=FASTA):
    """Return the concatenated sequence of a single-record FASTA file."""
    with open(path) as f:
        return "".join(line.strip() for line in f if not line.startswith(">"))


def gc_content(seq):
    """Percentage of bases that are G or C."""
    seq = seq.upper()
    if len(seq) == 0:
        return 0.0
    return 100.0 * (seq.count("G") + seq.count("C")) / len(seq)


if __name__ == "__main__":
    print(gc_content(read_sequence()))
