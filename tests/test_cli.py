from click.testing import CliRunner
from src.biomass_pyrolysis_model.cli import cli

def test_simulate_runs():
    runner = CliRunner()
    result = runner.invoke(cli, [
        "simulate",
        "--temp-time-curve", "calibration_data/example_temp_curve.csv",
        "--material", "wood:general",
        "-o", "results.json"
    ])
    assert result.exit_code == 0
    assert "Running dummy simulation" in result.output