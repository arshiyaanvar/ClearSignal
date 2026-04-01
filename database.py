import sqlite3
import pandas as pd
import os

DB_NAME = "clearsignal.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # 1. Table for confirmed slang phrases
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS slang_phrases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phrase TEXT UNIQUE NOT NULL
        )
    ''')
    
    # 2. Table for submitted traffic reports
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_text TEXT,
            normalized_text TEXT,
            action TEXT,
            detected_phrase TEXT,
            latitude REAL,
            longitude REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 3. Table for adaptive learning (suspicious but unconfirmed phrases)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS suspect_phrases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phrase TEXT UNIQUE NOT NULL,
            count INTEGER DEFAULT 1
        )
    ''')
    
    conn.commit()
    
    # Load initial slang from CSV if empty
    cursor.execute('SELECT COUNT(*) FROM slang_phrases')
    if cursor.fetchone()[0] == 0:
        if os.path.exists("data/slang_db.csv"):
            df = pd.read_csv("data/slang_db.csv")
            for phrase in df['phrase'].tolist():
                try:
                    cursor.execute("INSERT INTO slang_phrases (phrase) VALUES (?)", (phrase,))
                except sqlite3.IntegrityError:
                    pass
            conn.commit()
            
    conn.close()

def get_slang_phrases():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT phrase FROM slang_phrases')
    phrases = [row[0] for row in cursor.fetchall()]
    conn.close()
    return phrases

def save_report(original_text, normalized_text, action, detected_phrase, lat, lon):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reports (original_text, normalized_text, action, detected_phrase, latitude, longitude)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (original_text, normalized_text, action, detected_phrase, lat, lon))
    conn.commit()
    conn.close()

def get_recent_reports(limit=50):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # We don't want to show blocked reports on the map, only Allowed/Flagged/Redacted
    cursor.execute('''
        SELECT id, original_text, normalized_text, action, latitude, longitude, timestamp 
        FROM reports 
        WHERE action != 'BLOCK'
        ORDER BY timestamp DESC LIMIT ?
    ''', (limit,))
    
    columns = [desc[0] for desc in cursor.description]
    results = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()
    return results
