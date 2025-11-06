import PyPDF2
import re

class ResumeParser:
    def __init__(self):
        self.common_skills = [
            'Python', 'Java', 'JavaScript', 'C++', 'C#', 'Ruby', 'PHP', 'Swift', 'Kotlin', 'Go',
            'React', 'Angular', 'Vue', 'Node.js', 'Django', 'Flask', 'Spring', 'Express',
            'SQL', 'MongoDB', 'PostgreSQL', 'MySQL', 'Redis', 'Cassandra',
            'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git', 'CI/CD',
            'Machine Learning', 'Deep Learning', 'TensorFlow', 'PyTorch', 'scikit-learn',
            'Data Analysis', 'Pandas', 'NumPy', 'Matplotlib', 'Tableau', 'Power BI',
            'HTML', 'CSS', 'REST API', 'GraphQL', 'Microservices', 'Agile', 'Scrum',
            'Linux', 'Networking', 'Security', 'Blockchain', 'Web3', 'Solidity'
        ]
        
        self.education_keywords = {
            'PhD': ['ph.d', 'phd', 'doctorate', 'doctoral'],
            'Master': ['master', 'm.s', 'm.sc', 'mba', 'm.tech', 'ms '],
            'Bachelor': ['bachelor', 'b.s', 'b.sc', 'b.tech', 'b.e', 'bs ', 'be '],
            'Associate': ['associate'],
            'High School': ['high school', 'secondary']
        }
    
    def parse_resume(self, file_path):
        text = self._extract_text_from_pdf(file_path)
        
        extracted_data = {
            'skills': self._extract_skills(text),
            'education': self._extract_education(text),
            'experience_years': self._estimate_experience(text),
            'interests': self._extract_interests(text)
        }
        
        return extracted_data
    
    def _extract_text_from_pdf(self, file_path):
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ''
                for page in pdf_reader.pages:
                    text += page.extract_text()
                return text
        except Exception as e:
            return ''
    
    def _extract_skills(self, text):
        text_lower = text.lower()
        found_skills = []
        
        for skill in self.common_skills:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        
        return found_skills
    
    def _extract_education(self, text):
        text_lower = text.lower()
        
        for education_level, keywords in self.education_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    return education_level
        
        return 'Bachelor'
    
    def _estimate_experience(self, text):
        year_pattern = r'\b(19|20)\d{2}\b'
        years = re.findall(year_pattern, text)
        
        if len(years) >= 2:
            years_int = [int(y) for y in years]
            years_int.sort()
            experience = 2025 - years_int[0]
            return min(experience, 30)
        
        experience_pattern = r'(\d+)\s*\+?\s*years?\s+(?:of\s+)?experience'
        match = re.search(experience_pattern, text.lower())
        if match:
            return int(match.group(1))
        
        return 0
    
    def _extract_interests(self, text):
        text_lower = text.lower()
        interests = []
        
        interest_keywords = {
            'AI': ['artificial intelligence', 'machine learning', 'deep learning', 'neural network'],
            'Data Science': ['data science', 'data analysis', 'analytics', 'statistics'],
            'Web Development': ['web development', 'frontend', 'backend', 'full stack'],
            'Mobile Development': ['mobile', 'ios', 'android', 'app development'],
            'Cloud Computing': ['cloud', 'aws', 'azure', 'gcp', 'devops'],
            'Security': ['security', 'cybersecurity', 'penetration testing', 'ethical hacking'],
            'Blockchain': ['blockchain', 'cryptocurrency', 'web3', 'smart contract']
        }
        
        for interest, keywords in interest_keywords.items():
            if any(keyword in text_lower for keyword in keywords):
                interests.append(interest)
        
        return interests if interests else ['Technology', 'Innovation']
