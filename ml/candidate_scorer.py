"""
Candidate Scoring Module for AI Resume Analyzer
Calculates candidate scores based on job requirements
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, List
from nlp.skill_extractor import SkillExtractor


class CandidateScorer:
    """Scores candidates based on job requirements"""
    
    def __init__(self, weights: Dict[str, float] = None):
        """
        Initialize scorer with configurable weights
        
        Args:
            weights: Dictionary of scoring weights
        """
        self.skill_extractor = SkillExtractor()
        
        # Default weights (configurable)
        self.weights = weights or {
            'skill_match': 0.35,
            'experience': 0.25,
            'job_role_relevance': 0.15,
            'education': 0.10,
            'projects': 0.05,
            'certifications': 0.05,
            'salary_compatibility': 0.05
        }
        
        # Validate weights sum to 1
        total_weight = sum(self.weights.values())
        if abs(total_weight - 1.0) > 0.01:
            print(f"Warning: Weights sum to {total_weight}, normalizing...")
            for key in self.weights:
                self.weights[key] = self.weights[key] / total_weight
    
    def calculate_skill_score(self, candidate_skills: List[str], 
                            required_skills: List[str]) -> Dict[str, Any]:
        """Calculate skill match score"""
        if not required_skills:
            return {'score': 0, 'matched': [], 'missing': [], 'percentage': 0}
        
        match_result = self.skill_extractor.calculate_skill_match_score(
            candidate_skills, required_skills
        )
        
        return {
            'score': match_result['match_percentage'] / 100 * self.weights['skill_match'] * 100,
            'matched_skills': match_result['matched_skills'],
            'missing_skills': match_result['missing_skills'],
            'match_percentage': match_result['match_percentage'],
            'weight': self.weights['skill_match']
        }
    
    def calculate_experience_score(self, candidate_experience: float, 
                                  required_experience: float) -> Dict[str, Any]:
        """Calculate experience match score"""
        if required_experience == 0:
            return {'score': self.weights['experience'] * 100, 'status': 'N/A'}
        
        if candidate_experience >= required_experience:
            # Full points if meets or exceeds requirement
            score = self.weights['experience'] * 100
            status = 'Meets requirement'
        else:
            # Partial points based on how close they are
            ratio = candidate_experience / required_experience
            score = ratio * self.weights['experience'] * 100
            status = f'Below requirement ({candidate_experience:.1f} vs {required_experience:.1f} years)'
        
        return {
            'score': score,
            'candidate_experience': candidate_experience,
            'required_experience': required_experience,
            'status': status,
            'weight': self.weights['experience']
        }
    
    def calculate_education_score(self, candidate_education: str, 
                                 required_education: str) -> Dict[str, Any]:
        """Calculate education relevance score"""
        education_hierarchy = {
            'phd': 5,
            'doctorate': 5,
            'master': 4,
            'm.tech': 4,
            'm.sc': 4,
            'mba': 4,
            'bachelor': 3,
            'b.tech': 3,
            'b.sc': 3,
            'bca': 3,
            'diploma': 2,
            'associate': 2,
            'high school': 1,
            'not mentioned': 0
        }
        
        candidate_edu_lower = candidate_education.lower() if candidate_education else 'not mentioned'
        required_edu_lower = required_education.lower() if required_education else 'not mentioned'
        
        candidate_level = 0
        required_level = 0
        
        for edu, level in education_hierarchy.items():
            if edu in candidate_edu_lower:
                candidate_level = max(candidate_level, level)
            if edu in required_edu_lower:
                required_level = max(required_level, level)
        
        if required_level == 0:
            return {'score': self.weights['education'] * 100, 'status': 'N/A'}
        
        if candidate_level >= required_level:
            score = self.weights['education'] * 100
            status = 'Meets requirement'
        else:
            score = (candidate_level / required_level) * self.weights['education'] * 100
            status = 'Below requirement'
        
        return {
            'score': score,
            'candidate_education': candidate_education,
            'required_education': required_education,
            'status': status,
            'weight': self.weights['education']
        }
    
    def calculate_salary_score(self, candidate_salary: str, 
                               min_salary: float, max_salary: float) -> Dict[str, Any]:
        """Calculate salary compatibility score"""
        if not candidate_salary or candidate_salary == 'Not Mentioned':
            return {
                'score': self.weights['salary_compatibility'] * 50,
                'status': 'Not Mentioned'
            }
        
        # Extract numeric salary from string
        try:
            # Handle various salary formats
            salary_str = str(candidate_salary).lower()
            salary_str = salary_str.replace(',', '').replace('lpa', '').replace('k', '000')
            
            # Extract number
            import re
            salary_match = re.search(r'[\d.]+', salary_str)
            if salary_match:
                candidate_salary_num = float(salary_match.group())
            else:
                return {
                    'score': 0,
                    'status': 'Could not parse salary'
                }
            
            # Check if within range
            if min_salary <= candidate_salary_num <= max_salary:
                score = self.weights['salary_compatibility'] * 100
                status = 'Within range'
            elif candidate_salary_num < min_salary:
                score = self.weights['salary_compatibility'] * 100
                status = 'Below range (advantage)'
            else:
                # Above range - partial points
                excess_ratio = (candidate_salary_num - max_salary) / max_salary
                if excess_ratio <= 0.2:  # Within 20% of max
                    score = self.weights['salary_compatibility'] * 80
                    status = 'Slightly above range'
                else:
                    score = self.weights['salary_compatibility'] * 50
                    status = 'Above range'
            
            return {
                'score': score,
                'candidate_salary': candidate_salary,
                'salary_range': f'{min_salary}-{max_salary}',
                'status': status,
                'weight': self.weights['salary_compatibility']
            }
            
        except Exception as e:
            return {
                'score': 0,
                'status': f'Error parsing salary: {str(e)}'
            }
    
    def calculate_job_role_score(self, predicted_role: str, 
                                selected_role: str) -> Dict[str, Any]:
        """Calculate job role relevance score"""
        if not predicted_role or not selected_role:
            return {'score': 0, 'status': 'N/A'}
        
        predicted_lower = predicted_role.lower()
        selected_lower = selected_role.lower()
        
        # Exact match
        if predicted_lower == selected_lower:
            score = self.weights['job_role_relevance'] * 100
            status = 'Perfect match'
        # Partial match (contains similar terms)
        elif any(word in predicted_lower for word in selected_lower.split()):
            score = self.weights['job_role_relevance'] * 70
            status = 'Partial match'
        else:
            score = self.weights['job_role_relevance'] * 30
            status = 'Different role'
        
        return {
            'score': score,
            'predicted_role': predicted_role,
            'selected_role': selected_role,
            'status': status,
            'weight': self.weights['job_role_relevance']
        }
    
    def calculate_projects_score(self, candidate_projects: str, 
                                 required_keywords: List[str]) -> Dict[str, Any]:
        """Calculate projects relevance score"""
        if not candidate_projects or candidate_projects == 'Not Mentioned':
            return {'score': 0, 'status': 'Not Mentioned'}
        
        projects_lower = candidate_projects.lower()
        
        # Count how many required keywords appear in projects
        matched_keywords = [kw for kw in required_keywords if kw.lower() in projects_lower]
        
        if not required_keywords:
            return {'score': self.weights['projects'] * 100, 'status': 'N/A'}
        
        match_ratio = len(matched_keywords) / len(required_keywords)
        score = match_ratio * self.weights['projects'] * 100
        
        return {
            'score': score,
            'matched_keywords': matched_keywords,
            'match_ratio': match_ratio,
            'status': f'{len(matched_keywords)}/{len(required_keywords)} keywords matched',
            'weight': self.weights['projects']
        }
    
    def calculate_certifications_score(self, candidate_certifications: str) -> Dict[str, Any]:
        """Calculate certifications score"""
        if not candidate_certifications or candidate_certifications == 'Not Mentioned':
            return {'score': 0, 'status': 'Not Mentioned'}
        
        # Count certifications (simple heuristic)
        cert_count = candidate_certifications.count(',') + candidate_certifications.count('|') + 1
        
        # Score based on number of certifications
        if cert_count >= 5:
            score = self.weights['certifications'] * 100
        elif cert_count >= 3:
            score = self.weights['certifications'] * 75
        elif cert_count >= 1:
            score = self.weights['certifications'] * 50
        else:
            score = 0
        
        return {
            'score': score,
            'certification_count': cert_count,
            'status': f'{cert_count} certifications',
            'weight': self.weights['certifications']
        }
    
    def calculate_overall_score(self, candidate: Dict[str, Any], 
                               requirements: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate overall candidate score
        
        Args:
            candidate: Candidate data dictionary
            requirements: Job requirements dictionary
            
        Returns:
            Dictionary with overall score and breakdown
        """
        # Extract candidate skills
        candidate_skills = self.skill_extractor.extract_skills_from_list(
            candidate.get('Skills', '')
        )
        
        # Calculate individual scores
        scores = {
            'skill_match': self.calculate_skill_score(
                candidate_skills,
                requirements.get('required_skills', [])
            ),
            'experience': self.calculate_experience_score(
                candidate.get('Experience_Years', 0),
                requirements.get('min_experience', 0)
            ),
            'education': self.calculate_education_score(
                candidate.get('Education_Level', 'Not Mentioned'),
                requirements.get('education_requirement', '')
            ),
            'salary': self.calculate_salary_score(
                candidate.get('Salary_Expectation', 'Not Mentioned'),
                requirements.get('min_salary', 0),
                requirements.get('max_salary', float('inf'))
            ),
            'job_role': self.calculate_job_role_score(
                candidate.get('predicted_role', ''),
                requirements.get('job_role', '')
            ),
            'projects': self.calculate_projects_score(
                candidate.get('Projects', 'Not Mentioned'),
                requirements.get('required_skills', [])
            ),
            'certifications': self.calculate_certifications_score(
                candidate.get('Certifications', 'Not Mentioned')
            )
        }
        
        # Calculate total score
        total_score = sum(score['score'] for score in scores.values())
        
        # Determine category
        category = self._get_score_category(total_score)
        
        return {
            'total_score': round(total_score, 2),
            'category': category,
            'breakdown': scores
        }
    
    def _get_score_category(self, score: float) -> str:
        """Get category based on score"""
        if score >= 90:
            return 'Strongly Recommended'
        elif score >= 75:
            return 'Recommended'
        elif score >= 60:
            return 'Consider'
        elif score >= 40:
            return 'Low Match'
        else:
            return 'Not Recommended'
    
    def rank_candidates(self, candidates: List[Dict[str, Any]], 
                       requirements: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Rank candidates based on their scores
        
        Args:
            candidates: List of candidate dictionaries
            requirements: Job requirements dictionary
            
        Returns:
            Ranked list of candidates with scores
        """
        scored_candidates = []
        
        for candidate in candidates:
            score_result = self.calculate_overall_score(candidate, requirements)
            
            scored_candidate = candidate.copy()
            scored_candidate['score'] = score_result['total_score']
            scored_candidate['category'] = score_result['category']
            scored_candidate['score_breakdown'] = score_result['breakdown']
            
            scored_candidates.append(scored_candidate)
        
        # Sort by score (descending)
        scored_candidates.sort(key=lambda x: x['score'], reverse=True)
        
        # Add rank
        for rank, candidate in enumerate(scored_candidates, 1):
            candidate['rank'] = rank
        
        return scored_candidates


if __name__ == "__main__":
    # Test the candidate scorer
    scorer = CandidateScorer()
    
    # Sample candidate
    candidate = {
        'Skills': 'Python|Machine Learning|SQL|TensorFlow|Pandas',
        'Experience_Years': 3.5,
        'Education_Level': 'Bachelor\'s in Computer Science',
        'Salary_Expectation': '10 LPA',
        'predicted_role': 'Machine Learning Engineer',
        'Projects': 'Built ML model for fraud detection, NLP chatbot',
        'Certifications': 'AWS Certified, TensorFlow Developer'
    }
    
    # Sample requirements
    requirements = {
        'job_role': 'Machine Learning Engineer',
        'required_skills': ['Python', 'Machine Learning', 'SQL', 'TensorFlow'],
        'min_experience': 2,
        'education_requirement': 'Bachelor\'s',
        'min_salary': 8,
        'max_salary': 15
    }
    
    # Calculate score
    result = scorer.calculate_overall_score(candidate, requirements)
    
    print(f"Total Score: {result['total_score']:.2f}")
    print(f"Category: {result['category']}")
    print("\nScore Breakdown:")
    for component, score_data in result['breakdown'].items():
        print(f"{component}: {score_data['score']:.2f} ({score_data.get('status', 'N/A')})")
