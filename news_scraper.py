import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import json
import os

class TechNewsAggregator:
    def __init__(self):
        self.cache_file = 'news_cache.json'
        self.cache_duration = timedelta(hours=4)
        self.last_update_time = None
        self._load_cache()
    
    def _load_cache(self):
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, 'r') as f:
                    cache_data = json.load(f)
                    self.cached_tech_news = cache_data.get('tech_news', [])
                    self.cached_ai_news = cache_data.get('ai_news', [])
                    timestamp = cache_data.get('timestamp', '')
                    if timestamp:
                        self.last_update_time = datetime.fromisoformat(timestamp)
            except:
                self.cached_tech_news = []
                self.cached_ai_news = []
                self.last_update_time = None
        else:
            self.cached_tech_news = []
            self.cached_ai_news = []
            self.last_update_time = None
    
    def _save_cache(self, tech_news, ai_news):
        cache_data = {
            'tech_news': tech_news,
            'ai_news': ai_news,
            'timestamp': datetime.now().isoformat()
        }
        with open(self.cache_file, 'w') as f:
            json.dump(cache_data, f)
        self.last_update_time = datetime.now()
    
    def _should_refresh(self):
        if not self.last_update_time:
            return True
        return datetime.now() - self.last_update_time > self.cache_duration
    
    def get_tech_news(self):
        if not self._should_refresh() and self.cached_tech_news:
            return self.cached_tech_news
        
        news = self._scrape_tech_news()
        self.cached_tech_news = news
        self._save_cache(news, self.cached_ai_news)
        return news
    
    def get_ai_news(self):
        if not self._should_refresh() and self.cached_ai_news:
            return self.cached_ai_news
        
        news = self._scrape_ai_news()
        self.cached_ai_news = news
        self._save_cache(self.cached_tech_news, news)
        return news
    
    def _scrape_tech_news(self):
        tech_news = []
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            tech_news.extend(self._scrape_hacker_news(headers))
            
            if len(tech_news) < 5:
                tech_news.extend(self._get_fallback_tech_news())
            
        except Exception as e:
            print(f"Error scraping tech news: {e}")
            tech_news = self._get_fallback_tech_news()
        
        return tech_news[:10]
    
    def _scrape_hacker_news(self, headers):
        news_items = []
        try:
            response = requests.get('https://news.ycombinator.com/', headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            stories = soup.find_all('tr', class_='athing', limit=10)
            
            for story in stories:
                title_elem = story.find('span', class_='titleline')
                if title_elem:
                    link_elem = title_elem.find('a')
                    if link_elem:
                        title = link_elem.get_text(strip=True)
                        url = link_elem.get('href', '')
                        
                        if not url.startswith('http'):
                            url = 'https://news.ycombinator.com/' + url
                        
                        news_items.append({
                            'title': title,
                            'summary': 'Latest trending technology discussion from Hacker News community',
                            'url': url,
                            'source': 'Hacker News',
                            'date': datetime.now().strftime('%Y-%m-%d'),
                            'category': 'Tech'
                        })
        except Exception as e:
            print(f"Error scraping Hacker News: {e}")
        
        return news_items
    
    def _get_fallback_tech_news(self):
        return [
            {
                'title': 'Latest Technology Developments in AI and Machine Learning',
                'summary': 'Explore the newest advancements in artificial intelligence, machine learning frameworks, and neural network architectures.',
                'url': 'https://news.ycombinator.com/',
                'source': 'Tech News',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'AI'
            },
            {
                'title': 'Cloud Computing Trends and Infrastructure Updates',
                'summary': 'Discover the latest developments in cloud platforms, serverless computing, and distributed systems.',
                'url': 'https://techcrunch.com/',
                'source': 'TechCrunch',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Cloud'
            },
            {
                'title': 'Cybersecurity Best Practices and Threat Intelligence',
                'summary': 'Stay informed about emerging security threats, best practices, and protective measures.',
                'url': 'https://www.wired.com/category/security/',
                'source': 'Wired',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Security'
            },
            {
                'title': 'Web Development Frameworks and JavaScript Ecosystem',
                'summary': 'Learn about new releases in React, Vue, Angular, and the latest JavaScript tools.',
                'url': 'https://dev.to/',
                'source': 'Dev.to',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Web Dev'
            },
            {
                'title': 'Mobile App Development and Cross-Platform Solutions',
                'summary': 'Updates on iOS, Android, React Native, and Flutter development.',
                'url': 'https://developer.android.com/',
                'source': 'Android Developers',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Mobile'
            },
            {
                'title': 'DevOps Tools and CI/CD Pipeline Innovations',
                'summary': 'Explore automation tools, container orchestration, and deployment strategies.',
                'url': 'https://kubernetes.io/blog/',
                'source': 'Kubernetes Blog',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'DevOps'
            },
            {
                'title': 'Database Technologies and Data Management',
                'summary': 'News about SQL, NoSQL databases, data warehousing, and analytics platforms.',
                'url': 'https://www.postgresql.org/about/news/',
                'source': 'PostgreSQL',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Databases'
            },
            {
                'title': 'Blockchain and Cryptocurrency Developments',
                'summary': 'Latest updates in blockchain technology, smart contracts, and decentralized applications.',
                'url': 'https://ethereum.org/en/',
                'source': 'Ethereum',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Blockchain'
            },
            {
                'title': 'Open Source Projects and Community Contributions',
                'summary': 'Trending repositories, major releases, and collaborative development initiatives.',
                'url': 'https://github.com/trending',
                'source': 'GitHub',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Open Source'
            },
            {
                'title': 'Software Engineering Best Practices and Architecture',
                'summary': 'Design patterns, system architecture, and scalable software development methods.',
                'url': 'https://martinfowler.com/',
                'source': 'Martin Fowler',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Software Engineering'
            }
        ]
    
    def _scrape_ai_news(self):
        ai_news = []
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            ai_news.extend(self._scrape_ai_from_hackernews(headers))
            
            if len(ai_news) < 5:
                ai_news.extend(self._get_fallback_ai_news())
            
        except Exception as e:
            print(f"Error scraping AI news: {e}")
            ai_news = self._get_fallback_ai_news()
        
        return ai_news[:10]
    
    def _scrape_ai_from_hackernews(self, headers):
        news_items = []
        try:
            search_url = 'https://news.ycombinator.com/newest'
            response = requests.get(search_url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            stories = soup.find_all('tr', class_='athing', limit=15)
            
            ai_keywords = ['ai', 'artificial intelligence', 'machine learning', 'neural', 'gpt', 
                          'llm', 'deep learning', 'openai', 'claude', 'gemini', 'anthropic']
            
            for story in stories:
                title_elem = story.find('span', class_='titleline')
                if title_elem:
                    link_elem = title_elem.find('a')
                    if link_elem:
                        title = link_elem.get_text(strip=True)
                        title_lower = title.lower()
                        
                        if any(keyword in title_lower for keyword in ai_keywords):
                            url = link_elem.get('href', '')
                            if not url.startswith('http'):
                                url = 'https://news.ycombinator.com/' + url
                            
                            news_items.append({
                                'title': title,
                                'summary': 'Latest AI and machine learning discussion from the tech community',
                                'url': url,
                                'source': 'Hacker News',
                                'date': datetime.now().strftime('%Y-%m-%d'),
                                'category': 'AI/ML'
                            })
                            
                            if len(news_items) >= 8:
                                break
        except Exception as e:
            print(f"Error scraping AI news from Hacker News: {e}")
        
        return news_items
    
    def _get_fallback_ai_news(self):
        return [
            {
                'title': 'Large Language Models: Latest Research and Developments',
                'summary': 'Explore cutting-edge research in LLMs, including GPT, Claude, Gemini, and open-source alternatives.',
                'url': 'https://arxiv.org/list/cs.CL/recent',
                'source': 'arXiv',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'AI Research'
            },
            {
                'title': 'Computer Vision Breakthroughs and Applications',
                'summary': 'Recent advancements in image recognition, object detection, and visual AI systems.',
                'url': 'https://paperswithcode.com/area/computer-vision',
                'source': 'Papers with Code',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Computer Vision'
            },
            {
                'title': 'Natural Language Processing Innovations',
                'summary': 'New techniques in text generation, sentiment analysis, and language understanding.',
                'url': 'https://huggingface.co/blog',
                'source': 'Hugging Face',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'NLP'
            },
            {
                'title': 'Reinforcement Learning and AI Agents',
                'summary': 'Progress in training autonomous agents and decision-making systems.',
                'url': 'https://deepmind.google/discover/blog/',
                'source': 'DeepMind',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'RL'
            },
            {
                'title': 'AI Ethics and Responsible Development',
                'summary': 'Discussions on AI safety, bias mitigation, and ethical considerations.',
                'url': 'https://www.anthropic.com/news',
                'source': 'Anthropic',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'AI Ethics'
            },
            {
                'title': 'Generative AI Tools and Applications',
                'summary': 'Updates on image generation, video synthesis, and creative AI tools.',
                'url': 'https://openai.com/blog',
                'source': 'OpenAI',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'Generative AI'
            },
            {
                'title': 'Machine Learning Operations (MLOps)',
                'summary': 'Best practices for deploying, monitoring, and scaling ML models in production.',
                'url': 'https://mlops.community/',
                'source': 'MLOps Community',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'MLOps'
            },
            {
                'title': 'AI Hardware and Computing Infrastructure',
                'summary': 'Innovations in GPUs, TPUs, and specialized AI accelerators.',
                'url': 'https://blogs.nvidia.com/blog/category/deep-learning/',
                'source': 'NVIDIA',
                'date': datetime.now().strftime('%Y-%m-%d'),
                'category': 'AI Hardware'
            }
        ]
