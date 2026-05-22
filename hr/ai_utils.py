import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('OPENROUTER_API_KEY')
MODEL = os.getenv('OPENROUTER_MODEL', 'mistralai/mistral-7b-instruct:free')
API_URL = 'https://openrouter.ai/api/v1/chat/completions'

HEADERS = {
    'Authorization': f'Bearer {API_KEY}',
    'Content-Type': 'application/json',
    'HTTP-Referer': 'http://localhost:8000',
    'X-Title': 'AI HR Management System',
}


def is_api_available():
    return bool(API_KEY) and API_KEY != 'your_api_key_here' and len(API_KEY) > 10


def generate_feedback(candidate):
    if not is_api_available():
        return "OpenRouter API key not configured. Please set OPENROUTER_API_KEY in .env file."

    prompt = f"""
You are an HR expert. Provide detailed resume feedback for the following candidate.

Candidate Name: {candidate.name}
Job Role: {candidate.job_role}
Skills: {candidate.skills}
Experience: {candidate.experience} years
Resume Text: {candidate.resume_text or 'Not provided'}

Please provide:
1. Overall resume assessment
2. Strengths
3. Areas for improvement
4. Suggestions for the candidate to improve their profile
    """

    try:
        data = {
            'model': MODEL,
            'messages': [{'role': 'user', 'content': prompt}],
        }
        response = requests.post(API_URL, headers=HEADERS, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            return f"Error from OpenRouter API: {response.status_code}"
    except Exception as e:
        return f"Error generating feedback: {str(e)}"


def generate_interview_questions(candidate):
    if not is_api_available():
        return "OpenRouter API key not configured. Please set OPENROUTER_API_KEY in .env file."

    prompt = f"""
You are an HR interviewer. Generate 5 interview questions for the following candidate.

Candidate Name: {candidate.name}
Job Role: {candidate.job_role}
Skills: {candidate.skills}
Experience: {candidate.experience} years

For each question, provide:
1. The question
2. What to look for in the answer
3. Expected key points
    """

    try:
        data = {
            'model': MODEL,
            'messages': [{'role': 'user', 'content': prompt}],
        }
        response = requests.post(API_URL, headers=HEADERS, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            return f"Error from OpenRouter API: {response.status_code}"
    except Exception as e:
        return f"Error generating questions: {str(e)}"
