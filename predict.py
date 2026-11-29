
import re
import joblib
import os

MODEL_PATH = "models/best_model.pkl"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Train the model first using train.py")

model = joblib.load(MODEL_PATH)

# Skill database
SKILLS = [
    "python", "java", "javascript", "typescript",
    "c", "c++", "c#", "php", "ruby", "go",
    "html", "css", "react", "angular", "vue",
    "bootstrap", "tailwind css", "next.js",
    "node.js", "express", "spring boot",
    "hibernate", "django", "flask", "fastapi",
    "rest api", "microservices",
    "sql", "mysql", "postgresql", "mongodb",
    "oracle", "redis", "sqlite",
    "machine learning", "deep learning",
    "artificial intelligence", "data science",
    "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "statistics",
    "natural language processing",
    "aws", "azure", "google cloud",
    "docker", "kubernetes", "jenkins",
    "git", "github", "linux",
    "maven", "gradle", "junit", "oop",
    "data structures", "algorithms",
    "problem solving", "communication",
    "agile", "scrum", "testing",
    "power bi", "tableau", "excel"
]

EDUCATION_LEVELS = {
    "high school": 1,
    "diploma": 2,
    "bachelor": 3,
    "b.e": 3,
    "b.tech": 3,
    "b.sc": 3,
    "master": 4,
    "m.tech": 4,
    "m.sc": 4,
    "ph.d": 5
}


def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found.append(skill)

    return sorted(set(found))


def extract_experience(text):
    text = text.lower()

    if "fresher" in text:
        return 0

    match = re.search(
        r"(\d+)\s*\+?\s*(?:years?|yrs?)",
        text
    )

    if match:
        return int(match.group(1))

    return None


def education_level(text):
    text = text.lower()

    for keyword, level in EDUCATION_LEVELS.items():
        if keyword in text:
            return level

    return None


def predict(resume, job_description):

    resume = str(resume)
    job_description = str(job_description)

    # 1. Extract skills
    candidate_skills = extract_skills(resume)
    required_skills = extract_skills(job_description)

    matched_skills = [
        skill for skill in required_skills
        if skill in candidate_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in candidate_skills
    ]

    # 2. Skill score (60 points)
    if required_skills:
        skill_score = (
            len(matched_skills) / len(required_skills)
        ) * 60
    else:
        skill_score = 0

    # 3. Experience assessment (25 points)
    candidate_exp = extract_experience(resume)
    required_exp = extract_experience(job_description)

    if candidate_exp is None or required_exp is None:
        experience_score = 0
        experience_status = "Insufficient information"

    elif candidate_exp >= required_exp:
        experience_score = 25
        experience_status = "Meets experience requirement"

    else:
        experience_score = (
            candidate_exp / max(required_exp, 1)
        ) * 25
        experience_status = "Below required experience"

    # 4. Education assessment (15 points)
    candidate_education = education_level(resume)
    required_education = education_level(job_description)

    if candidate_education is None or required_education is None:
        education_score = 0
        education_status = "Insufficient information"

    elif candidate_education >= required_education:
        education_score = 15
        education_status = "Meets education requirement"

    else:
        education_score = 0
        education_status = "Below required education"

    # 5. Calculate score using only available information
    available_weight = 0

    if required_skills:
        available_weight += 60

    if candidate_exp is not None and required_exp is not None:
        available_weight += 25

    if candidate_education is not None and required_education is not None:
        available_weight += 15

    raw_score = skill_score + experience_score + education_score

    score = round(
        (raw_score / available_weight) * 100,
        2
    ) if available_weight > 0 else 0

    # 6. Assessment coverage
    assessment_coverage = available_weight

    # 7. Suitability category
    if assessment_coverage < 100:
        if score >= 45:
            suitability = "Partially Suitable"
        else:
            suitability = "Unsuitable"

    elif score >= 90:
        suitability = "Suitable"

    elif score >= 45:
        suitability = "Partially Suitable"

    else:
        suitability = "Unsuitable"

    # 8. ML prediction
    candidate_skills_text = ", ".join(candidate_skills)
    required_skills_text = ", ".join(required_skills)

    combined_text = (
        resume + " " +
        candidate_skills_text + " " +
        job_description + " " +
        required_skills_text
    )

    ml_prediction = str(model.predict([combined_text])[0])

    # 9. Explanation
    explanation = (
        f"Matched {len(matched_skills)} out of "
        f"{len(required_skills)} identified required skills. "
        f"Experience: {experience_status}. "
        f"Education: {education_status}."
    )

    if assessment_coverage < 100:
        explanation += (
            " Some assessment information is unavailable. "
            "The score is calculated using available criteria only."
        )

    # 10. Return JSON-serializable result
    return {
        "score": score,
        "suitability": suitability,
        "assessment_coverage": assessment_coverage,
        "ml_prediction": ml_prediction,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "experience_status": experience_status,
        "education_status": education_status,
        "explanation": explanation
    }


# Test prediction
if __name__ == "__main__":

    sample_resume = """
    Candidate Profile
    Education: Bachelor's
    Experience: 2 years
    Skills: python, java, sql, git, react, html
    """

    sample_job = """
    Job Role: Software Developer
    Required Skills: python, java, sql, react, javascript
    Experience Required: 1 years
    Education Required: Bachelor's
    """

    result = predict(sample_resume, sample_job)

    import json
    print(json.dumps(result, indent=4))
