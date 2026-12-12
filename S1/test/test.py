import subprocess
import sys


def run_cli(csv_path):
    return subprocess.run(
        [sys.executable, "telemetry.py", "--input", csv_path],
        capture_output=True,
        text=True,
    )


def test_file_valido():
    output = run_cli("./test/valid.csv")
    assert output.returncode == 0
    assert "Max value: 3" in output.stdout
    assert "Mean value: 2.0" in output.stdout
    assert "Total rows: 3" in output.stdout


def test_file_assente():
    output = run_cli("./test/nonexistent.csv")
    assert output.returncode == 1
    assert "Error: File not found." in output.stdout


def test_file_vuoto():
    output = run_cli("./test/empty.csv")
    assert output.returncode == 2
    assert "Error: No rows found in the CSV file." in output.stdout


def test_colonna_mancante():
    output = run_cli("./test/missing_column.csv")
    assert output.returncode == 3
    assert "Error: 'value' column not found in the CSV file." in output.stdout


def test_valore_non_intero():
    output = run_cli("./test/invalid_value.csv")
    assert output.returncode == 4
    assert "Error: Invalid value in the 'value' column." in output.stdout
