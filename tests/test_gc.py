"""Tests for the Project 2 GC check.

These pin the expected answer stated in the README (5 of 9 bases) and the fact
that the script does not depend on the working directory, which was the one
thing stopping a colleague from rebuilding it anywhere.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import gc_check  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def test_teaching_sequence_is_five_of_nine():
    seq = gc_check.read_sequence()
    assert seq == "ATGCGTACG"
    assert sum(seq.count(b) for b in "GC") == 5
    assert len(seq) == 9


def test_expected_percentage():
    assert gc_check.gc_content("ATGCGTACG") == 100.0 * 5 / 9


def test_empty_sequence_does_not_divide_by_zero():
    assert gc_check.gc_content("") == 0.0


def test_ambiguity_codes_are_not_counted_as_gc():
    assert gc_check.gc_content("GCNN") == 50.0


def test_script_runs_from_any_directory(tmp_path):
    """The old version read data/toy.fasta relative to the shell's folder."""
    out = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "gc_check.py")],
        cwd=tmp_path, capture_output=True, text=True, check=True,
    )
    assert out.stdout.strip() == str(100.0 * 5 / 9)


def test_recorded_result_matches_the_script():
    recorded = (ROOT / "results" / "gc_result.txt").read_text()
    assert str(gc_check.gc_content(gc_check.read_sequence())) in recorded
