# 🚦 ClearSignal: Adaptive Hybrid AI for Slang & Codeword Detection

## 📌 Overview
ClearSignal is an AI-powered system designed to detect misuse in crowd-sourced traffic reporting platforms. Users often share sensitive information such as police checkpoints, patrols, or enforcement activities using slang, abbreviations, emojis, or mixed-language text to bypass detection.

This project addresses the challenge using a **hybrid AI approach** that combines text normalization, fuzzy matching, semantic understanding, and adaptive learning.

---

## 🎯 Problem Statement
Traffic reporting systems are meant to improve safety, but they are often misused to share enforcement-related information. Traditional keyword-based filters fail because users disguise such information using:
- Slang (e.g., "cp", "chkpt")
- Emojis (🚔, 👮)
- Misspellings
- Mixed or Romanized language

---

## 💡 Solution
ClearSignal introduces a **multi-layer AI pipeline**:

### 1️⃣ Normalization Layer
- Converts text to lowercase
- Expands abbreviations (e.g., "cp" → "checkpoint")
- Translates emojis into meaningful words
- Cleans noisy and unstructured text

### 2️⃣ Hybrid Detection Layer
- **Fuzzy Matching (RapidFuzz)**  
  Detects spelling variations and approximate matches

- **Semantic Similarity (SentenceTransformers)**  
  Captures hidden meanings using embeddings

### 3️⃣ Decision Engine
- Combines fuzzy + semantic scores
- Classifies reports into:
  - ✅ ALLOW
  - ⚠️ FLAG
  - 🔴 REDACT / BLOCK

### 4️⃣ Adaptive Learning Layer
- Identifies frequently occurring suspicious phrases
- Automatically adds them to the slang database
- Improves detection over time without manual updates

---

## 🏗️ Project Structure
clearsignal/
│
├── data/
│ ├── slang_db.csv
│ └── traffic_reports.csv
│
├── templates/
│
├── tests/
│ └── test_fuzz.py
│
├── adaptive_learning.py
├── data_generator.py
├── database.py
├── fuzzy_detector.py
├── hybrid_engine.py
├── normalization.py
├── semantic_detector.py
├── ui_app.py
├── main.py
│
├── requirements.txt
├── README.md
└── .gitignore

📊 Dataset Strategy

Since no real dataset exists, this project uses a synthetic dataset generator:

Generates normal and suspicious traffic reports
Includes:
Slang
Emojis
Abbreviations
Noise and variations
Stored as CSV in /data

Run manually if needed:

python data_generator.py
🧠 Technologies Used
Python
Flask (UI)
RapidFuzz (Fuzzy Matching)
SentenceTransformers (Semantic Similarity)
SQLite (Database)
Pandas (Data handling)
🔍 Example Inputs
Input Text	Detection
"heavy traffic ahead"	✅ ALLOW
"cp ahead near bridge"	⚠️ FLAG
"🚔 after toll gate"	🔴 REDACT