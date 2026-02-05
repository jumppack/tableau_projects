# AI Agent Context & Handoff Protocol 🤖📁

**Read this file first if you are an AI agent picking up this project.**

## Project Overview
This repository hosts the **Tableau Agent**, a modular Python framework designed to automate the cleaning, analysis, and visualization of tabular data for Tableau.

## Architecture
- **`tableau_agent/`**: The core python package.
    - `core/data_processor.py`: Heuristic-based data cleaning (Address generation).
    - `core/geocoder.py`: Lat/Long generation using Nominatim and Tableau Hyper API.
    - `core/visualizer.py`: Matplotlib/Seaborn chart generation.
- **`projects/`**: The workspace for individual data projects.
    - Structure: `projects/<project_name>/data/` (Input) and `projects/<project_name>/output/` (Results).
- **`docs/`**: User-facing documentation and guides.

## Completed Work
- **Infrastructure**: The `main.py` CLI is fully functional.
- **Project 1**: `traffic_analysis` (Long Beach Police Data).
    - Status: Complete.
    - Insights: Equipment violation hotspots identified; Time-of-day trends analyzed.

## How to Assist the User (Standard Operating Procedure)

### Scenario 1: User brings new data
1.  **Ask for the file**: Request the CSV file.
2.  **Identify Columns**: Ask or check for `Street`, `City`, and `Block` columns (for generic cleaning).
3.  **Run Pipeline**: Execute the CLI:
    ```bash
    python main.py projects/<new_project>/data/source.csv --project_name "<new_project>" --street_col "Street Name" ...
    ```
4.  **Explain Outputs**: Tell the user that the agent generated:
    -   `clean_data.csv` (Tableau Ready)
    -   `interactive_map.html` (Immediate Preview)
    -   `geocoded_data.hyper` (Tableau Pro)
    -   `geocoded_data.csv` (Tableau Public)

### Scenario 2: User needs Tableau help
1.  **Refer to Guides**: The `docs/` folder is your knowledge base.
    -   Use `docs/tableau_visualization_guide.md` to explain how to import data and make maps.
    -   If the user is on **Tableau Public**, specifically point them to "Option 2" (CSV method) in that guide.

### Scenario 3: Extending the Brain
-   If adding new analysis (e.g., Sentiment Analysis), add a new module in `tableau_agent/core/` and update `main.py` to include it in the pipeline.
