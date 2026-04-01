from flask import Flask, render_template, request, jsonify
from hybrid_engine import HybridEngine
from database import save_report, get_recent_reports
from adaptive_learning import AdaptiveLearner

app = Flask(__name__)
engine = HybridEngine()
learner = AdaptiveLearner()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/reports', methods=['GET'])
def fetch_reports():
    reports = get_recent_reports(limit=50)
    return jsonify(reports)

@app.route('/api/submit', methods=['POST'])
def submit_report():
    data = request.json
    text = data.get('text', '')
    lat = data.get('lat', 0.0)
    lon = data.get('lon', 0.0)
    
    if not text:
        return jsonify({"error": "Report text is required"}), 400

    # 1. Pipeline Analysis
    result = engine.process_report(text)
    action = result['action']
    detected = result['detected_phrase']
    
    # 2. Save Report
    save_report(
        original_text=text,
        normalized_text=result['normalized'],
        action=action,
        detected_phrase=detected,
        lat=lat,
        lon=lon
    )
    
    # 3. Adaptive Learning Loop
    if action in ['FLAG', 'REDACT'] and detected:
        promoted = learner.process_suspicious_phrase(detected)
        if promoted:
            # Tell engine to reload slang and embeddings
            engine.reload()
            
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
