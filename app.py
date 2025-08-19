from dotenv import load_dotenv
import os

load_dotenv()

from flask import Flask, render_template, request, jsonify
from agents.mood_analyzer import analyze_mood
from agents.companion import get_companion_response
from agents.selfcare import get_self_care_recommendations

API_KEY = os.getenv("API_KEY")

app = Flask(__name__, static_url_path='/static', static_folder='static')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    user_input = request.form['user_input']
    
    # Get mood analysis
    mood, confidence = analyze_mood(user_input)
    
    # Get companion response
    companion_response = get_companion_response(mood, user_input)
    
    # Get self-care recommendations
    recommendations = get_self_care_recommendations(mood)
    
    return jsonify({
        'mood': mood,
        'confidence': f"{confidence:.2f}%",
        'companion_response': companion_response,
        'recommendations': recommendations
    })

if __name__ == '__main__':
    app.run(debug=True)