# Visualizing Traffic Data in Tableau

This guide explains how to import the processed traffic data into Tableau and map the locations.

## Prerequisites
- **Processed Data**: `police_data_tableau_ready.csv` (Created in your workspace)
- **Tableau Desktop** (or Tableau Public)

## Steps

### Option 1: The Precise Way (Best for Patterns)
The `start.py` script automatically generated two files with exact Latitude/Longitude coordinates for the top hotspots.
- **Tableau Professional**: Use `equipment_violations_geocoded.hyper`
- **Tableau Public (Free)**: Use `equipment_violations_geocoded.csv`

1.  **Open the file**:
    -   **Tableau Public**: Open Tableau -> Connect -> **Text file** -> Select `equipment_violations_geocoded.csv`.
    -   You will see the data grid. **Crucial Step**: Look at the bottom orange tab that says **"Sheet 1"**. Click it to go to the visualization canvas.
    -   *Tableau Pro*: Double-click the `.hyper` file.
2.  **Configure Map (Inside Sheet 1)**:
    -   You will see `Latitude` and `Longitude` columns.
    -   Drag **Longitude** to Columns and **Latitude** to Rows.
    -   *Note*: If Tableau interprets them as numbers, right-click -> Geographic Role -> **Latitude/Longitude**.
3.  Drag **Street** to Detail.
4.  Drag **Count** to **Size** or **Color**.
5.  Change the Mark type to **Density** (Heatmap).
    *   Adjust color/intensity to see the glowing hotspots.

### Option 2: The Manual Way (Using CSV)
If you want to work with the full dataset (CSV):

1. Open Tableau.
2. Under **Connect**, select **Text file**.
3. Navigate to your workspace and select `police_data_tableau_ready.csv`.
4. Verify the data loads and you see the `Full Address` column.

### 2. Configure Density Map (Hotspots) - **Recommended**
Since we want to visualize "patterns" of equipment failure:
1. Drag **Longitude (generated)** to columns and **Latitude (generated)** to rows.
2. Drag **City Clean** to the Detail marks.
3. *Critical*: Drag **Street** to **Detail**. (This puts all street points on the map).
4. Change the **Marks** type from "Automatic" or "Map" to **Density** (this creates the Heatmap effect).
5. Drag **Number of Records** (or count of the table) to **Color**.
6. Click **Color** -> **Border** -> None.
7. Change the Color Palette to **Density Multi-Color** (Inferno or Magma work well for dark backgrounds).
8. Adjust the **Intensity** and **Opacity** sliders until you see glowing "hotspots".
   - *These glowing areas represent streets with high frequency of equipment violations.*

### 3. Customize Map Style (Mac Interface Request)
1. Go to **Map** menu -> **Map Layers**.
2. Under **Background**, select **Dark** (for high contrast with the heatmap).
3. **Washout**: Set to roughly 20-30% if you want the streets visible but subtle.
4. Uncheck "Terrain", "State/Province Borders" to keep it clean.
5. The result mimics a high-end "Dark Mode" data dashboard often seen in Apple/Mac design languages.

### 4. Create Dashboard & Export
1. Create a **New Dashboard**.
2. Drag your map sheet onto the canvas. Set size to "Automatic".
3. Add a floating Title: "Vehicle Maintenance Hotspots".
4. To Export:
   - Click **Dashboard** (top menu) -> **Export Image**.
   - Save as PNG.
   - Or **File** -> **Print to PDF**.

![Generated Hotspot Preview](images/equipment_violation_hotspots.png)
*Above: A Python-generated preview showing the top streets (Hotspots) which matches the data you will see on the map.*

## Notes
- To get precise dots for every stop, we would ideally need Latitude and Longitude. Since the source data didn't have them, we are limited to the granularity Tableau can resolve (City level unless customized).
- `police_data_tableau_ready.csv` is located in your root workspace.
