import click
from pathlib import Path
import json

@click.group()
def cli():
    """Biomass Pyrolysis Modeling CLI (prototype)."""
    pass

@cli.command()
@click.option("--temp-time-curve", type=click.Path(exists=True, dir_okay=False), required=True,
              help="CSV file with temperature–time curve.")
@click.option("--material", default="wood:general", show_default=True,
              help="Material preset (e.g. wood:general, wood:beech).")
@click.option("-o", "--output", type=click.Path(dir_okay=False), default="results.json",
              help="Output file for simulation results.")
def simulate(temp_time_curve, material, output):
    """
    Run a dummy pyrolysis simulation.
    Currently just writes a stub result.
    """
    config = {
        "temp_time_curve": temp_time_curve,
        "material": material,
        "output": output
    }
    click.echo("Running dummy simulation with options:")
    click.echo(json.dumps(config, indent=2))

    Path(output).write_text(json.dumps({"status": "success", "data": []}, indent=2))
    click.echo(f"Stub results written to {output}")