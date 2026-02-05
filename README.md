# Tableau Agent 🕵️‍♂️📊

An automated data pipeline for Tableau, designed to turn raw CSV data into interactive maps and visualizations instantly.

## Architecture

This project is organized as a modular Python agent:

- **`tableau_agent/core/`**: The brain. Contains generic modules for:
  - `data_processor.py`: Cleaning and address construction.
  - `geocoder.py`: Intelligent geocoding and Hyper file generation.
  - `visualizer.py`: Automatic chart generation.
- **`projects/`**: Workspace for distinctive data analysis projects.
- **`main.py`**: The CLI entry point to launch new projects.

## Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd tableau-agent
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To process a new dataset, run the `main.py` script:

```bash
python main.py projects/traffic_analysis/data/source.csv \
  --project_name "traffic_analysis" \
  --street_col "Street" \
  --city_col "City" \
  --block_col "Block Number"
```

## Outputs

For each project, the agent generates:
1. **Cleaned CSV**: Ready for Tableau.
2. **Interactive Map (.html)**: Python-based browser map to preview data.
3. **Hyper File (.hyper)**: Native Tableau file with exact geocoded coordinates (Professional).
4. **Geocoded CSV (.csv)**: Native file for Tableau Public (Free).
5. **Hotspot Chart (.png)**: Quick visual insight.

## Requirements

- Python 3.9+
- Tableau Desktop (Optional, for .hyper files)
