const skillsList = [
    'Python', 'JavaScript', 'Java', 'C++', 'React', 'Node.js', 'SQL', 'MongoDB',
    'Machine Learning', 'Data Analysis', 'AWS', 'Docker', 'Git', 'HTML/CSS',
    'TypeScript', 'Angular', 'Vue.js', 'Django', 'Flask', 'Spring Boot',
    'Kubernetes', 'TensorFlow', 'PyTorch', 'Pandas', 'NumPy'
];

const interestsList = [
    'Artificial Intelligence', 'Web Development', 'Mobile Development', 'Data Science',
    'Cloud Computing', 'Cybersecurity', 'Blockchain', 'Game Development',
    'DevOps', 'UI/UX Design', 'Backend Development', 'Frontend Development',
    'Internet of Things', 'Augmented Reality', 'Virtual Reality', 'Robotics'
];

const personalityTraits = [
    'Analytical', 'Creative', 'Detail-oriented', 'Problem-solver', 'Team player',
    'Leadership', 'Adaptable', 'Communicative', 'Strategic', 'Innovative',
    'Curious', 'Patient', 'Self-motivated', 'Organized', 'Empathetic'
];

const careerGoals = [
    'High Salary', 'Work-Life Balance', 'Remote Work', 'Startup Environment',
    'Innovation', 'Leadership Role', 'Research', 'Teaching', 'Entrepreneurship',
    'Social Impact', 'Continuous Learning', 'Job Security', 'Travel Opportunities',
    'Creative Freedom', 'Fast Career Growth'
];

let currentStep = 1;
let selectedSkills = [];
let selectedInterests = [];
let selectedPersonality = [];
let selectedGoals = [];
let currentCurrency = 'USD';
let currencyRates = {};
let recommendationsData = [];

document.addEventListener('DOMContentLoaded', () => {
    initializeForm();
    loadNews();
    startCounter();
    setupNavigation();
});

function initializeForm() {
    renderSkills();
    renderInterests();
    renderPersonality();
    renderGoals();
    updateProgress();
}

function renderSkills() {
    const grid = document.getElementById('skillsGrid');
    grid.innerHTML = skillsList.map(skill => 
        `<div class="skill-chip" onclick="toggleSelection('skill', '${skill}')">${skill}</div>`
    ).join('');
}

function renderInterests() {
    const grid = document.getElementById('interestsGrid');
    grid.innerHTML = interestsList.map(interest =>
        `<div class="interest-chip" onclick="toggleSelection('interest', '${interest}')">${interest}</div>`
    ).join('');
}

function renderPersonality() {
    const grid = document.getElementById('personalityGrid');
    grid.innerHTML = personalityTraits.map(trait =>
        `<div class="personality-chip" onclick="toggleSelection('personality', '${trait}')">${trait}</div>`
    ).join('');
}

function renderGoals() {
    const grid = document.getElementById('goalsGrid');
    grid.innerHTML = careerGoals.map(goal =>
        `<div class="goal-chip" onclick="toggleSelection('goal', '${goal}')">${goal}</div>`
    ).join('');
}

function toggleSelection(type, value) {
    const element = event.target;
    let selectedArray, displayId;
    
    switch(type) {
        case 'skill':
            selectedArray = selectedSkills;
            displayId = 'selectedSkills';
            break;
        case 'interest':
            selectedArray = selectedInterests;
            displayId = 'selectedInterests';
            break;
        case 'personality':
            selectedArray = selectedPersonality;
            displayId = 'selectedPersonality';
            break;
        case 'goal':
            selectedArray = selectedGoals;
            displayId = 'selectedGoals';
            break;
    }
    
    const index = selectedArray.indexOf(value);
    if (index > -1) {
        selectedArray.splice(index, 1);
        element.classList.remove('selected');
    } else {
        selectedArray.push(value);
        element.classList.add('selected');
    }
    
    updateSelectedDisplay(displayId, selectedArray);
}

