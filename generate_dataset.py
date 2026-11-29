import pandas as pd
import random
from pathlib import Path

random.seed(42)

SKILLS = {
    "Software Developer": [
        "python", "java", "c++", "javascript", "react",
        "sql", "git", "spring boot", "html", "css"
    ],
    "Data Analyst": [
        "python", "sql", "excel", "power bi", "tableau",
        "statistics", "pandas", "numpy", "data visualization"
    ],
    "Machine Learning Engineer": [
        "python", "machine learning", "deep learning", "pandas",
        "numpy", "scikit-learn", "tensorflow", "sql", "statistics"
    ],
    "Web Developer": [
        "html", "css", "javascript", "react", "node.js",
        "mongodb", "sql", "git", "rest api"
    ],
    "Java Developer": [
        "java", "spring boot", "sql", "hibernate",
        "rest api", "git", "oop", "maven"
    ]
}

EXPERIENCE_LEVELS = ["Fresher", "1-2 years", "3-5 years", "6+ years"]
EDUCATION_LEVELS = ["Diploma", "Bachelor's", "Master's"]

def generate_pair():
    job_role = random.choice(list(SKILLS.keys()))
    required_skills = random.sample(SKILLS[job_role], random.randint(4, 7))

    match_type = random.choices(
        ["good", "partial", "poor"],
        weights=[0.4, 0.35, 0.25]
    )[0]

    if match_type == "good":
        candidate_skills = required_skills.copy()
        candidate_skills += random.sample(
            SKILLS[job_role],
            min(2, len(SKILLS[job_role]))
        )
        label = "Suitable"

    elif match_type == "partial":
        candidate_skills = random.sample(
            required_skills,
            max(1, len(required_skills) // 2)
        )
        candidate_skills += random.sample(
            SKILLS[job_role],
            min(2, len(SKILLS[job_role]))
        )
        label = "Partially Suitable"

    else:
        unrelated_role = random.choice(
            [r for r in SKILLS.keys() if r != job_role]
        )
        candidate_skills = random.sample(
            SKILLS[unrelated_role],
            min(5, len(SKILLS[unrelated_role]))
        )
        label = "Unsuitable"

    random.shuffle(candidate_skills)

    resume = f"""
    Candidate Profile
    Education: {random.choice(EDUCATION_LEVELS)}
    Experience: {random.choice(EXPERIENCE_LEVELS)}
    Skills: {', '.join(set(candidate_skills))}
    """

    job_description = f"""
    Job Role: {job_role}
    Required Skills: {', '.join(required_skills)}
    Experience Required: {random.choice([0, 1, 2, 3])} years
    Education Required: Bachelor's
    Responsibilities: Develop, analyze, maintain and improve business solutions.
    """

    return {
        "resume": resume.strip(),
        "job_description": job_description.strip(),
        "job_role": job_role,
        "candidate_skills": ", ".join(set(candidate_skills)),
        "required_skills": ", ".join(required_skills),
        "label": label
    }

def main():
    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    dataset = pd.DataFrame([generate_pair() for _ in range(2000)])

    output_file = output_dir / "resume_job_dataset.csv"
    dataset.to_csv(output_file, index=False)

    print("Dataset generated successfully!")
    print(f"Total records: {len(dataset)}")
    print(f"Saved to: {output_file}")
    print("\nLabel Distribution:")
    print(dataset["label"].value_counts())

if __name__ == "__main__":
    main()