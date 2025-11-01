# CareerPath AI - Career Recommendation Platform

## Overview
An immersive 3D career recommendation web application that uses machine learning to match users with their ideal career paths. The platform features stunning dark theme visuals with vibrant accent colors, Three.js 3D animations, and comprehensive career insights.

## Tech Stack
- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **3D Graphics**: Three.js
- **Animations**: Particles.js, CSS3 animations
- **ML Engine**: scikit-learn (TF-IDF, cosine similarity)
- **PDF Generation**: jsPDF
- **Resume Parsing**: PyPDF2

## Features
✅ Interactive 3D landing page with particle effects and geometric animations
✅ Multi-step assessment form with smooth transitions
✅ Resume upload and automatic skill extraction (PDF)
✅ ML-powered career recommendations (top 3 matches)
✅ Match scores with detailed explanations
✅ Global salary ranges with 15+ currency conversions
✅ Personalized learning paths (courses and GitHub repos)
✅ LinkedIn recruiter connection suggestions
✅ Real-time tech news (auto-refresh every 4 hours)
✅ Dedicated AI/ML news section
✅ PDF career report download
✅ Animated loading states and hover effects
✅ Dark theme with cyan, purple, and orange gradients
✅ Fully responsive design

## Project Structure
```
/
├── app.py                      # Main Flask application
├── career_model.py             # ML recommendation engine
├── resume_parser.py            # PDF resume parsing
├── news_scraper.py             # Tech news aggregator
├── templates/
│   └── index.html              # Main frontend template
├── static/
│   ├── css/
│   │   └── style.css           # Stunning dark theme styles
│   ├── js/
│   │   ├── main.js             # Main application logic
│   │   └── three-scene.js      # 3D animations with Three.js
│   └── assets/                 # Static assets
├── uploads/                    # Temporary resume uploads
└── news_cache.json             # News cache (4-hour refresh)
```

## Career Database
The platform recommends from 10+ modern career paths:
- Machine Learning Engineer
- Full Stack Developer
- Data Scientist
- DevOps Engineer
- Cybersecurity Analyst
- Cloud Architect
- Blockchain Developer
- AI Product Manager
- Mobile App Developer
- UI/UX Designer

## ML Recommendation Algorithm
1. **User Profile Creation**: Combines skills, interests, education, personality, goals
2. **TF-IDF Vectorization**: Converts text profiles to numerical vectors
3. **Cosine Similarity**: Calculates semantic similarity between user and careers
4. **Multi-factor Scoring**: 
   - 50% semantic similarity
   - 30% skill match
   - 20% education alignment
5. **Top 3 Selection**: Returns highest-scoring careers with explanations

## API Endpoints
- `GET /` - Main application page
- `POST /api/recommend` - Get career recommendations
- `POST /api/upload-resume` - Upload and parse resume
- `GET /api/news/tech` - Fetch tech news
- `GET /api/news/ai` - Fetch AI news
- `GET /api/currency-rates` - Get currency conversion rates

## Currency Support
USD, EUR, GBP, INR, JPY, CNY, AUD, CAD, CHF, SGD, AED, BRL, MXN, ZAR, KRW

## Recent Changes
- 2025-11-01: Initial project setup with full ML pipeline, 3D animations, and comprehensive features

## User Preferences
- Dark theme with vibrant gradients (cyan #00f5ff, purple #ff00ff, orange #ffaa00)
- Smooth animations and 3D visual effects
- Mobile-responsive design
- Professional, modern UI/UX

## Development Notes
- News cache updates every 4 hours automatically
- Resume uploads are temporary (deleted after processing)
- All Python dependencies managed via uv
- Frontend uses CDN for libraries (Three.js, Particles.js, jsPDF)
- No virtual environments needed (NixOS environment)
