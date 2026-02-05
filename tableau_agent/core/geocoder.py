import pandas as pd
import folium
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
from tableauhyperapi import HyperProcess, Telemetry, Connection, CreateMode, NOT_NULLABLE, SqlType, TableDefinition, Inserter

class GeocoderMap:
    def __init__(self, dataframe):
        self.df = dataframe
        self.mapped_df = None

    def isolate_hotspots(self, street_col, limit=50):
        """Aggregates top N locations to geocode"""
        print(f"Identifying top {limit} hotspots...")
        top_locs = self.df[street_col].value_counts().head(limit).reset_index()
        top_locs.columns = ['Street', 'Count']
        return top_locs

    def geocode_locations(self, df_hotspots, address_suffix=", Long Beach, CA"):
        """Geocodes validation"""
        geolocator = Nominatim(user_agent="tableau_agent_geocoder", timeout=10)
        geocode_robust = RateLimiter(geolocator.geocode, min_delay_seconds=1.5)
        
        print("Geocoding addresses...")
        df_hotspots['Full_Query'] = df_hotspots['Street'] + address_suffix
        
        results = []
        for addr in df_hotspots['Full_Query']:
            try:
                res = geocode_robust(addr)
                results.append(res)
            except Exception as e:
                print(f"Failed: {addr}")
                results.append(None)
        
        df_hotspots['location'] = results
        df_hotspots['Latitude'] = df_hotspots['location'].apply(lambda loc: loc.latitude if loc else None)
        df_hotspots['Longitude'] = df_hotspots['location'].apply(lambda loc: loc.longitude if loc else None)
        
        self.mapped_df = df_hotspots.dropna(subset=['Latitude', 'Longitude'])
        print(f"Geocoded {len(self.mapped_df)} locations.")
        return self.mapped_df

    def create_interactive_map(self, output_html):
        if self.mapped_df is None:
            print("No geocoded data.")
            return

        print("Generating Folium Map...")
        # Auto-center
        center_lat = self.mapped_df['Latitude'].mean()
        center_lon = self.mapped_df['Longitude'].mean()
        
        m = folium.Map(location=[center_lat, center_lon], zoom_start=13, tiles='CartoDB dark_matter')
        
        for idx, row in self.mapped_df.iterrows():
            folium.CircleMarker(
                location=[row['Latitude'], row['Longitude']],
                radius=max(3, row['Count'] / 5),
                popup=f"{row['Street']}: {row['Count']} violations",
                color='#FF4500', 
                fill=True,
                fill_color='#FF4500',
                fill_opacity=0.7
            ).add_to(m)
        
        m.save(output_html)
        print(f"Saved map to {output_html}")

    def export_hyper(self, output_hyper):
        if self.mapped_df is None: return
        
        print("Exporting to .hyper...")
        with HyperProcess(telemetry=Telemetry.SEND_USAGE_DATA_TO_TABLEAU) as hyper:
            with Connection(endpoint=hyper.endpoint, database=output_hyper, create_mode=CreateMode.CREATE_AND_REPLACE) as connection:
                schema = TableDefinition(
                    table_name="Extract",
                    columns=[
                        TableDefinition.Column("Street", SqlType.text(), NOT_NULLABLE),
                        TableDefinition.Column("Count", SqlType.big_int(), NOT_NULLABLE),
                        TableDefinition.Column("Latitude", SqlType.double(), NOT_NULLABLE),
                        TableDefinition.Column("Longitude", SqlType.double(), NOT_NULLABLE)
                    ]
                )
                connection.catalog.create_table(schema)
                with Inserter(connection, schema) as inserter:
                    for idx, row in self.mapped_df.iterrows():
                        inserter.add_row([str(row['Street']), int(row['Count']), float(row['Latitude']), float(row['Longitude'])])
                    inserter.execute()
        print(f"Exported {output_hyper}")

    def export_csv(self, output_csv):
        if self.mapped_df is None: return
        self.mapped_df[['Street', 'Count', 'Latitude', 'Longitude']].to_csv(output_csv, index=False)
        print(f"Exported {output_csv}")
