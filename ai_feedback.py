import google.generativeai as genai
import re
import os
from collections import Counter

# Configure Google Gemini API
# Set your API key as an environment variable: GEMINI_API_KEY
genai.configure(api_key=os.getenv('GEMINI_API_KEY', 'AIzaSyBR65iM5CEGh2xSmgoHKcaJfepvUkmrg88'))

# Initialize the model
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_ai_feedback(prompt):
    """
    Generate AI feedback using Google Gemini
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"AI feedback unavailable: {str(e)}"

def keyword_optimization(resume_text, jd_text):
    """
    Advanced keyword optimization using AI analysis
    """
    prompt = f"""
    Analyze this job description and resume to suggest specific keywords that should be added to the resume:
    
    Job Description:
    {jd_text[:1000]}...
    
    Resume:
    {resume_text[:1000]}...
    
    Please provide:
    1. Top 10 missing keywords that appear in the job description but not in the resume
    2. Industry-specific terms that would strengthen the resume
    3. Action verbs that would improve impact
    
    Format your response as a structured list.
    """
    
    ai_response = generate_ai_feedback(prompt)
    
    # Also do basic keyword extraction as fallback
    jd_words = set(word.lower() for word in re.findall(r'\b\w{3,}\b', jd_text))
    resume_words = set(word.lower() for word in re.findall(r'\b\w{3,}\b', resume_text))
    missing_keywords = list(jd_words - resume_words)[:10]  # Top 10
    
    return {
        'ai_suggestions': ai_response,
        'missing_keywords': missing_keywords
    }

def format_structure_analysis(resume_text):
    """
    Comprehensive format and structure analysis
    """
    prompt = f"""
    Analyze this resume for formatting, structure, and presentation issues:
    
    Resume Text:
    {resume_text[:1500]}...
    
    Please provide specific feedback on:
    1. Resume structure and organization
    2. Missing essential sections
    3. Length and content density
    4. Professional presentation
    5. ATS compatibility issues
    
    Provide actionable recommendations for improvement.
    """
    
    ai_feedback = generate_ai_feedback(prompt)
    
    # Basic structural analysis
    basic_suggestions = []
    sections = ['experience', 'education', 'skills', 'summary', 'objective', 'contact']
    missing_sections = [section for section in sections if section not in resume_text.lower()]
    
    if missing_sections:
        basic_suggestions.append(f"Missing sections: {', '.join(missing_sections)}")
    
    word_count = len(resume_text.split())
    if word_count < 200:
        basic_suggestions.append("Resume is too short - aim for 300-600 words")
    elif word_count > 1000:
        basic_suggestions.append("Resume might be too long - consider condensing to 1-2 pages")
    
    # Check for contact information
    has_email = bool(re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text))
    has_phone = bool(re.search(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', resume_text))
    
    if not has_email:
        basic_suggestions.append("Add email address for contact information")
    if not has_phone:
        basic_suggestions.append("Add phone number for contact information")
    
    return {
        'ai_analysis': ai_feedback,
        'basic_suggestions': basic_suggestions,
        'word_count': word_count,
        'has_contact_info': has_email and has_phone
    }

def generate_resume_improvements(resume_text, jd_text, missing_skills):
    """
    Generate specific resume improvement suggestions
    """
    prompt = f"""
    As a professional resume writer and career coach, analyze this resume against the job description and provide specific improvement suggestions:
    
    Job Description:
    {jd_text[:1000]}...
    
    Current Resume:
    {resume_text[:1000]}...
    
    Missing Skills Identified: {', '.join(missing_skills[:10])}
    
    Please provide:
    1. 5 specific ways to better align the resume with this job
    2. How to incorporate the missing skills naturally
    3. Suggestions for improving impact statements
    4. Ways to highlight relevant experience more effectively
    5. Industry-specific improvements
    
    Make suggestions concrete and actionable.
    """
    
    return generate_ai_feedback(prompt)

def personalized_recommendations(resume_text, jd_text):
    """
    Generate personalized recommendations based on job role and industry
    """
    # Extract job role from JD
    job_role_match = re.search(r'(?:job title|position|role):\s*([^\n]+)', jd_text.lower())
    job_role = job_role_match.group(1) if job_role_match else "the target position"
    
    prompt = f"""
    As a career advisor, provide personalized recommendations for this candidate applying to {job_role}:
    
    Job Description:
    {jd_text[:800]}...
    
    Candidate's Resume:
    {resume_text[:800]}...
    
    Please provide:
    1. Career positioning advice specific to this role
    2. Skills gap analysis and development recommendations
    3. Industry trends they should be aware of
    4. Networking and application strategy tips
    5. Interview preparation suggestions based on their background
    
    Tailor advice to their specific situation and the target role.
    """
    
    return generate_ai_feedback(prompt)

def generate_comprehensive_feedback(resume_entities, jd_entities, results):
    """
    Generate comprehensive AI-powered feedback combining all analyses
    """
    # Get all AI feedback
    keyword_analysis = keyword_optimization(resume_entities['text'], jd_entities['text'])
    format_analysis = format_structure_analysis(resume_entities['text'])
    improvement_suggestions = generate_resume_improvements(
        resume_entities['text'], 
        jd_entities['text'], 
        results.get('missing_skills', [])
    )
    personal_recommendations = personalized_recommendations(
        resume_entities['text'], 
        jd_entities['text']
    )
    
    return {
        'keyword_optimization': keyword_analysis,
        'format_analysis': format_analysis,
        'improvement_suggestions': improvement_suggestions,
        'personalized_recommendations': personal_recommendations,
        'overall_score': results.get('ats_score', 0)
    }
