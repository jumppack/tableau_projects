import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

class Visualizer:
    def __init__(self, dataframe):
        self.df = dataframe

    def generate_hotspot_chart(self, category_col, limit=20, title="Hotspots", output_path="chart.png"):
        """Generates a bar chart for top N categories"""
        print(f"Generating chart: {title}")
        
        top_data = self.df[category_col].value_counts().head(limit).reset_index()
        top_data.columns = ['Category', 'Count']
        
        plt.figure(figsize=(12, 8))
        sns.set_theme(style="whitegrid")
        
        # Determine hue for palette
        hue_col = 'Category' # Assign y to hue
        
        sns.barplot(
            data=top_data,
            y='Category',
            x='Count',
            hue=hue_col,
            palette='viridis',
            legend=False
        )
        
        plt.title(title, fontsize=16)
        plt.xlabel('Count', fontsize=12)
        plt.ylabel('Category', fontsize=12)
        plt.tight_layout()
        
        plt.savefig(output_path, dpi=300)
        print(f"Saved chart to {output_path}")
