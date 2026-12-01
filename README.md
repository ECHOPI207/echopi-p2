# Project 2 — A Reproducible Environment and GitHub Repo

A small, fully reproducible bioinformatics project: a pinned conda
environment, one GC-content check script, and its teaching data.

## The question

Can a colleague rebuild this analysis without asking a single question?

## Data

`data/toy.fasta` holds one teaching sequence, `ATGCGTACG` (9 bases), from
Course 1, Lecture 5, where its GC content was verified base by base:
5 of 9 bases are G or C, so the expected result is **55.6%**.

## Rebuild the environment

```bash
conda env create -f environment.yml
conda activate echopi-p2
samtools --version   # must read 1.19.2
fastqc --version     # must read 0.12.1
python --version     # must read 3.11.x
R --version          # first line must read 4.4.x
```

`environment.lock.yml` records the full resolved environment (every package
and dependency, without build numbers) exactly as built here.

## Run the analysis

```bash
python scripts/gc_check.py
```

Expected output: `55.55555555555556` (55.6%). Any other number means
something is wrong — stop and find out why before continuing. The recorded
result is in `results/gc_result.txt`.

## Tools and versions

| Tool | Version |
|---|---|
| Python | 3.11 |
| R (r-base) | 4.4 |
| samtools | 1.19.2 |
| FastQC | 0.12.1 |

## Solver note (2026-12-01)

The lecture pins `r-base=4.5`, but on 2026-12-01 the solver reported a real
conflict: samtools 1.19.2 requires libzlib <1.3.0, while r-base 4.5.x
requires libzlib >=1.3.1. The channel order (conda-forge, then bioconda,
strict priority) was checked first and was correct, so the least important
pin was relaxed: `r-base` 4.5 → 4.4. samtools stays at 1.19.2, the version
Course 1 actually ran. The environment was then built from this file, all
four version checks passed, and the check script printed the expected
55.55555555555556.
