JOB_SKILLS = {
    "Python Developer": ["python", "django", "sql", "api", "git"],
    "Frontend Developer": ["html", "css", "javascript", "react", "api"],
    "Data Analyst": ["python", "excel", "sql", "pandas", "visualization"],
    "Java Developer": ["java", "spring", "sql", "oops", "api"],
    "Full Stack Developer": ["python", "django", "javascript", "react", "sql", "api"],
}


def calculate_match(job_role, candidate_skills_str):
    required_skills = JOB_SKILLS.get(job_role, [])
    if not required_skills:
        return 0, [], []

    candidate_skills = [s.strip().lower() for s in candidate_skills_str.split(',') if s.strip()]

    matched = [s for s in required_skills if s in candidate_skills]
    missing = [s for s in required_skills if s not in candidate_skills]

    match_percentage = int((len(matched) / len(required_skills)) * 100)

    return match_percentage, matched, missing


def get_status_from_match(match_percentage):
    if match_percentage >= 70:
        return 'Shortlisted'
    elif match_percentage >= 40:
        return 'Pending'
    else:
        return 'Rejected'
