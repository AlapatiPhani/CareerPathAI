import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json

class CareerRecommender:
    def __init__(self):
        self.careers_database = self._load_careers_database()
        self.vectorizer = TfidfVectorizer()
        
    def _load_careers_database(self):
        return [
            {
                'title': 'Machine Learning Engineer',
                'category': 'AI & Data Science',
                'description': 'Build and deploy ML models to solve real-world problems',
                'required_skills': ['Python', 'TensorFlow', 'PyTorch', 'scikit-learn', 'Deep Learning', 'Statistics', 'Data Analysis', 'SQL', 'Git'],
                'interests': ['AI', 'Data Science', 'Mathematics', 'Problem Solving', 'Research'],
                'education_level': ['Bachelor', 'Master', 'PhD'],
                'personality_traits': ['analytical', 'detail-oriented', 'curious', 'problem-solver'],
                'salary_range': {'min': 90000, 'max': 180000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'Machine Learning Specialization', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/machine-learning-introduction'},
                    {'title': 'Deep Learning Specialization', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/deep-learning'},
                    {'title': 'Fast.ai Practical Deep Learning', 'platform': 'Fast.ai', 'url': 'https://course.fast.ai/'}
                ],
                'github_repos': [
                    {'name': 'ML Projects Collection', 'url': 'https://github.com/ashishpatel26/500-AI-Machine-learning-Deep-learning-Computer-vision-NLP-Projects-with-code'},
                    {'name': 'Awesome ML', 'url': 'https://github.com/josephmisiti/awesome-machine-learning'},
                    {'name': 'ML From Scratch', 'url': 'https://github.com/eriklindernoren/ML-From-Scratch'}
                ],
                'linkedin_search': 'Machine Learning Engineer recruiter',
                'icon': 'brain'
            },
            {
                'title': 'Full Stack Developer',
                'category': 'Web Development',
                'description': 'Create end-to-end web applications with modern frameworks',
                'required_skills': ['JavaScript', 'React', 'Node.js', 'Python', 'SQL', 'MongoDB', 'Git', 'REST APIs', 'HTML/CSS'],
                'interests': ['Web Development', 'Programming', 'UI/UX', 'Problem Solving'],
                'education_level': ['Bachelor', 'Bootcamp', 'Self-Taught'],
                'personality_traits': ['creative', 'adaptable', 'team-player', 'detail-oriented'],
                'salary_range': {'min': 70000, 'max': 150000, 'currency': 'USD'},
                'growth_rate': 'High',
                'courses': [
                    {'title': 'The Complete Web Developer', 'platform': 'Udemy', 'url': 'https://www.udemy.com/course/the-complete-web-development-bootcamp/'},
                    {'title': 'Full Stack Open', 'platform': 'University of Helsinki', 'url': 'https://fullstackopen.com/en/'},
                    {'title': 'React Complete Guide', 'platform': 'Udemy', 'url': 'https://www.udemy.com/course/react-the-complete-guide-incl-redux/'}
                ],
                'github_repos': [
                    {'name': 'Full Stack Projects', 'url': 'https://github.com/bradtraversy/50projects50days'},
                    {'name': 'Real World Apps', 'url': 'https://github.com/gothinkster/realworld'},
                    {'name': 'Developer Roadmap', 'url': 'https://github.com/kamranahmedse/developer-roadmap'}
                ],
                'linkedin_search': 'Full Stack Developer recruiter',
                'icon': 'code'
            },
            {
                'title': 'Data Scientist',
                'category': 'AI & Data Science',
                'description': 'Extract insights from data using statistical analysis and ML',
                'required_skills': ['Python', 'R', 'Statistics', 'Machine Learning', 'Data Visualization', 'SQL', 'Pandas', 'NumPy', 'Tableau'],
                'interests': ['Data Analysis', 'Statistics', 'Research', 'Problem Solving', 'Business'],
                'education_level': ['Bachelor', 'Master', 'PhD'],
                'personality_traits': ['analytical', 'curious', 'detail-oriented', 'communicative'],
                'salary_range': {'min': 85000, 'max': 165000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'Data Science Specialization', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/jhu-data-science'},
                    {'title': 'Applied Data Science with Python', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/data-science-python'},
                    {'title': 'Python for Data Science', 'platform': 'DataCamp', 'url': 'https://www.datacamp.com/tracks/python-programmer'}
                ],
                'github_repos': [
                    {'name': 'Data Science Projects', 'url': 'https://github.com/academic/awesome-datascience'},
                    {'name': 'Data Analysis Projects', 'url': 'https://github.com/wesm/pydata-book'},
                    {'name': 'Kaggle Competitions', 'url': 'https://github.com/topics/kaggle-competition'}
                ],
                'linkedin_search': 'Data Scientist recruiter',
                'icon': 'chart-line'
            },
            {
                'title': 'DevOps Engineer',
                'category': 'Cloud & Infrastructure',
                'description': 'Automate deployment and manage cloud infrastructure',
                'required_skills': ['Docker', 'Kubernetes', 'AWS', 'CI/CD', 'Linux', 'Python', 'Terraform', 'Git', 'Monitoring'],
                'interests': ['Cloud Computing', 'Automation', 'System Administration', 'Problem Solving'],
                'education_level': ['Bachelor', 'Self-Taught'],
                'personality_traits': ['systematic', 'problem-solver', 'adaptable', 'detail-oriented'],
                'salary_range': {'min': 95000, 'max': 170000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'DevOps Engineering Course', 'platform': 'Udemy', 'url': 'https://www.udemy.com/topic/devops/'},
                    {'title': 'AWS Certified Solutions Architect', 'platform': 'AWS', 'url': 'https://aws.amazon.com/certification/'},
                    {'title': 'Kubernetes Mastery', 'platform': 'Linux Academy', 'url': 'https://www.pluralsight.com/cloud-guru'}
                ],
                'github_repos': [
                    {'name': 'DevOps Exercises', 'url': 'https://github.com/bregman-arie/devops-exercises'},
                    {'name': 'Awesome DevOps', 'url': 'https://github.com/awesome-soft/awesome-devops'},
                    {'name': 'DevOps Projects', 'url': 'https://github.com/topics/devops-projects'}
                ],
                'linkedin_search': 'DevOps Engineer recruiter',
                'icon': 'server'
            },
            {
                'title': 'Cybersecurity Analyst',
                'category': 'Security',
                'description': 'Protect systems and networks from cyber threats',
                'required_skills': ['Network Security', 'Penetration Testing', 'Python', 'Linux', 'Cryptography', 'SIEM', 'Incident Response', 'Firewall'],
                'interests': ['Security', 'Hacking', 'Problem Solving', 'Technology'],
                'education_level': ['Bachelor', 'Certifications'],
                'personality_traits': ['analytical', 'vigilant', 'problem-solver', 'ethical'],
                'salary_range': {'min': 80000, 'max': 155000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'Cybersecurity Specialization', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/cyber-security'},
                    {'title': 'CompTIA Security+', 'platform': 'CompTIA', 'url': 'https://www.comptia.org/certifications/security'},
                    {'title': 'Ethical Hacking', 'platform': 'Udemy', 'url': 'https://www.udemy.com/topic/ethical-hacking/'}
                ],
                'github_repos': [
                    {'name': 'Awesome Security', 'url': 'https://github.com/sbilly/awesome-security'},
                    {'name': 'Security Projects', 'url': 'https://github.com/topics/cybersecurity'},
                    {'name': 'Penetration Testing', 'url': 'https://github.com/enaqx/awesome-pentest'}
                ],
                'linkedin_search': 'Cybersecurity Analyst recruiter',
                'icon': 'shield-alt'
            },
            {
                'title': 'Cloud Architect',
                'category': 'Cloud & Infrastructure',
                'description': 'Design and implement scalable cloud solutions',
                'required_skills': ['AWS', 'Azure', 'GCP', 'Microservices', 'Kubernetes', 'Terraform', 'Architecture Design', 'Networking'],
                'interests': ['Cloud Computing', 'System Design', 'Architecture', 'Scalability'],
                'education_level': ['Bachelor', 'Master'],
                'personality_traits': ['strategic', 'analytical', 'visionary', 'problem-solver'],
                'salary_range': {'min': 120000, 'max': 200000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'AWS Solutions Architect', 'platform': 'AWS', 'url': 'https://aws.amazon.com/certification/certified-solutions-architect-professional/'},
                    {'title': 'Google Cloud Architect', 'platform': 'Google Cloud', 'url': 'https://cloud.google.com/certification/cloud-architect'},
                    {'title': 'Azure Solutions Architect', 'platform': 'Microsoft', 'url': 'https://learn.microsoft.com/en-us/certifications/azure-solutions-architect/'}
                ],
                'github_repos': [
                    {'name': 'Cloud Design Patterns', 'url': 'https://github.com/GoogleCloudPlatform/cloud-builders'},
                    {'name': 'AWS Samples', 'url': 'https://github.com/aws-samples'},
                    {'name': 'Terraform Examples', 'url': 'https://github.com/terraform-aws-modules'}
                ],
                'linkedin_search': 'Cloud Architect recruiter',
                'icon': 'cloud'
            },
            {
                'title': 'Blockchain Developer',
                'category': 'Emerging Tech',
                'description': 'Build decentralized applications and smart contracts',
                'required_skills': ['Solidity', 'Ethereum', 'Web3.js', 'JavaScript', 'Smart Contracts', 'Cryptography', 'Node.js'],
                'interests': ['Blockchain', 'Cryptocurrency', 'Decentralization', 'Innovation'],
                'education_level': ['Bachelor', 'Self-Taught'],
                'personality_traits': ['innovative', 'analytical', 'self-motivated', 'curious'],
                'salary_range': {'min': 100000, 'max': 180000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'Blockchain Specialization', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/blockchain'},
                    {'title': 'Ethereum and Solidity', 'platform': 'Udemy', 'url': 'https://www.udemy.com/course/ethereum-and-solidity-the-complete-developers-guide/'},
                    {'title': 'Web3 Development', 'platform': 'FreeCodeCamp', 'url': 'https://www.freecodecamp.org/news/tag/web3/'}
                ],
                'github_repos': [
                    {'name': 'Awesome Blockchain', 'url': 'https://github.com/yjjnls/awesome-blockchain'},
                    {'name': 'DApp Examples', 'url': 'https://github.com/topics/dapp'},
                    {'name': 'Smart Contract Examples', 'url': 'https://github.com/OpenZeppelin/openzeppelin-contracts'}
                ],
                'linkedin_search': 'Blockchain Developer recruiter',
                'icon': 'link'
            },
            {
                'title': 'AI Product Manager',
                'category': 'AI & Product',
                'description': 'Lead AI product strategy and development',
                'required_skills': ['Product Management', 'AI/ML Understanding', 'Data Analysis', 'Agile', 'Stakeholder Management', 'Strategy'],
                'interests': ['AI', 'Product Development', 'Business Strategy', 'Innovation'],
                'education_level': ['Bachelor', 'Master', 'MBA'],
                'personality_traits': ['strategic', 'communicative', 'leadership', 'analytical'],
                'salary_range': {'min': 110000, 'max': 190000, 'currency': 'USD'},
                'growth_rate': 'Very High',
                'courses': [
                    {'title': 'AI Product Management', 'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/ai-product-management'},
                    {'title': 'Product Management', 'platform': 'Udemy', 'url': 'https://www.udemy.com/topic/product-management/'},
                    {'title': 'AI for Everyone', 'platform': 'Coursera', 'url': 'https://www.coursera.org/learn/ai-for-everyone'}
                ],
                'github_repos': [
                    {'name': 'Product Management Resources', 'url': 'https://github.com/tron1991/open-product-management'},
                    {'name': 'AI Product Resources', 'url': 'https://github.com/topics/product-management'},
                    {'name': 'ML Product Guide', 'url': 'https://github.com/eugeneyan/applied-ml'}
                ],
                'linkedin_search': 'AI Product Manager recruiter',
                'icon': 'lightbulb'
            },
            {
                'title': 'Mobile App Developer',
                'category': 'Mobile Development',
                'description': 'Create native and cross-platform mobile applications',
                'required_skills': ['React Native', 'Flutter', 'Swift', 'Kotlin', 'Mobile UI/UX', 'REST APIs', 'Git'],
                'interests': ['Mobile Development', 'App Design', 'User Experience', 'Innovation'],
                'education_level': ['Bachelor', 'Bootcamp', 'Self-Taught'],
                'personality_traits': ['creative', 'detail-oriented', 'user-focused', 'adaptable'],
                'salary_range': {'min': 75000, 'max': 145000, 'currency': 'USD'},
                'growth_rate': 'High',
                'courses': [
                    {'title': 'React Native Complete Guide', 'platform': 'Udemy', 'url': 'https://www.udemy.com/topic/react-native/'},
                    {'title': 'Flutter Development', 'platform': 'Udemy', 'url': 'https://www.udemy.com/topic/flutter/'},
                    {'title': 'iOS Development', 'platform': 'Apple', 'url': 'https://developer.apple.com/tutorials/'}
                ],
                'github_repos': [
                    {'name': 'Awesome React Native', 'url': 'https://github.com/jondot/awesome-react-native'},
                    {'name': 'Flutter Examples', 'url': 'https://github.com/flutter/samples'},
                    {'name': 'Mobile App Ideas', 'url': 'https://github.com/tastejs/awesome-app-ideas'}
                ],
                'linkedin_search': 'Mobile App Developer recruiter',
                'icon': 'mobile-alt'
            },
            {
                'title': 'UI/UX Designer',
                'category': 'Design',
                'description': 'Design intuitive and beautiful user interfaces',
                'required_skills': ['Figma', 'Adobe XD', 'User Research', 'Prototyping', 'Design Systems', 'HTML/CSS', 'Psychology'],
                'interests': ['Design', 'User Experience', 'Psychology', 'Creativity'],
                'education_level': ['Bachelor', 'Bootcamp', 'Self-Taught'],
                'personality_traits': ['creative', 'empathetic', 'detail-oriented', 'communicative'],
                'salary_range': {'min': 65000, 'max': 130000, 'currency': 'USD'},
                'growth_rate': 'High',
                'courses': [
                    {'title': 'Google UX Design', 'platform': 'Coursera', 'url': 'https://www.coursera.org/professional-certificates/google-ux-design'},
                    {'title': 'UI/UX Design Specialization', 'platform': 'Coursera', 'url': 'https://www.coursera.org/specializations/ui-ux-design'},
                    {'title': 'Figma Masterclass', 'platform': 'Udemy', 'url': 'https://www.udemy.com/topic/figma/'}
                ],
                'github_repos': [
                    {'name': 'Awesome Design', 'url': 'https://github.com/gztchan/awesome-design'},
                    {'name': 'Design Resources', 'url': 'https://github.com/bradtraversy/design-resources-for-developers'},
                    {'name': 'UI Patterns', 'url': 'https://github.com/neutraltone/awesome-stock-resources'}
                ],
                'linkedin_search': 'UI/UX Designer recruiter',
                'icon': 'palette'
            }
        ]
    
    def get_recommendations(self, skills, interests, education, personality, goals, experience_years=0):
        user_profile = self._create_user_profile(skills, interests, education, personality, goals)
        
        career_profiles = []
        for career in self.careers_database:
            career_profile = self._create_career_profile(career)
            career_profiles.append(career_profile)
        
        all_profiles = [user_profile] + career_profiles
        tfidf_matrix = self.vectorizer.fit_transform(all_profiles)
        
        user_vector = tfidf_matrix[0:1]
        career_vectors = tfidf_matrix[1:]
        
        similarities = cosine_similarity(user_vector, career_vectors)[0]
        
        scored_careers = []
        for idx, similarity in enumerate(similarities):
            career = self.careers_database[idx].copy()
            
            skill_match = self._calculate_skill_match(skills, career['required_skills'])
            education_match = self._calculate_education_match(education, career['education_level'])
            
            final_score = (similarity * 0.5) + (skill_match * 0.3) + (education_match * 0.2)
            
            career['match_score'] = round(final_score * 100, 2)
            career['skill_match'] = round(skill_match * 100, 2)
            career['why_fit'] = self._generate_explanation(career, skills, interests, personality)
            career['skills_to_learn'] = self._get_skills_to_learn(skills, career['required_skills'])
            
            scored_careers.append(career)
        
        scored_careers.sort(key=lambda x: x['match_score'], reverse=True)
        
        return scored_careers[:3]
    
    def _create_user_profile(self, skills, interests, education, personality, goals):
        profile_parts = []
        
        if skills:
            profile_parts.append(' '.join(skills))
        if interests:
            profile_parts.append(' '.join(interests))
        if education:
            profile_parts.append(education)
        if personality:
            profile_parts.append(' '.join(personality))
        if goals:
            profile_parts.append(' '.join(goals))
        
        return ' '.join(profile_parts)
    
    def _create_career_profile(self, career):
        profile_parts = [
            career['title'],
            career['description'],
            ' '.join(career['required_skills']),
            ' '.join(career['interests']),
            ' '.join(career['personality_traits']),
            career['category']
        ]
        
        return ' '.join(profile_parts)
    
    def _calculate_skill_match(self, user_skills, required_skills):
        if not user_skills or not required_skills:
            return 0.0
        
        user_skills_lower = [s.lower() for s in user_skills]
        required_skills_lower = [s.lower() for s in required_skills]
        
        matching_skills = len([s for s in user_skills_lower if any(req in s or s in req for req in required_skills_lower)])
        
        return matching_skills / len(required_skills)
    
    def _calculate_education_match(self, user_education, required_education):
        if not user_education or not required_education:
            return 0.5
        
        if user_education in required_education:
            return 1.0
        
        education_hierarchy = {
            'High School': 1,
            'Associate': 2,
            'Bachelor': 3,
            'Bootcamp': 3,
            'Self-Taught': 2,
            'Master': 4,
            'PhD': 5,
            'Certifications': 2
        }
        
        user_level = education_hierarchy.get(user_education, 2)
        required_levels = [education_hierarchy.get(edu, 3) for edu in required_education]
        min_required = min(required_levels)
        
        if user_level >= min_required:
            return 1.0
        else:
            return user_level / min_required
    
    def _generate_explanation(self, career, skills, interests, personality):
        explanations = []
        
        matching_skills = [s for s in skills if any(req.lower() in s.lower() or s.lower() in req.lower() for req in career['required_skills'])]
        if matching_skills:
            explanations.append(f"Your skills in {', '.join(matching_skills[:3])} align perfectly with this role")
        
        matching_interests = [i for i in interests if any(ci.lower() in i.lower() or i.lower() in ci.lower() for ci in career['interests'])]
        if matching_interests:
            explanations.append(f"Your interest in {', '.join(matching_interests[:2])} matches this career path")
        
        matching_personality = [p for p in personality if p.lower() in [pt.lower() for pt in career['personality_traits']]]
        if matching_personality:
            explanations.append(f"Your {', '.join(matching_personality[:2])} personality traits are ideal for this field")
        
        explanations.append(f"This career is experiencing {career['growth_rate'].lower()} growth with excellent opportunities")
        
        return '. '.join(explanations) + '.'
    
    def _get_skills_to_learn(self, user_skills, required_skills):
        user_skills_lower = [s.lower() for s in user_skills]
        
        skills_to_learn = []
        for req_skill in required_skills:
            if not any(req_skill.lower() in us or us in req_skill.lower() for us in user_skills_lower):
                skills_to_learn.append(req_skill)
        
        return skills_to_learn[:7]
