# Biomass Pyrolysis Model

A Python-based simulation framework for biomass pyrolysis (prototype).  
Currently only a CLI interface with dummy functionality is implemented.

## Usage

```bash
python biomass-pyrolysis-model.py simulate \
    --temp-time-curve calibration_data/example_temp_curve.csv \
    --material wood:general \
    -o results.json