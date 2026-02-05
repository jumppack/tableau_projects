import argparse
import os
import sys
from tableau_agent.core.data_processor import DataProcessor
from tableau_agent.core.geocoder import GeocoderMap
from tableau_agent.core.visualizer import Visualizer

def main():
    parser = argparse.ArgumentParser(description="Tableau Agent: Automated Data Pipeline")
    parser.add_argument("input_file", help="Path to input CSV file")
    parser.add_argument("--project_name", help="Name of the project output folder", required=True)
    parser.add_argument("--street_col", help="Name of street column", required=True)
    parser.add_argument("--city_col", help="Name of city column", required=True)
    parser.add_argument("--block_col", help="Name of block column", default=None)
    
    args = parser.parse_args()
    
    # 1. Setup Project Structure
    base_dir = os.path.join("projects", args.project_name)
    data_dir = os.path.join(base_dir, "data")
    out_dir = os.path.join(base_dir, "output")
    
    os.makedirs(data_dir, exist_ok=True)
    os.makedirs(out_dir, exist_ok=True)
    
    print(f"Initialized project: {args.project_name}")
    
    # 2. Process Data
    processor = DataProcessor(args.input_file)
    if not processor.load_data():
        sys.exit(1)
        
    processor.create_address_field(
        block_col=args.block_col,
        street_col=args.street_col,
        city_col=args.city_col
    )
    
    clean_path = os.path.join(out_dir, "clean_data.csv")
    processor.save_clean_data(clean_path)
    
    # 3. Visualize
    viz = Visualizer(processor.df)
    chart_path = os.path.join(out_dir, "hotspots_chart.png")
    viz.generate_hotspot_chart(args.street_col, limit=20, title=f"Top Streets in {args.project_name}", output_path=chart_path)
    
    # 4. Geocode & Map
    geo = GeocoderMap(processor.df)
    hotspots = geo.isolate_hotspots(args.street_col, limit=50) # Limit to 50 for demo speed
    
    # Heuristic for suffix - assuming Long Beach for now based on current context, 
    # but ideally this should be smarter or parameterized
    geo.geocode_locations(hotspots, address_suffix=f", {processor.df[args.city_col].mode()[0]}, CA")
    
    geo.create_interactive_map(os.path.join(out_dir, "map_interactive.html"))
    geo.export_hyper(os.path.join(out_dir, "geocoded_data.hyper"))
    geo.export_csv(os.path.join(out_dir, "geocoded_data.csv"))
    
    print("\nProject Complete!")
    print(f"Outputs located in: {out_dir}")

if __name__ == "__main__":
    main()
