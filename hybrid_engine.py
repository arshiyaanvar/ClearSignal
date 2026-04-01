from normalization import TextNormalizer
from fuzzy_detector import FuzzyDetector
from semantic_detector import SemanticDetector

class HybridEngine:
    def __init__(self):
        self.normalizer = TextNormalizer()
        self.fuzzy = FuzzyDetector()
        self.semantic = SemanticDetector()
        
        # Distinct thresholds for Fuzzy and Semantic logic
        self.fuzzy_thresholds = {"block": 90.0, "flag": 80.0, "redact": 75.0}
        self.semantic_thresholds = {"block": 80.0, "flag": 65.0, "redact": 55.0}

    def reload(self):
        """Reload slang dictionaries from DB."""
        self.fuzzy.load_slang()
        self.semantic.load_slang()

    def add_to_semantic(self, phrase):
        """Dynamically add phrase to semantic model."""
        self.semantic.add_phrase(phrase)

    def process_report(self, text):
        """
        Processes a traffic report.
        Returns dictionary with moderation results.
        """
        # 1. Normalize
        normalized_text = self.normalizer.normalize(text)
        
        # 2. Layer 1: Fuzzy Matching
        fuzzy_phrase, fuzzy_score = self.fuzzy.analyze(normalized_text)
        
        # 3. Layer 2: Semantic Similarity
        semantic_phrase, semantic_score = self.semantic.analyze(normalized_text)
        
        fuzzy_score = float(fuzzy_score)
        semantic_score = float(semantic_score)
        
        if hasattr(fuzzy_phrase, "item"): fuzzy_phrase = fuzzy_phrase.item()
        if hasattr(semantic_phrase, "item"): semantic_phrase = semantic_phrase.item()

        # 4. Classification
        action_priority = {"BLOCK": 3, "FLAG": 2, "REDACT": 1, "ALLOW": 0}
        
        fuzzy_action = "ALLOW"
        if fuzzy_score >= self.fuzzy_thresholds["block"]: fuzzy_action = "BLOCK"
        elif fuzzy_score >= self.fuzzy_thresholds["flag"]: fuzzy_action = "FLAG"
        elif fuzzy_score >= self.fuzzy_thresholds["redact"]: fuzzy_action = "REDACT"

        semantic_action = "ALLOW"
        if semantic_score >= self.semantic_thresholds["block"]: semantic_action = "BLOCK"
        elif semantic_score >= self.semantic_thresholds["flag"]: semantic_action = "FLAG"
        elif semantic_score >= self.semantic_thresholds["redact"]: semantic_action = "REDACT"

        # Choose the most severe action
        if action_priority[fuzzy_action] >= action_priority[semantic_action]:
            action = fuzzy_action
            detected_phrase = fuzzy_phrase if action != "ALLOW" else None
        else:
            action = semantic_action
            detected_phrase = semantic_phrase if action != "ALLOW" else None

        redacted_text = normalized_text
        if action in ["REDACT", "FLAG"] and detected_phrase:
            # Basic redaction for demonstration purposes
            words = detected_phrase.split()
            for w in words:
               redacted_text = redacted_text.replace(w, "***")
        
        return {
            "original": text,
            "normalized": normalized_text,
            "fuzzy_score": round(fuzzy_score, 2),
            "semantic_score": round(semantic_score, 2),
            "detected_phrase": detected_phrase,
            "action": action,
            "redacted_text": redacted_text if action == "REDACT" else None
        }
