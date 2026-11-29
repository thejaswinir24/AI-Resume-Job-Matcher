import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset
df = pd.read_csv("data/resume_job_dataset.csv")

# Create output folders
Path("reports").mkdir(exist_ok=True)
Path("reports/plots").mkdir(exist_ok=True)

print("=" * 50)
print("DATASET ANALYSIS")
print("=" * 50)

# 1. Dataset overview
print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Missing Values:")
print(df.isnull().sum())

print("\n3. Duplicate Records:")
print(df.duplicated().sum())

print("\n4. Suitability Distribution:")
print(df["label"].value_counts())

# Plot 1 - Class distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="label", order=["Suitable", "Partially Suitable", "Unsuitable"])
plt.title("Candidate Suitability Distribution")
plt.xlabel("Suitability")
plt.ylabel("Number of Profiles")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("reports/plots/label_distribution.png")
plt.close()

# 5. Skills analysis
skill_counts = {}

for skills in df["candidate_skills"].dropna():
    for skill in skills.split(","):
        skill = skill.strip().lower()
        skill_counts[skill] = skill_counts.get(skill, 0) + 1

skill_df = pd.DataFrame(
    skill_counts.items(), columns=["Skill", "Count"]
).sort_values("Count", ascending=False)

print("\n5. Top Candidate Skills:")
print(skill_df.head(10))

plt.figure(figsize=(10, 6))
sns.barplot(data=skill_df.head(10), x="Count", y="Skill")
plt.title("Top 10 Candidate Skills")
plt.tight_layout()
plt.savefig("reports/plots/top_skills.png")
plt.close()

# 6. Job role distribution
plt.figure(figsize=(10, 5))
sns.countplot(data=df, y="job_role", order=df["job_role"].value_counts().index)
plt.title("Distribution of Job Roles")
plt.xlabel("Number of Samples")
plt.tight_layout()
plt.savefig("reports/plots/job_roles.png")
plt.close()

# 7. Skill coverage
def calculate_coverage(row):
    candidate = set(s.strip().lower() for s in row["candidate_skills"].split(","))
    required = set(s.strip().lower() for s in row["required_skills"].split(","))
    return len(candidate & required) / max(len(required), 1)

df["skill_coverage"] = df.apply(calculate_coverage, axis=1)

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="label", y="skill_coverage")
plt.title("Skill Coverage by Suitability Label")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("reports/plots/skill_coverage.png")
plt.close()

# 8. Experience analysis
def extract_experience(text):
    import re
    match = re.search(r"Experience:\s*(\d+)", text)
    if match:
        return int(match.group(1))
    match = re.search(r"Experience:\s*(\d+)-(\d+)", text)
    if match:
        return int(match.group(1))
    return 0

df["experience_numeric"] = df["resume"].apply(extract_experience)

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="label", y="experience_numeric")
plt.title("Experience Distribution by Suitability")
plt.tight_layout()
plt.savefig("reports/plots/experience_distribution.png")
plt.close()

# 9. Correlation
correlation = df[["skill_coverage", "experience_numeric"]].corr()
print("\n6. Correlation:")
print(correlation)

plt.figure(figsize=(6, 4))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Feature Correlation")
plt.tight_layout()
plt.savefig("reports/plots/correlation.png")
plt.close()

# Save findings
findings = """
# Exploratory Data Analysis Findings

1. Suitability labels are not evenly distributed. This can affect model learning and evaluation.
2. Candidate skills vary across job categories, demonstrating the importance of role-specific evaluation.
3. Skill coverage is an informative signal of suitability, but it does not represent complete candidate ability.
4. Experience alone is not sufficient to determine suitability. Skills and job context must also be considered.
5. Similar skill profiles can have different suitability depending on job-specific requirements.
6. Synthetic dataset patterns are controlled by the generator, so statistical relationships may reflect generation rules rather than real hiring patterns.

Limitations:
- Dataset is synthetic.
- Resume text is simplified.
- Real-world resume formats and employment histories are not fully represented.
- Labels reflect generation rules and do not represent actual recruiter decisions.
"""

with open("reports/findings.md", "w", encoding="utf-8") as f:
    f.write(findings)

print("\nAnalysis completed!")
print("Charts saved in reports/plots/")
print("Findings saved in reports/findings.md")