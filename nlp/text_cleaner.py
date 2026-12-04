"""
Text Cleaning Module for AI Resume Analyzer
Cleans and normalizes resume text for NLP processing
"""

import re
import string
from typing import List, Optional
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer


# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')


class TextCleaner:
    """Cleans and normalizes text data for NLP processing"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        
        # Additional resume-specific stopwords
        self.resume_stopwords = {
            'resume', 'cv', 'curriculum', 'vitae', 'summary', 'highlights',
            'experience', 'education', 'skills', 'projects', 'certifications',
            'objective', 'profile', 'contact', 'phone', 'email', 'address'
        }
        self.stop_words.update(self.resume_stopwords)
    
    def clean_text(self, text: str, 
                   lowercase: bool = True,
                   remove_punctuation: bool = True,
                   remove_numbers: bool = False,
                   remove_stopwords: bool = True,
                   lemmatize: bool = False) -> str:
        """
        Clean text with various options
        
        Args:
            text: Input text to clean
            lowercase: Convert to lowercase
            remove_punctuation: Remove punctuation
            remove_numbers: Remove numbers
            remove_stopwords: Remove stopwords
            lemmatize: Apply lemmatization
            
        Returns:
            Cleaned text
        """
        if text is None or not isinstance(text, str):
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Lowercase
        if lowercase:
            text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove phone numbers
        text = re.sub(r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}', '', text)
        
        # Remove punctuation
        if remove_punctuation:
            # Keep some punctuation that might be meaningful in resumes
            text = re.sub(r'[^\w\s\.,;\-\(\)]', '', text)
        
        # Remove numbers
        if remove_numbers:
            text = re.sub(r'\d+', '', text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords
        if remove_stopwords:
            tokens = [token for token in tokens if token not in self.stop_words]
        
        # Lemmatize
        if lemmatize:
            tokens = [self.lemmatizer.lemmatize(token) for token in tokens]
        
        # Join back to text
        cleaned_text = ' '.join(tokens)
        
        # Remove extra whitespace again
        cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()
        
        return cleaned_text
    
    def clean_resume_text(self, text: str) -> str:
        """
        Apply resume-specific cleaning pipeline
        
        Args:
            text: Resume text
            
        Returns:
            Cleaned resume text
        """
        if text is None or not isinstance(text, str):
            return ""
        
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', ' ', text)
        
        # Remove special characters but keep meaningful ones
        text = re.sub(r'[^\w\s\.,;\-\(\)/\+]', ' ', text)
        
        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        # Clean with standard pipeline
        cleaned = self.clean_text(
            text,
            lowercase=True,
            remove_punctuation=True,
            remove_numbers=False,  # Keep numbers for experience
            remove_stopwords=False,  # Keep stopwords for context
            lemmatize=False
        )
        
        return cleaned
    
    def extract_sentences(self, text: str) -> List[str]:
        """
        Extract sentences from text
        
        Args:
            text: Input text
            
        Returns:
            List of sentences
        """
        if text is None or not isinstance(text, str):
            return []
        
        # Simple sentence splitting
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        return sentences
    
    def extract_keywords(self, text: str, min_length: int = 3) -> List[str]:
        """
        Extract keywords from text
        
        Args:
            text: Input text
            min_length: Minimum keyword length
            
        Returns:
            List of keywords
        """
        if text is None or not isinstance(text, str):
            return []
        
        # Clean text
        cleaned = self.clean_text(
            text,
            lowercase=True,
            remove_punctuation=True,
            remove_numbers=True,
            remove_stopwords=True,
            lemmatize=True
        )
        
        # Extract words
        words = word_tokenize(cleaned)
        
        # Filter by length
        keywords = [word for word in words if len(word) >= min_length]
        
        return keywords
    
    def normalize_text(self, text: str) -> str:
        """
        Normalize text for comparison
        
        Args:
            text: Input text
            
        Returns:
            Normalized text
        """
        if text is None or not isinstance(text, str):
            return ""
        
        # Lowercase
        text = text.lower()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters
        text = re.sub(r'[^\w\s]', '', text)
        
        # Strip
        text = text.strip()
        
        return text
    
    def remove_duplicates(self, text: str) -> str:
        """
        Remove duplicate words/phrases from text
        
        Args:
            text: Input text
            
        Returns:
            Text with duplicates removed
        """
        if text is None or not isinstance(text, str):
            return ""
        
        words = text.split()
        seen = set()
        unique_words = []
        
        for word in words:
            if word not in seen:
                seen.add(word)
                unique_words.append(word)
        
        return ' '.join(unique_words)


if __name__ == "__main__":
    # Test the text cleaner
    cleaner = TextCleaner()
    
    sample_text = """
    John Doe - Software Engineer
    
    SUMMARY
    Experienced software engineer with 5+ years in Python, Java, and React.
    Developed scalable web applications using Django and Flask.
    
    EXPERIENCE
    Senior Developer at Tech Corp (2020-Present)
    - Led team of 5 developers
    - Built microservices architecture
    
    EDUCATION
    B.Tech Computer Science, MIT (2018)
    
    SKILLS
    Python, Java, React, Django, Flask, SQL, AWS, Git
    """
    
    print("Original Text:")
    print(sample_text)
    
    print("\nCleaned Text:")
    cleaned = cleaner.clean_resume_text(sample_text)
    print(cleaned)
    
    print("\nExtracted Sentences:")
    sentences = cleaner.extract_sentences(sample_text)
    for i, sent in enumerate(sentences, 1):
        print(f"{i}. {sent}")
    
    print("\nExtracted Keywords:")
    keywords = cleaner.extract_keywords(sample_text)
    print(keywords)
