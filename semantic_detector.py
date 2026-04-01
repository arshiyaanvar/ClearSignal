from sentence_transformers import SentenceTransformer, util
import sqlite3
import torch
from database import DB_NAME

class SemanticDetector:
    def __init__(self, threshold=0.6):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.threshold = threshold
        self.slang_embeddings = {}
        self.load_slang()

    def load_slang(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT phrase FROM slang_phrases")
        phrases = [row[0] for row in cursor.fetchall()]
        conn.close()

        if phrases:
            # Pre-compute embeddings for slang phrases
            embeddings = self.model.encode(phrases, convert_to_tensor=True)
            for i, phrase in enumerate(phrases):
                self.slang_embeddings[phrase] = embeddings[i]

    def add_phrase(self, phrase):
        """Dynamic insertion of new phrase to embedding dict."""
        if phrase not in self.slang_embeddings:
            self.slang_embeddings[phrase] = self.model.encode(phrase, convert_to_tensor=True)

    def analyze(self, normalized_text):
        """
        Uses semantic similarity to match against known slang.
        Returns (best_match_phrase, score_0_to_100)
        """
        if not self.slang_embeddings or not normalized_text:
            return None, 0.0

        text_embedding = self.model.encode(normalized_text, convert_to_tensor=True)
        
        best_phrase = None
        best_score = -1.0
        
        for phrase, emb in self.slang_embeddings.items():
            cos_score = util.cos_sim(text_embedding, emb).item()
            if cos_score > best_score:
                best_score = cos_score
                best_phrase = phrase
                
        # Convert to 0-100 scale to match RapidFuzz
        normalized_score = max(0, best_score * 100)
        
        return best_phrase, normalized_score
