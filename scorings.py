from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

def score_resume(resume_entities, jd_entities):
    vectorizer = TfidfVectorizer()
    corpus = [resume_entities['text'], jd_entities['text']]
    vectors = vectorizer.fit_transform(corpus)

    # Overall content similarity score
    overall_score = cosine_similarity(vectors[0], vectors[1])[0][0]

    # Section-wise scores
    skills_score = len(set(resume_entities['skills']) & set(jd_entities['skills'])) / len(set(jd_entities['skills'])) if jd_entities['skills'] else 0
    experience_score = len(set(resume_entities['experience']) & set(jd_entities['experience'])) / len(set(jd_entities['experience'])) if jd_entities['experience'] else 0
    education_score = len(set(resume_entities['education']) & set(jd_entities['education'])) / len(set(jd_entities['education'])) if jd_entities['education'] else 0

    # Missing skills detection
    missing_skills = list(set(jd_entities['skills']) - set(resume_entities['skills']))

    # Experience level matching
    resume_experience_years = sum(extract_years(exp) for exp in resume_entities['experience'])
    jd_experience_years = sum(extract_years(exp) for exp in jd_entities['experience'])
    experience_match = resume_experience_years >= jd_experience_years

    # ATS score simulation (advanced)
    ats_score = calculate_ats_score(resume_entities['text'], jd_entities['text'], resume_entities, jd_entities)

    feedback = {
        'overall_score': overall_score,
        'skills_score': skills_score,
        'experience_score': experience_score,
        'education_score': education_score,
        'missing_skills': missing_skills,
        'experience_match': experience_match,
        'ats_score': ats_score
    }
    return feedback

def extract_years(text):
    match = re.search(r'\d+', text)
    return int(match.group(0)) if match else 0

def calculate_ats_score(resume_text, jd_text, resume_entities, jd_entities):
    """
    Advanced ATS scoring simulation based on multiple factors
    """
    score = 0
    max_score = 100
    
    # 1. Keyword density (30 points)
    jd_keywords = set(jd_text.lower().split())
    resume_keywords = set(resume_text.lower().split())
    keyword_match_ratio = len(jd_keywords & resume_keywords) / len(jd_keywords) if jd_keywords else 0
    score += keyword_match_ratio * 30
    
    # 2. Skills matching (25 points)
    if jd_entities['skills']:
        skills_match_ratio = len(set(resume_entities['skills']) & set(jd_entities['skills'])) / len(set(jd_entities['skills']))
        score += skills_match_ratio * 25
    
    # 3. Experience relevance (20 points)
    if jd_entities['experience']:
        exp_match_ratio = len(set(resume_entities['experience']) & set(jd_entities['experience'])) / len(set(jd_entities['experience']))
        score += exp_match_ratio * 20
    
    # 4. Education matching (15 points)
    if jd_entities['education']:
        edu_match_ratio = len(set(resume_entities['education']) & set(jd_entities['education'])) / len(set(jd_entities['education']))
        score += edu_match_ratio * 15
    
    # 5. Resume format and structure (10 points)
    format_score = calculate_format_score(resume_text)
    score += format_score * 10
    
    return min(score / max_score, 1.0)  # Normalize to 0-1

def calculate_format_score(resume_text):
    """
    Evaluate resume formatting and structure
    """
    score = 0
    
    # Check for common resume sections
    sections = ['experience', 'education', 'skills', 'summary', 'objective']
    for section in sections:
        if section.lower() in resume_text.lower():
            score += 0.2
    
    # Check for contact information patterns
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    
    if re.search(email_pattern, resume_text):
        score += 0.15
    if re.search(phone_pattern, resume_text):
        score += 0.15
    
    # Penalize very short or very long resumes
    word_count = len(resume_text.split())
    if 200 <= word_count <= 800:  # Optimal range
        score += 0.2
    elif word_count < 100 or word_count > 1200:  # Poor range
        score -= 0.1
    
    return max(0, min(score, 1.0))  # Clamp between 0 and 1