function updateSelectedDisplay(elementId, items) {
    const display = document.getElementById(elementId);
    display.innerHTML = items.map(item =>
        `<div class="tag">${item} <i class="fas fa-times" onclick="removeTag('${elementId}', '${item}')"></i></div>`
    ).join('');
}

function removeTag(displayId, value) {
    let selectedArray;
    switch(displayId) {
        case 'selectedSkills':
            selectedArray = selectedSkills;
            break;
        case 'selectedInterests':
            selectedArray = selectedInterests;
            break;
        case 'selectedPersonality':
            selectedArray = selectedPersonality;
            break;
        case 'selectedGoals':
            selectedArray = selectedGoals;
            break;
    }
    
    const index = selectedArray.indexOf(value);
    if (index > -1) {
        selectedArray.splice(index, 1);
    }
    
    updateSelectedDisplay(displayId, selectedArray);
    
    const chips = document.querySelectorAll('.skill-chip, .interest-chip, .personality-chip, .goal-chip');
    chips.forEach(chip => {
        if (chip.textContent === value) {
            chip.classList.remove('selected');
        }
    });
}

function addCustomSkill() {
    const input = document.getElementById('customSkill');
    const skill = input.value.trim();
    
    if (skill && !selectedSkills.includes(skill)) {
        selectedSkills.push(skill);
        updateSelectedDisplay('selectedSkills', selectedSkills);
        input.value = '';
    }
}

function changeStep(direction) {
    const steps = document.querySelectorAll('.form-step');
    steps[currentStep - 1].classList.remove('active');
    
    currentStep += direction;
    
    if (currentStep < 1) currentStep = 1;
    if (currentStep > 5) currentStep = 5;
    
    steps[currentStep - 1].classList.add('active');
    updateProgress();
    updateButtons();
    
    document.getElementById('currentStep').textContent = currentStep;
}

function updateProgress() {
    const progress = (currentStep / 5) * 100;
    document.getElementById('progressFill').style.width = progress + '%';
}

function updateButtons() {
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const submitBtn = document.getElementById('submitBtn');
    
    prevBtn.style.display = currentStep === 1 ? 'none' : 'flex';
    
    if (currentStep === 5) {
        nextBtn.style.display = 'none';
        submitBtn.style.display = 'flex';
    } else {
        nextBtn.style.display = 'flex';
        submitBtn.style.display = 'none';
    }
}

function updateExperienceValue(value) {
    document.getElementById('experienceValue').textContent = value;
}

async function handleResumeUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const statusDiv = document.getElementById('uploadStatus');
    statusDiv.innerHTML = '<p style="color: var(--primary-color);">Analyzing resume...</p>';
    
    const formData = new FormData();
    formData.append('resume', file);
    
    try {
        const response = await fetch('/api/upload-resume', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            const extracted = data.data;
            
            if (extracted.skills && extracted.skills.length > 0) {
                selectedSkills = [...new Set([...selectedSkills, ...extracted.skills])];
                updateSelectedDisplay('selectedSkills', selectedSkills);
                
                extracted.skills.forEach(skill => {
                    const chips = document.querySelectorAll('.skill-chip');
                    chips.forEach(chip => {
                        if (chip.textContent === skill) {
                            chip.classList.add('selected');
                        }
                    });
                });
            }
            
            if (extracted.education) {
                document.getElementById('education').value = extracted.education;
            }
            
            if (extracted.experience_years) {
                const expSlider = document.getElementById('experience');
                expSlider.value = extracted.experience_years;
                updateExperienceValue(extracted.experience_years);
            }
            
            if (extracted.interests && extracted.interests.length > 0) {
                selectedInterests = [...new Set([...selectedInterests, ...extracted.interests])];
            }
            
            statusDiv.innerHTML = '<p style="color: #00ff00;">✓ Resume analyzed successfully!</p>';
        } else {
            statusDiv.innerHTML = `<p style="color: #ff0000;">Error: ${data.error}</p>`;
        }
    } catch (error) {
        statusDiv.innerHTML = `<p style="color: #ff0000;">Error uploading resume</p>`;
    }
}

