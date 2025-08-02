import spacy
import PyPDF2
import docx
import re
from collections import Counter

nlp = spacy.load('en_core_web_sm')

# Comprehensive skill database
TECHNICAL_SKILLS = [
    'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'sql', 'nosql',
    'react', 'angular', 'vue', 'node.js', 'express', 'django', 'flask', 'spring',
    'machine learning', 'deep learning', 'artificial intelligence', 'data science',
    'data analysis', 'statistics', 'pandas', 'numpy', 'tensorflow', 'pytorch',
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github',
    'mongodb', 'postgresql', 'mysql', 'redis', 'elasticsearch', 'kafka',
    'html', 'css', 'bootstrap', 'sass', 'less', 'webpack', 'babel',
    'rest api', 'graphql', 'microservices', 'devops', 'ci/cd', 'agile', 'scrum'
]

SOFT_SKILLS = [
    'leadership', 'teamwork', 'communication', 'problem solving', 'analytical thinking',
    'project management', 'time management', 'critical thinking', 'creativity',
    'adaptability', 'collaboration', 'mentoring', 'presentation skills'
]

ALL_SKILLS = TECHNICAL_SKILLS + SOFT_SKILLS

# Create dynamic regex patterns
SKILL_PATTERN = re.compile(r'\b(' + '|'.join(re.escape(skill) for skill in ALL_SKILLS) + r')\b', re.IGNORECASE)
EXPERIENCE_PATTERN = re.compile(r'(\d+\+?\s*(?:years?|yrs?)\s*(?:of\s*)?(?:experience|exp|work|professional))', re.IGNORECASE)
EDUCATION_PATTERN = re.compile(r'(bachelor\'?s?|master\'?s?|phd|doctorate|mba|degree|diploma|certificate|b\.?[a-z]+|m\.?[a-z]+|university|college)', re.IGNORECASE)

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ''
    for page in reader.pages:
        text += page.extract_text() + '\n'
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    return '\n'.join([para.text for para in doc.paragraphs])

def parse_resume(file, is_jd=False):
    if isinstance(file, str):
        # If input is a string (likely job description text)
        text = file
    else:
        # Input is file-like object, so reset pointer before reading
        file.seek(0)
        if hasattr(file, 'filename'):
            filename = file.filename.lower()
        else:
            filename = ''
        
        if filename.endswith('.pdf'):
            text = extract_text_from_pdf(file)
        elif filename.endswith('.docx'):
            text = extract_text_from_docx(file)
        else:
            text = file.read().decode('utf-8')
    
    
    doc = nlp(text)

    # Use regex to find custom entities
    skills = SKILL_PATTERN.findall(text)
    experience = EXPERIENCE_PATTERN.findall(text)
    education = EDUCATION_PATTERN.findall(text)

    return {
        'skills': skills,
        'experience': experience,
        'education': education,
        'text': text
    }
