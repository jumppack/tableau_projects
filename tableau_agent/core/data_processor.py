import pandas as pd
import os

class DataProcessor:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self.output_df = None

    def load_data(self):
        print(f"Loading {self.filepath}...")
        try:
            self.df = pd.read_csv(self.filepath, low_memory=False)
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False

    def check_geo_columns(self):
        """Checks for lat/lon or address components"""
        cols = self.df.columns.str.lower()
        has_coord = any('lat' in c for c in cols) and any('lon' in c for c in cols)
        print(f"Direct coordinates found: {has_coord}")
        return has_coord

    def create_address_field(self, block_col=None, street_col=None, city_col=None, state_default="CA"):
        """Creates a 'Full Address' column from components"""
        if not all([self.df is not None, street_col, city_col]):
            print("Missing dataframe or required columns.")
            return

        print("Generating Full Address column...")
        
        # Clean Block
        def clean_block(val):
            if pd.isna(val): return ""
            try: return str(int(float(val)))
            except: return str(val)

        block_data = self.df[block_col].apply(clean_block) if block_col else ""
        street_data = self.df[street_col].fillna('').astype(str).str.strip()
        city_data = self.df[city_col].fillna('').astype(str).str.strip()
        
        self.df['Full Address'] = (
            block_data + " " + street_data + ", " + city_data + ", " + state_default
        ).str.strip()
        
        print("Sample Address:", self.df['Full Address'].iloc[0])

    def save_clean_data(self, output_path):
        if self.df is not None:
            self.df.to_csv(output_path, index=False)
            print(f"Saved cleaned data to {output_path}")
