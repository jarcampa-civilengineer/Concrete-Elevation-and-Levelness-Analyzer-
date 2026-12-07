# Concrete Elevation and Levelness Analyzer

A small, modular Python CLI application for documenting concrete elevation survey points and screening measured deviations against a user-entered tolerance.

## Features
- Record project, slab/area, survey point, date, design elevation and measured elevation.
- Calculate signed elevation deviation in inches.
- Compare absolute deviation against the tolerance entered for each point.
- Summarize measurements by area, including average deviation, maximum absolute deviation, elevation range, and count within/outside tolerance.
- Persist records in JSON and export CSV and HTML reports.

## Project structure
```text
concrete_elevation_levelness_analyzer/
├── main.py
├── models.py
├── validators.py
├── storage.py
├── levelness_manager.py
├── report_generator.py
├── data/
└── reports/
```

## Requirements
- Python 3.9 or newer
- No third-party packages required

## Run
Open a terminal in this folder and execute:
```bash
python main.py
```

## Calculation
Signed deviation is calculated as:

`Deviation (in) = (Measured elevation (ft) - Design elevation (ft)) x 12`

The record is marked within tolerance when the absolute deviation is less than or equal to the tolerance entered by the user.

## Important engineering note
This tool is intended for field documentation and preliminary screening only. It does not independently establish compliance with ACI, ASTM, project specifications, FF/FL floor-flatness requirements, or survey acceptance criteria. Confirm the datum, benchmark, survey method, instrument calibration, measurement grid, units, and applicable project tolerances before interpreting results. It is not a substitute for approved plans, specifications, a qualified surveyor, or the engineer of record.
