
# 🚀 CareerPath AI — Your Future Starts Here

## 🧠 Overview
**CareerPath AI** is a next-generation, AI-driven career guidance web application that helps individuals discover their ideal career paths.  
By analyzing a user’s **skills, interests, education level, personality traits, and career goals**, CareerPath AI provides **intelligent career recommendations** that align with real-world trends.

The platform is built with a futuristic 3D interface, powered by **Three.js** and **Particles.js**, making the experience interactive and engaging.

---

## 🌟 Key Features

### 🔍 Personalized Career Recommendations
- AI analyzes your skills, interests, and experience.
- Returns job roles that best match your profile.
- Each recommendation includes salary range, growth prospects, and resources to learn more.

### 📄 Resume Upload & Auto Analysis
- Upload your resume (PDF format).
- Automatically extracts your skills and experience.
- Saves time and boosts accuracy of recommendations.

### 📰 Real-time Tech News Feed
- Stay updated with the latest tech and AI trends.
- Integrated from reliable sources using web scraping.
- Switch between **Tech News** and **AI News** tabs.

### 👥 Secure User Authentication
- Sign Up and Log In functionality with password hashing.
- Credentials stored securely in JSON (can be upgraded to DB).
- Error handling for incorrect credentials and duplicate users.

### 🧩 Responsive 3D Interface
- Fully responsive design — works seamlessly on desktop and mobile.
- Uses **Three.js** for 3D visuals and **Particles.js** for background effects.
- Smooth animations and modern gradients for premium feel.

### 💰 Currency Converter
- Converts salary estimates into multiple currencies.
- Real-time conversion values embedded via backend API.

---

## 🧩 Tech Stack Overview

| Layer | Technologies |
|--------|---------------|
| **Frontend** | HTML5, CSS3, JavaScript, Three.js, FontAwesome |
| **Backend** | Flask (Python), RESTful APIs |
| **AI Logic** | Custom Recommendation Model (career_model.py) |
| **Resume Parser** | PDF Extraction (resume_parser.py) |
| **News Updates** | Web Scraping (news_scraper.py) |
| **Storage** | JSON-based user data (users.json) |
| **Deployment** | Render / PythonAnywhere / AWS Elastic Beanstalk |

---

## 📁 Project Structure

```
CareerPath-AI/
│
├── backend/
│   ├── app.py                 # Flask backend with all API routes
│   ├── career_model.py        # Core AI logic for career recommendations
│   ├── resume_parser.py       # Extracts info from uploaded resumes
│   ├── news_scraper.py        # Tech and AI news scraper
│   ├── users.json             # Temporary user database
│
├── static/
│   ├── css/
│   │   └── style.css          # Global styling and animations
│   ├── js/
│   │   └── main.js            # Frontend logic & API calls
│   └── uploads/               # Uploaded resume PDFs (auto-deleted)
│
├── templates/
│   ├── index.html             # Home page with assessment & UI
│   ├── login.html             # User login page
│   ├── signup.html            # User signup page
│
├── requirements.txt
└── README.md
```

---

---

## 🧠 How the Recommendation System Works

1. User fills the form with **skills, interests, education, personality, and goals.**
2. Data is sent to `/api/recommend` endpoint.
3. `career_model.py` processes and matches inputs with job profiles.
4. The backend returns a JSON with job recommendations:
   - **Career Title**
   - **Match Score**
   - **Salary Range**
   - **Suggested Courses**
   - **GitHub Projects**
   - **LinkedIn Search Links**


---

## 👤 Authentication Flow

| Action | Endpoint | Method | Description |
|--------|-----------|--------|--------------|
| **Sign Up** | `/signup` | POST | Creates new user in JSON file |
| **Login** | `/login` | POST | Authenticates and redirects to homepage |
| **Logout** | (Future) | - | Clears session |
| **Dashboard** | `/dashboard` *(optional)* | GET | Displays saved recommendations |

---

## 🧭 Future Enhancements

✅ **User Dashboard**  
Show saved careers, previous assessments, and resume summaries.

✅ **Database Integration**  
Migrate from `users.json` to SQLite or Firebase for persistent storage.

✅ **AI Model Upgrade**  
Integrate NLP-based similarity scoring for improved career prediction.

✅ **Gamified UI**  
Add streaks, levels, and badges for users who explore multiple roles.

✅ **Dark/Light Theme Switcher**  
Give users theme customization for better UX.

✅ **Mobile Optimization**  
Refine responsive layout for perfect viewing across all devices.

---

## 🧑‍💻 Author

**A. Phani**  
🎓 B.Tech   
🏙️ From:  India   

📫 **Contact:**  
- GitHub: [@EasySweep](https://github.com/EasySweep)  
- Email: alapatiphani30@gmail.com  

---

## 🪪 License

This project is licensed under the **MIT License**.  
You are free to use, modify, and distribute it with proper attribution.

---

## ⭐ Support & Feedback

If you find **CareerPath AI** useful, please give it a **⭐ on GitHub**.  
Feedback and suggestions are always welcome — help us make career discovery smarter!

---

### 🧠 “AI can guide your career — but your passion defines your path.”
