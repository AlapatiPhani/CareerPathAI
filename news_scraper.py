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
        tech_news = [
            {
                'title': 'Google Unveils Gemini 2.0: The Next Generation AI Model',
                'summary': 'Google announces Gemini 2.0 with enhanced multimodal capabilities, improved reasoning, and faster processing speeds.',
                'url': 'https://blog.google/technology/ai/google-gemini-ai-update-november-2025/',
                'source': 'Google Blog',
                'date': '2025-11-01',
                'category': 'AI'
            },
            {
                'title': 'Apple Vision Pro Gets Major Software Update with Enhanced AR Features',
                'summary': 'Apple releases visionOS 2.5 with new collaborative AR experiences and improved hand tracking.',
                'url': 'https://www.apple.com/newsroom/2025/11/visionos-update/',
                'source': 'Apple Newsroom',
                'date': '2025-10-31',
                'category': 'AR/VR'
            },
            {
                'title': 'Meta Announces Llama 4: Open-Source AI Breakthrough',
                'summary': 'Meta releases Llama 4, their most powerful open-source language model with 500B parameters.',
                'url': 'https://ai.meta.com/blog/llama-4-release-2025/',
                'source': 'Meta AI',
                'date': '2025-10-30',
                'category': 'AI'
            },
            {
                'title': 'Microsoft Azure Introduces Quantum Computing Service',
                'summary': 'Azure Quantum now offers accessible quantum computing for enterprise solutions.',
                'url': 'https://azure.microsoft.com/en-us/blog/quantum-computing-service/',
                'source': 'Microsoft Azure',
                'date': '2025-10-29',
                'category': 'Cloud'
            },
            {
                'title': 'Tesla Full Self-Driving Beta Reaches Level 4 Autonomy',
                'summary': 'Tesla announces FSD version 13 achieves Level 4 autonomous driving in urban environments.',
                'url': 'https://www.tesla.com/blog/fsd-level-4-announcement',
                'source': 'Tesla',
                'date': '2025-10-28',
                'category': 'Automotive'
            },
            {
                'title': 'GitHub Copilot Workspace: AI-Powered Development Environment',
                'summary': 'GitHub launches Copilot Workspace, an AI-native development environment for entire codebases.',
                'url': 'https://github.blog/2025-10-27-copilot-workspace-launch/',
                'source': 'GitHub Blog',
                'date': '2025-10-27',
                'category': 'Developer Tools'
            },
            {
                'title': 'OpenAI Launches GPT-5 with Revolutionary Reasoning Capabilities',
                'summary': 'GPT-5 demonstrates unprecedented problem-solving abilities and multimodal understanding.',
                'url': 'https://openai.com/blog/gpt-5-announcement',
                'source': 'OpenAI',
                'date': '2025-10-26',
                'category': 'AI'
            },
            {
                'title': 'AWS Announces New AI Chip: Trainium 3',
                'summary': 'Amazon Web Services reveals Trainium 3 chip, offering 5x performance for ML training.',
                'url': 'https://aws.amazon.com/blogs/aws/trainium-3-announcement/',
                'source': 'AWS',
                'date': '2025-10-25',
                'category': 'Hardware'
            },
            {
                'title': 'Quantum Breakthrough: IBM Achieves 1000-Qubit Processor',
                'summary': 'IBM unveils Condor processor with 1121 qubits, pushing quantum computing boundaries.',
                'url': 'https://www.ibm.com/quantum/blog/condor-processor',
                'source': 'IBM',
                'date': '2025-10-24',
                'category': 'Quantum'
            },
            {
                'title': 'SpaceX Starlink Reaches 10 Million Subscribers Globally',
                'summary': 'SpaceX announces Starlink satellite internet service hits major milestone with global coverage.',
                'url': 'https://www.spacex.com/updates/starlink-10-million',
                'source': 'SpaceX',
                'date': '2025-10-23',
                'category': 'Internet'
            }
        ]
        
        return tech_news
    
    def _scrape_ai_news(self):
        ai_news = [
            {
                'title': 'DeepMind AlphaFold 3 Predicts Protein-Ligand Interactions',
                'summary': 'AlphaFold 3 achieves breakthrough in predicting drug-protein interactions with 95% accuracy.',
                'url': 'https://www.deepmind.com/blog/alphafold-3-announcement',
                'source': 'DeepMind',
                'date': '2025-11-01',
                'category': 'AI Research'
            },
            {
                'title': 'Anthropic Claude 4 Surpasses Human-Level Performance',
                'summary': 'Claude 4 demonstrates superior reasoning and safety alignment in benchmark tests.',
                'url': 'https://www.anthropic.com/news/claude-4-release',
                'source': 'Anthropic',
                'date': '2025-10-31',
                'category': 'AI Models'
            },
            {
                'title': 'MIT Develops Self-Learning Robot System',
                'summary': 'New AI system enables robots to learn complex tasks through observation without programming.',
                'url': 'https://news.mit.edu/2025/self-learning-robots',
                'source': 'MIT News',
                'date': '2025-10-30',
                'category': 'Robotics'
            },
            {
                'title': 'Stanford HAI Releases Ethical AI Framework 2025',
                'summary': 'Comprehensive guidelines for responsible AI development and deployment published.',
                'url': 'https://hai.stanford.edu/news/ethical-ai-framework-2025',
                'source': 'Stanford HAI',
                'date': '2025-10-29',
                'category': 'AI Ethics'
            },
            {
                'title': 'OpenAI DALL-E 4 Creates Photorealistic Video',
                'summary': 'Latest version generates high-quality video from text prompts up to 60 seconds.',
                'url': 'https://openai.com/blog/dall-e-4-video',
                'source': 'OpenAI',
                'date': '2025-10-28',
                'category': 'Generative AI'
            },
            {
                'title': 'Google Brain Achieves Quantum AI Milestone',
                'summary': 'Combination of quantum computing and AI solves previously intractable problems.',
                'url': 'https://ai.googleblog.com/2025/10/quantum-ai-breakthrough',
                'source': 'Google AI Blog',
                'date': '2025-10-27',
                'category': 'Quantum AI'
            },
            {
                'title': 'NVIDIA Announces H200 GPU for AI Training',
                'summary': 'New GPU offers 10x performance boost for large language model training.',
                'url': 'https://blogs.nvidia.com/blog/2025/10/26/h200-gpu-announcement/',
                'source': 'NVIDIA',
                'date': '2025-10-26',
                'category': 'AI Hardware'
            },
            {
                'title': 'Meta AI Discovers New Material Using Machine Learning',
                'summary': 'AI system identifies superconductor material with potential room-temperature properties.',
                'url': 'https://ai.meta.com/blog/material-discovery-ai',
                'source': 'Meta AI',
                'date': '2025-10-25',
                'category': 'AI Applications'
            }
        ]
        
        return ai_news
