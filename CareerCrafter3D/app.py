from flask import Flask, redirect, render_template, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime, timedelta
import json
from career_model import CareerRecommender
from resume_parser import ResumeParser
from news_scraper import TechNewsAggregator

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'career-secret-key-2025')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'

if not os.path.exists('uploads'):
    os.makedirs('uploads')

career_recommender = CareerRecommender()
resume_parser = ResumeParser()
news_aggregator = TechNewsAggregator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/recommend', methods=['POST'])
def recommend_careers():
    try:
        data = request.json
        
        skills = data.get('skills', [])
        interests = data.get('interests', [])
        education = data.get('education', '')
        personality = data.get('personality', [])
        goals = data.get('goals', [])
        experience_years = data.get('experience_years', 0)
        
        recommendations = career_recommender.get_recommendations(
            skills=skills,
            interests=interests,
            education=education,
            personality=personality,
            goals=goals,
            experience_years=experience_years
        )
        
        return jsonify({
            'success': True,
            'recommendations': recommendations
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/upload-resume', methods=['POST'])
def upload_resume():
    try:
        if 'resume' not in request.files:
            return jsonify({'success': False, 'error': 'No file uploaded'}), 400
        
        file = request.files['resume']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if file and file.filename.endswith('.pdf'):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            
            extracted_data = resume_parser.parse_resume(filepath)
            
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'data': extracted_data
            })
        else:
            return jsonify({'success': False, 'error': 'Only PDF files are supported'}), 400
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/news/tech', methods=['GET'])
def get_tech_news():
    try:
        news = news_aggregator.get_tech_news()
        return jsonify({
            'success': True,
            'news': news,
            'last_updated': news_aggregator.last_update_time
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/news/ai', methods=['GET'])
def get_ai_news():
    try:
        news = news_aggregator.get_ai_news()
        return jsonify({
            'success': True,
            'news': news,
            'last_updated': news_aggregator.last_update_time
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/currency-rates', methods=['GET'])
def get_currency_rates():
    try:
        rates = {
            'USD': 1.0,
            'EUR': 0.92,
            'GBP': 0.79,
            'INR': 83.12,
            'JPY': 149.50,
            'CNY': 7.24,
            'AUD': 1.52,
            'CAD': 1.36,
            'CHF': 0.88,
            'SGD': 1.34,
            'AED': 3.67,
            'BRL': 4.97,
            'MXN': 17.08,
            'ZAR': 18.25,
            'KRW': 1318.50
        }
        return jsonify({
            'success': True,
            'rates': rates
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
    # ---------------- LOGIN & SIGNUP ROUTES ---------------- #

@app.route('/login-page')
def login_page():
    return render_template('login.html')

@app.route('/signup-page')
def signup_page():
    return render_template('signup.html')


# ✅ SIGNUP POST (handles form data)
@app.route('/signup', methods=['POST'])
def signup():
    email = request.form.get('email')
    password = request.form.get('password')

    if not email or not password:
        return render_template('signup.html', error="Please fill in all fields")

    # Save user (basic example using local JSON)
    users_file = "users.json"
    if os.path.exists(users_file):
        with open(users_file, "r") as f:
            users = json.load(f)
    else:
        users = {}

    if email in users:
        return render_template('signup.html', error="User already exists")

    users[email] = password
    with open(users_file, "w") as f:
        json.dump(users, f)

    return redirect('/login-page')


# ✅ LOGIN POST
@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')

    users_file = "users.json"
    if os.path.exists(users_file):
        with open(users_file, "r") as f:
            users = json.load(f)
    else:
        users = {}

    if email not in users:
        return render_template('login.html', error="User not found")

    if users[email] != password:
        return render_template('login.html', error="Incorrect password")

    return redirect('/')

    

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
 
 