async function handleQuickResumeUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const statusDiv = document.getElementById('quickUploadStatus');
    statusDiv.innerHTML = '<p style="color: var(--primary-color); margin-top: 1rem;"><i class="fas fa-spinner fa-spin"></i> Analyzing your resume and generating recommendations...</p>';
    
    const formData = new FormData();
    formData.append('resume', file);
    
    try {
        const response = await fetch('/api/upload-resume', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            const extracted = data.data;
            
            statusDiv.innerHTML = '<p style="color: #00ff00; margin-top: 1rem;"><i class="fas fa-check-circle"></i> Resume analyzed! Getting your recommendations...</p>';
            
            setTimeout(async () => {
                const requestData = {
                    skills: extracted.skills || [],
                    interests: extracted.interests || ['Technology', 'Innovation'],
                    education: extracted.education || 'Bachelor',
                    personality: ['analytical', 'detail-oriented', 'problem-solver'],
                    goals: ['Career Growth', 'High Salary', 'Continuous Learning'],
                    experience_years: extracted.experience_years || 0
                };
                
                document.querySelector('.quick-start-section').style.display = 'none';
                document.getElementById('formContainer').style.display = 'none';
                document.getElementById('loadingContainer').style.display = 'block';
                
                try {
                    const recResponse = await fetch('/api/recommend', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(requestData)
                    });
                    
                    const recData = await recResponse.json();
                    
                    if (recData.success) {
                        recommendationsData = recData.recommendations;
                        await fetchCurrencyRates();
                        
                        setTimeout(() => {
                            document.getElementById('loadingContainer').style.display = 'none';
                            document.getElementById('resultsContainer').style.display = 'block';
                            displayResults(recData.recommendations);
                            
                            window.scrollTo({ 
                                top: document.getElementById('resultsContainer').offsetTop - 100,
                                behavior: 'smooth' 
                            });
                        }, 2000);
                    } else {
                        alert('Error getting recommendations: ' + recData.error);
                        document.getElementById('loadingContainer').style.display = 'none';
                        document.querySelector('.quick-start-section').style.display = 'block';
                    }
                } catch (error) {
                    alert('Error connecting to server');
                    document.getElementById('loadingContainer').style.display = 'none';
                    document.querySelector('.quick-start-section').style.display = 'block';
                }
            }, 1500);
        } else {
            statusDiv.innerHTML = `<p style="color: #ff0000; margin-top: 1rem;"><i class="fas fa-exclamation-circle"></i> Error: ${data.error}</p>`;
        }
    } catch (error) {
        statusDiv.innerHTML = `<p style="color: #ff0000; margin-top: 1rem;"><i class="fas fa-exclamation-circle"></i> Error uploading resume. Please try again.</p>`;
    }
}

document.getElementById('careerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const education = document.getElementById('education').value;
    const experience = document.getElementById('experience').value;
    
    if (!education) {
        alert('Please select your education level');
        return;
    }
    
    document.getElementById('formContainer').style.display = 'none';
    document.getElementById('loadingContainer').style.display = 'block';
    
    const requestData = {
        skills: selectedSkills,
        interests: selectedInterests,
        education: education,
        personality: selectedPersonality,
        goals: selectedGoals,
        experience_years: parseInt(experience)
    };
    
    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(requestData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            recommendationsData = data.recommendations;
            await fetchCurrencyRates();
            
            setTimeout(() => {
                document.getElementById('loadingContainer').style.display = 'none';
                document.getElementById('resultsContainer').style.display = 'block';
                displayResults(data.recommendations);
            }, 3000);
        } else {
            alert('Error getting recommendations: ' + data.error);
            document.getElementById('loadingContainer').style.display = 'none';
            document.getElementById('formContainer').style.display = 'block';
        }
    } catch (error) {
        alert('Error connecting to server');
        document.getElementById('loadingContainer').style.display = 'none';
        document.getElementById('formContainer').style.display = 'block';
    }
});

