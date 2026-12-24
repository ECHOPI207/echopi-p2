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
conda config --set channel_priority strict     # or: conda env create --strict-channel-priority ...
conda env create -f environment.yml
conda activate echopi-p2
samtools --version   # must read 1.19.2
fastqc --version     # must read 0.12.1
python --version     # must read 3.11.x
R --version          # first line must read 4.4.x
```

Strict channel priority has to be set here, on the command line or in
`.condarc`, and not in `environment.yml`. Conda's environment-file reader
accepts only `name`, `channels`, `dependencies`, `variables` and `prefix`, and
strips any other top-level key with a warning, so a `channel_priority:` line in
the file does nothing. The line is kept in `environment.yml` as a comment, to
record the intent.

## What the lock file is, and is not

`environment.lock.yml` is a `conda env export --no-builds` dump: it names every
package and dependency that was resolved, with versions but **without build
strings or hashes**. That records what was installed; it does not guarantee that
a rebuild resolves to the same builds, so it is not a lock in the
`conda list --explicit` or conda-lock sense. Two other things to know about it:

- it lists `bioconda` before `conda-forge`, the opposite of `environment.yml`,
  because that is the order conda reported, not the order to solve in;
- its last line is a `prefix:` path from the machine it was built on. Conda
  ignores `prefix` when the file is used with `-n` or `--prefix`; ignore it when
  reading the file.

Solved on **linux-64** on **2026-12-01**.

## Run the analysis

```bash
python scripts/gc_check.py
```

Expected output: `55.55555555555556` (55.6%). Any other number means
something is wrong — stop and find out why before continuing. The recorded
result is in `results/gc_result.txt`.

The script resolves `data/toy.fasta` from its own location, so it gives the
same answer from any folder. Only A, T, G and C are counted: N and the other
IUPAC ambiguity codes count in the denominator but never as G or C, which is
right for a clean teaching sequence and wrong for real reads.

## Tests

```bash
pip install pytest
python -m pytest tests -q
```

Six tests pin the expected answer (5 of 9 bases), the empty-sequence case, the
ambiguity-code behaviour, that the script runs from any directory, and that
`results/gc_result.txt` matches what the script prints today. They run on
Python 3.11 and 3.12 in GitHub Actions on every push.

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
