from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WITNESSES = ROOT / "data" / "witnesses_1_to_4123.tsv"


def test_witness_file_boundary():
    lines = WITNESSES.read_text().splitlines()
    assert lines[0] == "n\texpression"
    assert len(lines) == 4124
    assert lines[-1].startswith("4123\t")


def test_stated_boundary_witness_value():
    assert (1+((4+(9*((1+(6-2))*5)))*(3*6))) == 4123
