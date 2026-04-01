import os
import time
from data_generator import generate_data
from database import init_db

def main():
    print("=" * 50)
    print("ClearSignal System Initialization")
    print("=" * 50)
    
    # 1. Generate Synthetic Data if not present
    if not os.path.exists('data/traffic_reports.csv') or not os.path.exists('data/slang_db.csv'):
        print("[!] Synthetic data not found. Generating...")
        generate_data()
    else:
        print("[OK] Synthetic data found.")
        
    # 2. Initialize Database
    print("[*] Initializing SQLite Database (clearsignal.db)...")
    init_db()
    print("[OK] Database initialized.")
    
    # 3. Start Flask UI App
    print("[*] Starting UI Application Server...")
    print("[INFO] Navigate to http://localhost:5000 in your browser.")
    print("=" * 50)
    
    # Run loop
    try:
        from ui_app import app
        # Use simple run for local prototype
        app.run(host='0.0.0.0', port=5000, debug=False)
    except Exception as e:
        print(f"[ERROR] Failed to start server: {e}")

if __name__ == "__main__":
    main()
