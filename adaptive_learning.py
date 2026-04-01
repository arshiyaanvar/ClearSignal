import sqlite3
import pandas as pd
from database import DB_NAME

class AdaptiveLearner:
    def __init__(self, appearance_threshold=3):
        self.threshold = appearance_threshold

    def process_suspicious_phrase(self, phrase):
        """
        Record a phrase that triggered a REDACT or FLAG.
        If it appears enough times, promote it to slang_phrases.
        """
        if not phrase:
             return False
             
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        # Check if already in slang
        cursor.execute("SELECT 1 FROM slang_phrases WHERE phrase = ?", (phrase,))
        if cursor.fetchone():
            conn.close()
            return False

        # Update counter in suspect_phrases
        cursor.execute("SELECT count FROM suspect_phrases WHERE phrase = ?", (phrase,))
        row = cursor.fetchone()
        
        promoted = False
        
        if row:
            new_count = row[0] + 1
            if new_count >= self.threshold:
                # Promote to slang DB
                cursor.execute("INSERT INTO slang_phrases (phrase) VALUES (?)", (phrase,))
                # Remove from suspect DB
                cursor.execute("DELETE FROM suspect_phrases WHERE phrase = ?", (phrase,))
                # Also append to CSV mapping
                self._append_to_csv(phrase)
                promoted = True
                print(f"[AdaptiveLearner] PROMOTED new slang: '{phrase}'")
            else:
                cursor.execute("UPDATE suspect_phrases SET count = ? WHERE phrase = ?", (new_count, phrase))
        else:
            cursor.execute("INSERT INTO suspect_phrases (phrase, count) VALUES (?, 1)", (phrase,))
            
        conn.commit()
        conn.close()
        
        return promoted
        
    def _append_to_csv(self, phrase):
        csv_file = "data/slang_db.csv"
        try:
            df = pd.read_csv(csv_file)
            if phrase not in df['phrase'].values:
                df.loc[len(df)] = [phrase]
                df.to_csv(csv_file, index=False)
        except Exception as e:
            print(f"[AdaptiveLearner] Error appending to CSV: {e}")
