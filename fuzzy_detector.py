from rapidfuzz import process, fuzz
import sqlite3
from database import DB_NAME

class FuzzyDetector:
    def __init__(self):
        self.load_slang()

    def load_slang(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT phrase FROM slang_phrases")
        self.slang_list = [row[0] for row in cursor.fetchall()]
        conn.close()

    def analyze(self, normalized_text):
        """
        Uses rapidfuzz to find the best matching slang phrase.
        Returns (best_match_phrase, score)
        """
        if not self.slang_list or not normalized_text:
            return None, 0.0

        # We use partial_ratio so a slang phrase (e.g. "checkpoint")
        # matching against a longer review ("big checkpoint ahead") scores highly.
        result = process.extractOne(
            normalized_text, 
            self.slang_list, 
            scorer=fuzz.partial_ratio
        )
        
        if result:
            match_phrase, score, _ = result
            return match_phrase, score
            
        return None, 0.0
