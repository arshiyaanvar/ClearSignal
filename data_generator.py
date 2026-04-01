import pandas as pd
import random
import os

def generate_data():
    os.makedirs('data', exist_ok=True)
    
    # 1. Generate Slang Database
    slang_phrases = [
        "checkpoint",
        "cp ahead",
        "chkpt",
        "speed trap",
        "police patrol",
        "raid alert",
        "cop spot",
        "law enforcement stop"
    ]
    
    df_slang = pd.DataFrame({'phrase': slang_phrases})
    df_slang.to_csv('data/slang_db.csv', index=False)
    print("Generated data/slang_db.csv")

    # 2. Generate Synthetic Traffic Reports
    normal_reports = [
        "heavy traffic",
        "road accident reported",
        "bumper to bumper traffic",
        "road closed ahead",
        "pothole on the left lane",
        "construction work",
        "debris on road",
        "fog ahead drive safe"
    ]
    
    suspicious_reports = [
        "cp ahead near toll",
        "chkpt after bridge",
        "speed trap before signal",
        "cop patrol near junction",
        "🚔 near highway exit",
        "cp ahead near bridge",
        "🚔 after toll gate slow down",
        "chkpt after signal",
        "checkpoint installed here",
        "cops hiding under the bridge",
        "cp at the next exit",
        "speed trap on the right",
        "raid alert in downtown",
        "cop spot near the mall",
        "law enforcement stop up ahead"
    ]

    all_reports = []
    
    # Generate ~300 reports
    for _ in range(300):
        if random.random() < 0.3:
            # 30% suspicious
            report = random.choice(suspicious_reports)
        else:
            # 70% normal
            report = random.choice(normal_reports)
        
        # Add some random noise/variations
        if random.random() < 0.2:
            report += " " + random.choice(["!", "...", "watch out", "avoid"])
            
        # Add locations
        locations = ["Main St", "Highway 1", "Bridge", "Toll", "Downtown", "Exit 4"]
        lat = round(random.uniform(-90, 90), 4)
        lon = round(random.uniform(-180, 180), 4)
            
        all_reports.append({
            "report_text": report,
            "latitude": lat,
            "longitude": lon
        })

    # Ensure required demo examples are included
    demo_reports = [
        "cp ahead near bridge",
        "🚔 after toll gate slow down",
        "accident near hospital",
        "chkpt after signal",
        "heavy traffic"
    ]
    
    for r in demo_reports:
        all_reports.append({
             "report_text": r,
             "latitude": round(random.uniform(-90, 90), 4),
             "longitude": round(random.uniform(-180, 180), 4)
        })

    df_reports = pd.DataFrame(all_reports)
    df_reports.to_csv('data/traffic_reports.csv', index=False)
    print(f"Generated data/traffic_reports.csv with {len(df_reports)} records.")

if __name__ == "__main__":
    generate_data()
