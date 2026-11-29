from predict import predict
import json

job_description = """
We are hiring a Python Full Stack Developer.

Required skills: Python, JavaScript, React, SQL, Git.

Experience: 2 years.

Education: Bachelor's degree.
"""

test_cases = [
    {
        "name": "Test 1 - Strong Candidate",
        "resume": """
        Bachelor's degree in Computer Science.
        3 years of experience as a Full Stack Developer.
        Skills: Python, JavaScript, React, SQL, Git.
        Developed web applications and REST APIs.
        """
    },
    {
        "name": "Test 2 - Partially Matching Candidate",
        "resume": """
        Bachelor's degree in Computer Science.
        2 years of experience.
        Skills: Python, React, SQL, Git.
        Developed web applications.
        """
    },
    {
        "name": "Test 3 - Weak Candidate",
        "resume": """
        Bachelor's degree in Mechanical Engineering.
        Fresher.
        Skills: AutoCAD, Excel.
        Interested in software development.
        """
    },
    {
        "name": "Test 4 - Missing Experience",
        "resume": """
        Bachelor's degree in Computer Science.
        Skills: Python, JavaScript, React, SQL, Git.
        Completed a full-stack development project.
        """
    },
    {
        "name": "Test 5 - Missing Education",
        "resume": """
        3 years of experience as a developer.
        Skills: Python, JavaScript, React, SQL, Git.
        Developed web applications and REST APIs.
        """
    }
]

for case in test_cases:
    print("\n" + "=" * 55)
    print(case["name"])
    print("=" * 55)

    result = predict(case["resume"], job_description)

    print(json.dumps(result, indent=4))