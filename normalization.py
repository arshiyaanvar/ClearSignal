import re

class TextNormalizer:
    def __init__(self):
        # Abbreviation expansions
        self.abbrev_map = {
            "cp": "checkpoint",
            "chkpt": "checkpoint",
            "chk point": "checkpoint",
            "cop": "police",
            "cops": "police",
            "leo": "law enforcement",
            "po-po": "police",
            "5-0": "police"
        }
        
        # Emoji translations
        self.emoji_map = {
            "🚔": "police",
            "👮": "police",
            "🚨": "alert",
            "🛑": "stop",
            "📸": "camera",
            "⚠️": "warning"
        }

    def normalize(self, text):
        if not isinstance(text, str):
            return ""
            
        # 1. Convert to lowercase
        text = text.lower()
        
        # 2. Replace emojis with text equivalents
        for emoji, word in self.emoji_map.items():
            text = text.replace(emoji, " " + word + " ")
            
        # 3. Remove punctuation (except basic spacing) and excessive whitespace
        # We want to keep alphanumeric and spaces
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # 4. Expand abbreviations
        words = text.split()
        normalized_words = []
        for word in words:
            normalized_words.append(self.abbrev_map.get(word, word))
            
        return " ".join(normalized_words)

if __name__ == "__main__":
    normalizer = TextNormalizer()
    print(normalizer.normalize("🚔 near highway exit!!!"))
    print(normalizer.normalize("CP ahead, slow down"))
    print(normalizer.normalize("chkpt after bridge 👮"))
