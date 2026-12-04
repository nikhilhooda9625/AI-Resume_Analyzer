"""
Skill Extraction Module for AI Resume Analyzer
Extracts skills from resume text using NLP techniques
"""

import re
import pandas as pd
from typing import List, Dict, Set, Tuple
from collections import Counter


class SkillExtractor:
    """Extracts skills from resume text"""
    
    def __init__(self):
        # Load skill databases
        self.technical_skills = self._load_technical_skills()
        self.soft_skills = self._load_soft_skills()
        self.tools_and_technologies = self._load_tools()
        
        # Combine all skills
        self.all_skills = self.technical_skills | self.soft_skills | self.tools_and_technologies
        
    def _load_technical_skills(self) -> Set[str]:
        """Load technical skills database"""
        skills = {
            # Programming Languages
            'python', 'java', 'javascript', 'c++', 'c#', 'c', 'ruby', 'go', 'rust',
            'swift', 'kotlin', 'scala', 'haskell', 'elixir', 'clojure', 'perl',
            'php', 'typescript', 'r', 'matlab', 'julia', 'lua', 'dart', 'objective-c',
            
            # Web Development
            'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django',
            'flask', 'spring', 'asp.net', 'rails', 'laravel', 'jquery', 'bootstrap',
            'tailwind', 'sass', 'less', 'webpack', 'babel', 'next.js', 'nuxt.js',
            
            # Data Science & ML
            'machine learning', 'deep learning', 'artificial intelligence', 'nlp',
            'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas', 'numpy',
            'matplotlib', 'seaborn', 'plotly', 'jupyter', 'spark', 'hadoop',
            'data analysis', 'statistics', 'data mining', 'data visualization',
            
            # Databases
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'cassandra', 'dynamodb', 'sqlite', 'oracle', 'sql server', 'neo4j',
            
            # Cloud & DevOps
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git',
            'ci/cd', 'terraform', 'ansible', 'chef', 'puppet', 'linux', 'bash',
            'shell scripting', 'devops', 'microservices', 'serverless',
            
            # Mobile Development
            'android', 'ios', 'react native', 'flutter', 'swift', 'kotlin',
            'xamarin', 'ionic', 'cordova',
            
            # Cybersecurity
            'penetration testing', 'ethical hacking', 'network security',
            'information security', 'cybersecurity', 'encryption', 'firewall',
            'vpn', 'siem', 'ids', 'ips',
            
            # Other Technical
            'git', 'github', 'gitlab', 'bitbucket', 'jira', 'confluence',
            'agile', 'scrum', 'kanban', 'rest api', 'graphql', 'soap',
            'json', 'xml', 'yaml', 'api', 'web services', 'microservices'
        }
        return skills
    
    def _load_soft_skills(self) -> Set[str]:
        """Load soft skills database"""
        skills = {
            'leadership', 'communication', 'teamwork', 'problem solving',
            'critical thinking', 'time management', 'adaptability', 'creativity',
            'collaboration', 'interpersonal skills', 'presentation skills',
            'negotiation', 'decision making', 'analytical thinking', 'organization',
            'multitasking', 'attention to detail', 'customer service', 'mentoring',
            'coaching', 'delegation', 'strategic planning', 'project management'
        }
        return skills
    
    def _load_tools(self) -> Set[str]:
        """Load tools and technologies database"""
        tools = {
            # Development Tools
            'visual studio', 'vscode', 'intellij', 'eclipse', 'xcode', 'android studio',
            'postman', 'swagger', 'fiddler', 'chrome devtools',
            
            # Design Tools
            'figma', 'sketch', 'adobe xd', 'photoshop', 'illustrator', 'invision',
            
            # Data Tools
            'tableau', 'power bi', 'looker', 'qlik', 'excel', 'google sheets',
            
            # Project Management
            'trello', 'asana', 'monday.com', 'notion', 'slack', 'microsoft teams',
            
            # Testing Tools
            'selenium', 'junit', 'pytest', 'jest', 'cypress', 'postman'
        }
        return tools
    
    def extract_skills_from_text(self, text: str) -> Dict[str, List[str]]:
        """
        Extract skills from resume text
        
        Args:
            text: Resume text
            
        Returns:
            Dictionary with categorized skills
        """
        if text is None or not isinstance(text, str):
            return {
                'technical': [],
                'soft': [],
                'tools': [],
                'all': []
            }
        
        text_lower = text.lower()
        
        # Extract technical skills
        technical_found = []
        for skill in self.technical_skills:
            if skill in text_lower:
                technical_found.append(skill)
        
        # Extract soft skills
        soft_found = []
        for skill in self.soft_skills:
            if skill in text_lower:
                soft_found.append(skill)
        
        # Extract tools
        tools_found = []
        for tool in self.tools_and_technologies:
            if tool in text_lower:
                tools_found.append(tool)
        
        # Combine all
        all_found = list(set(technical_found + soft_found + tools_found))
        
        return {
            'technical': sorted(technical_found),
            'soft': sorted(soft_found),
            'tools': sorted(tools_found),
            'all': sorted(all_found)
        }
    
    def extract_skills_from_list(self, skills_text: str) -> List[str]:
        """
        Extract skills from pipe/comma-separated list
        
        Args:
            skills_text: Skills string (e.g., "Python|Java|React")
            
        Returns:
            List of skills
        """
        if skills_text is None or not isinstance(skills_text, str):
            return []
        
        # Split by common delimiters
        skills = re.split(r'[|,;]', skills_text)
        
        # Clean and normalize
        skills = [skill.strip().lower() for skill in skills if skill.strip()]
        
        # Filter to known skills
        known_skills = [skill for skill in skills if skill in self.all_skills]
        
        return sorted(known_skills)
    
    def calculate_skill_match_score(self, candidate_skills: List[str], 
                                    required_skills: List[str]) -> Dict[str, any]:
        """
        Calculate skill match score between candidate and requirements
        
        Args:
            candidate_skills: List of candidate's skills
            required_skills: List of required skills
            
        Returns:
            Dictionary with match metrics
        """
        candidate_set = set([s.lower() for s in candidate_skills])
        required_set = set([s.lower() for s in required_skills])
        
        # Find matches
        matched_skills = candidate_set & required_set
        missing_skills = required_set - candidate_set
        
        # Calculate scores
        if len(required_skills) > 0:
            match_percentage = (len(matched_skills) / len(required_skills)) * 100
        else:
            match_percentage = 0
        
        return {
            'matched_skills': sorted(list(matched_skills)),
            'missing_skills': sorted(list(missing_skills)),
            'match_count': len(matched_skills),
            'required_count': len(required_skills),
            'match_percentage': match_percentage
        }
    
    def get_skill_frequency(self, resumes_data: List[Dict]) -> Dict[str, int]:
        """
        Calculate frequency of skills across multiple resumes
        
        Args:
            resumes_data: List of resume dictionaries
            
        Returns:
            Dictionary with skill frequencies
        """
        skill_counter = Counter()
        
        for resume in resumes_data:
            skills_text = resume.get('Skills', '')
            extracted = self.extract_skills_from_list(skills_text)
            skill_counter.update(extracted)
        
        return dict(skill_counter)
    
    def get_top_skills(self, resumes_data: List[Dict], top_n: int = 20) -> List[Tuple[str, int]]:
        """
        Get top N most common skills
        
        Args:
            resumes_data: List of resume dictionaries
            top_n: Number of top skills to return
            
        Returns:
            List of (skill, count) tuples
        """
        skill_freq = self.get_skill_frequency(resumes_data)
        top_skills = sorted(skill_freq.items(), key=lambda x: x[1], reverse=True)[:top_n]
        return top_skills


if __name__ == "__main__":
    # Test the skill extractor
    extractor = SkillExtractor()
    
    # Test with sample text
    sample_text = """
    Software Engineer with expertise in Python, Java, and React.
    Experience with machine learning using TensorFlow and PyTorch.
    Skilled in SQL, MongoDB, and AWS cloud services.
    Strong leadership and communication skills.
    """
    
    print("Extracting skills from text:")
    skills = extractor.extract_skills_from_text(sample_text)
    print(f"Technical Skills: {skills['technical']}")
    print(f"Soft Skills: {skills['soft']}")
    print(f"Tools: {skills['tools']}")
    print(f"All Skills: {skills['all']}")
    
    # Test skill matching
    candidate_skills = ['python', 'java', 'react', 'sql', 'aws']
    required_skills = ['python', 'java', 'react', 'sql', 'mongodb', 'aws']
    
    print("\nSkill Match Score:")
    match = extractor.calculate_skill_match_score(candidate_skills, required_skills)
    print(f"Matched: {match['matched_skills']}")
    print(f"Missing: {match['missing_skills']}")
    print(f"Match Percentage: {match['match_percentage']:.1f}%")
