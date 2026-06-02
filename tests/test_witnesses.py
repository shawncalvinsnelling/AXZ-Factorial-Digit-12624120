from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WITNESSES = ROOT / "data" / "witnesses_1_to_522.tsv"


def test_witness_file_boundary():
    lines = WITNESSES.read_text().splitlines()
    assert lines[0] == "n\texpression"
    assert len(lines) == 523
    assert lines[-1].startswith("522\t")


def test_stated_boundary_witness_value():
    assert (12+(6+(24*(1+20)))) == 522