async function fetchCurrencyRates() {
    try {
        const response = await fetch('/api/currency-rates');
        const data = await response.json();
        if (data.success) {
            currencyRates = data.rates;
        }
    } catch (error) {
        console.error('Error fetching currency rates');
    }
}

function displayResults(recommendations) {
    const display = document.getElementById('careersDisplay');
    
    display.innerHTML = recommendations.map((career, index) => {
        const salaryMin = convertCurrency(career.salary_range.min, currentCurrency);
        const salaryMax = convertCurrency(career.salary_range.max, currentCurrency);
        const currencySymbol = getCurrencySymbol(currentCurrency);
        
        return `
            <div class="career-card" style="animation-delay: ${index * 0.2}s">
                <div class="career-header">
                    <div class="career-title-section">
                        <div class="career-rank">#${index + 1} Match</div>
                        <div class="career-title">
                            <div class="career-icon">
                                <i class="fas fa-${career.icon}"></i>
                            </div>
                            <span>${career.title}</span>
                        </div>
                        <div class="career-category">${career.category}</div>
                    </div>
                    <div class="match-score-circle" style="background: conic-gradient(var(--primary-color) ${career.match_score}%, transparent 0%)">
                        <div class="match-score-inner">
                            <div class="match-percentage">${career.match_score}%</div>
                            <div class="match-label">Match</div>
                        </div>
                    </div>
                </div>
                
                <div class="career-section">
                    <h4><i class="fas fa-info-circle"></i> Description</h4>
                    <p>${career.description}</p>
                </div>
                
                <div class="career-section">
                    <h4><i class="fas fa-check-circle"></i> Why This Fits You</h4>
                    <p>${career.why_fit}</p>
                </div>
                
                <div class="career-section">
                    <h4><i class="fas fa-chart-line"></i> Salary Range</h4>
                    <div class="salary-info">
                        <i class="fas fa-dollar-sign"></i>
                        <div>
                            <div class="salary-range">${currencySymbol}${salaryMin.toLocaleString()} - ${currencySymbol}${salaryMax.toLocaleString()}</div>
                            <div style="color: var(--text-secondary); font-size: 0.9rem;">Annual salary (${currentCurrency})</div>
                        </div>
                    </div>
                </div>
                
                ${career.skills_to_learn && career.skills_to_learn.length > 0 ? `
                <div class="career-section">
                    <h4><i class="fas fa-book"></i> Skills to Learn</h4>
                    <div class="skills-to-learn">
                        ${career.skills_to_learn.map(skill => `<div class="skill-badge">${skill}</div>`).join('')}
                    </div>
                </div>
                ` : ''}
                
                <div class="career-section">
                    <h4><i class="fas fa-graduation-cap"></i> Recommended Courses</h4>
                    <div class="courses-list">
                        ${career.courses.map(course => `
                            <div class="course-item">
                                <a href="${course.url}" target="_blank">
                                    <div>
                                        <div>${course.title}</div>
                                        <div class="course-platform">${course.platform}</div>
                                    </div>
                                    <i class="fas fa-external-link-alt"></i>
                                </a>
                            </div>
                        `).join('')}
                    </div>
                </div>
                
                <div class="career-section">
                    <h4><i class="fab fa-github"></i> GitHub Project Resources</h4>
                    <div class="github-list">
                        ${career.github_repos.map(repo => `
                            <div class="github-item">
                                <a href="${repo.url}" target="_blank">
                                    <div>
                                        <div>${repo.name}</div>
                                        <div class="github-platform">Build projects to showcase your skills</div>
                                    </div>
                                    <i class="fas fa-external-link-alt"></i>
                                </a>
                            </div>
                        `).join('')}
                    </div>
                </div>
                
                <div class="career-section">
                    <h4><i class="fab fa-linkedin"></i> Connect with Recruiters</h4>
                    <div class="linkedin-connect">
                        <i class="fab fa-linkedin"></i>
                        <div>
                            <a href="https://www.linkedin.com/search/results/people/?keywords=${encodeURIComponent(career.linkedin_search)}" target="_blank">
                                Search for ${career.title} recruiters on LinkedIn
                            </a>
                            <div style="color: var(--text-secondary); font-size: 0.9rem; margin-top: 0.3rem;">
                                Connect with HR professionals in this field
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}

function convertCurrency(usdAmount, targetCurrency) {
    const rate = currencyRates[targetCurrency] || 1;
    return Math.round(usdAmount * rate);
}

function getCurrencySymbol(currency) {
    const symbols = {
        'USD': '$', 'EUR': '€', 'GBP': '£', 'INR': '₹', 'JPY': '¥',
        'CNY': '¥', 'AUD': '$', 'CAD': '$', 'CHF': 'Fr', 'SGD': '$',
        'AED': 'د.إ', 'BRL': 'R$', 'MXN': '$', 'ZAR': 'R', 'KRW': '₩'
    };
    return symbols[currency] || '$';
}

function updateCurrency() {
    currentCurrency = document.getElementById('currencySelector').value;
    displayResults(recommendationsData);
}

function startAgain() {
    selectedSkills = [];
    selectedInterests = [];
    selectedPersonality = [];
    selectedGoals = [];
    currentStep = 1;
    
    document.getElementById('resultsContainer').style.display = 'none';
    document.querySelector('.quick-start-section').style.display = 'block';
    document.getElementById('formContainer').style.display = 'block';
    
    document.querySelectorAll('.form-step').forEach((step, index) => {
        step.classList.remove('active');
        if (index === 0) step.classList.add('active');
    });
    
    document.getElementById('careerForm').reset();
    document.getElementById('uploadStatus').innerHTML = '';
    document.getElementById('quickUploadStatus').innerHTML = '';
    document.getElementById('quickResumeFile').value = '';
    
    document.querySelectorAll('.skill-chip, .interest-chip, .personality-chip, .goal-chip').forEach(chip => {
        chip.classList.remove('selected');
    });
    
    updateSelectedDisplay('selectedSkills', []);
    updateSelectedDisplay('selectedInterests', []);
    updateSelectedDisplay('selectedPersonality', []);
    updateSelectedDisplay('selectedGoals', []);
    
    updateProgress();
    updateButtons();
    document.getElementById('currentStep').textContent = 1;
    
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function downloadPDF() {
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();
    
    doc.setFontSize(22);
    doc.setTextColor(0, 245, 255);
    doc.text('CareerPath AI - Career Report', 20, 20);
    
    doc.setFontSize(10);
    doc.setTextColor(150, 150, 150);
    doc.text(`Generated on: ${new Date().toLocaleDateString()}`, 20, 30);
    
    let yPosition = 45;
    
    recommendationsData.slice(0, 3).forEach((career, index) => {
        if (yPosition > 250) {
            doc.addPage();
            yPosition = 20;
        }
        
        doc.setFontSize(16);
        doc.setTextColor(0, 245, 255);
        doc.text(`${index + 1}. ${career.title}`, 20, yPosition);
        yPosition += 8;
        
        doc.setFontSize(11);
        doc.setTextColor(100, 100, 100);
        doc.text(`Match Score: ${career.match_score}% | ${career.category}`, 20, yPosition);
        yPosition += 10;
        
        doc.setFontSize(10);
        doc.setTextColor(0, 0, 0);
        const descLines = doc.splitTextToSize(career.description, 170);
        doc.text(descLines, 20, yPosition);
        yPosition += descLines.length * 5 + 5;
        
        doc.setTextColor(0, 120, 180);
        doc.text('Why This Fits:', 20, yPosition);
        yPosition += 5;
        doc.setTextColor(0, 0, 0);
        const fitLines = doc.splitTextToSize(career.why_fit, 170);
        doc.text(fitLines, 20, yPosition);
        yPosition += fitLines.length * 5 + 5;
        
        const salaryMin = convertCurrency(career.salary_range.min, currentCurrency);
        const salaryMax = convertCurrency(career.salary_range.max, currentCurrency);
        const currencySymbol = getCurrencySymbol(currentCurrency);
        
        doc.setTextColor(0, 120, 180);
        doc.text(`Salary Range: ${currencySymbol}${salaryMin.toLocaleString()} - ${currencySymbol}${salaryMax.toLocaleString()} ${currentCurrency}`, 20, yPosition);
        yPosition += 10;
        
        if (career.skills_to_learn && career.skills_to_learn.length > 0) {
            doc.setTextColor(0, 120, 180);
            doc.text('Skills to Learn:', 20, yPosition);
            yPosition += 5;
            doc.setTextColor(0, 0, 0);
            doc.text(career.skills_to_learn.join(', '), 20, yPosition);
            yPosition += 8;
        }
        
        yPosition += 5;
    });
    
    doc.save('CareerPath-AI-Report.pdf');
}

async function loadNews() {
    await loadTechNews();
    await loadAINews();
}

async function loadTechNews() {
    try {
        const response = await fetch('/api/news/tech');
        const data = await response.json();
        
        if (data.success) {
            displayNews(data.news, 'techNewsGrid');
        }
    } catch (error) {
        console.error('Error loading tech news');
    }
}

async function loadAINews() {
    try {
        const response = await fetch('/api/news/ai');
        const data = await response.json();
        
        if (data.success) {
            displayNews(data.news, 'aiNewsGrid');
        }
    } catch (error) {
        console.error('Error loading AI news');
    }
}

function displayNews(newsItems, gridId) {
    const grid = document.getElementById(gridId);
    
    grid.innerHTML = newsItems.map((item, index) => `
        <div class="news-card" style="animation-delay: ${index * 0.1}s" onclick="window.open('${item.url}', '_blank')">
            <div class="news-category">${item.category}</div>
            <div class="news-content">
                <h3 class="news-title">${item.title}</h3>
                <p class="news-summary">${item.summary}</p>
                <div class="news-meta">
                    <span><i class="fas fa-building"></i> ${item.source}</span>
                    <span><i class="fas fa-calendar"></i> ${item.date}</span>
                </div>
            </div>
        </div>
    `).join('');
}

function switchNewsTab(tab) {
    const tabs = document.querySelectorAll('.news-tab');
    tabs.forEach(t => t.classList.remove('active'));
    event.target.closest('.news-tab').classList.add('active');
    
    const techGrid = document.getElementById('techNewsGrid');
    const aiGrid = document.getElementById('aiNewsGrid');
    
    if (tab === 'tech') {
        techGrid.style.display = 'grid';
        aiGrid.style.display = 'none';
    } else {
        techGrid.style.display = 'none';
        aiGrid.style.display = 'grid';
    }
}

function startCounter() {
    const counters = document.querySelectorAll('.counter');
    
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-target'));
        const duration = 2000;
        const increment = target / (duration / 16);
        let current = 0;
        
        const updateCounter = () => {
            current += increment;
            if (current < target) {
                counter.textContent = Math.floor(current);
                requestAnimationFrame(updateCounter);
            } else {
                counter.textContent = target;
            }
        };
        
        const observer = new IntersectionObserver(entries => {
            if (entries[0].isIntersecting) {
                updateCounter();
                observer.disconnect();
            }
        });
        
        observer.observe(counter);
    });
}

function scrollToAssessment() {
    document.getElementById('assessment').scrollIntoView({ behavior: 'smooth' });
}

function scrollToNews() {
    document.getElementById('news').scrollIntoView({ behavior: 'smooth' });
}

function setupNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            navLinks.forEach(l => l.classList.remove('active'));
            link.classList.add('active');
            
            const targetId = link.getAttribute('href').substring(1);
            document.getElementById(targetId).scrollIntoView({ behavior: 'smooth' });
        });
    });
    
    window.addEventListener('scroll', () => {
        const sections = document.querySelectorAll('section');
        let current = '';
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop;
            const sectionHeight = section.clientHeight;
            if (window.pageYOffset >= sectionTop - 200) {
                current = section.getAttribute('id');
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href').substring(1) === current) {
                link.classList.add('active');
            }
        });
    });
}

setInterval(loadNews, 4 * 60 * 60 * 1000);
