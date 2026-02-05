import subprocess
import sys
import os
import time

def install_dependencies():
    print("Checking and installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    except subprocess.CalledProcessError:
        print("Failed to install dependencies. Please check your internet connection or permissions.")
        sys.exit(1)

def run_script(script_name, description):
    print(f"\n--- Running: {description} ({script_name}) ---")
    start_time = time.time()
    result = subprocess.run([sys.executable, script_name], capture_output=False)
    elapsed = time.time() - start_time
    
    if result.returncode == 0:
        print(f"✓ Completed in {elapsed:.2f}s")
    else:
        print(f"❌ Failed with exit code {result.returncode}")
        sys.exit(result.returncode)

def main():
    print("==================================================")
    print("    Traffic Data Analysis & Visualization Pipeline")
    print("==================================================")
    
    # 0. Setup
    if not os.path.exists('requirements.txt'):
        print("Error: requirements.txt not found.")
        sys.exit(1)
        
    install_dependencies()
    
    # Scripts are in 'ai_brain/' but run from root context usually?
    # Based on previous runs, we ran `python ai_brain/script.py` from root.
    # checking existence
    script_dir = "ai_brain"
    
    scripts = [
        (os.path.join(script_dir, "process_data.py"), "Data Cleaning & Preprocessing"),
        (os.path.join(script_dir, "prepare_business_insight.py"), "Business Insight Extraction (Equipment Violations)"),
        (os.path.join(script_dir, "generate_chart.py"), "Generating Hotspot Chart"),
        (os.path.join(script_dir, "create_interactive_map.py"), "Generating Interactive Map & Hyper File")
    ]
    
    for script_path, desc in scripts:
        if not os.path.exists(script_path):
            print(f"Error: Script {script_path} not found.")
            sys.exit(1)
        run_script(script_path, desc)

    print("\n==================================================")
    print("All tasks completed successfully!")
    print("Generated Outputs:")
    print(" 1. police_data_tableau_ready.csv (Clean Data)")
    print(" 2. equipment_violations.csv (Insight Data)")
    print(" 3. equipment_violation_hotspots.png (Static Visualization)")
    print(" 4. interactive_map.html (Browser Map)")
    print(" 5. equipment_violations_geocoded.hyper (Tableau Pro File)")
    print(" 6. equipment_violations_geocoded.csv (Tableau Public/Free File)")
    print("==================================================")

if __name__ == "__main__":
    main()
