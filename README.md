# AI Resume–Job Matcher

## 1. Project Overview

AI Resume–Job Matcher is a machine-learning-based application that evaluates how well a candidate's resume matches a given job description.

It analyzes skills, experience and educational qualifications to generate a suitability score and prediction.

## 2. Objectives

- Automate initial resume screening.
- Identify matching and missing skills.
- Evaluate experience and educational qualifications.
- Predict candidate suitability using Machine Learning.
- Provide understandable assessment results.

## 3. Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Matplotlib and Seaborn
- PyMuPDF
- Joblib

## 4. Machine Learning Models

Three classification models were trained and evaluated:

| Model | Accuracy |
|---|---:|
| Logistic Regression | 79.75% |
| Random Forest | 75.25% |
| Linear SVM | 86.75% |

**Selected Model:** Linear Support Vector Machine (SVM).

It achieved the highest accuracy among the three evaluated models.

## 5. Dataset

The project uses a synthetically generated dataset containing 2,000 resume and job-description records.

The dataset includes:
- Resume text
- Job description
- Job role
- Candidate skills
- Required skills
- Suitability label

The dataset was generated for experimentation and does not represent verified real-world recruitment decisions.

## 6. Features

- Upload resume in PDF format.
- Enter resume text manually.
- Enter job descriptions.
- Extract candidate and required skills.
- Identify matched and missing skills.
- Assess experience and education.
- Calculate suitability score.
- Generate ML-based predictions.
- Display assessment explanations.

## 7. Project Structure

```text
CampusPe_AI_ML_ResumeMatcher/
│
├── app.py
├── predict.py
├── train.py
├── generate_dataset.py
├── analysis.py
├── requirements.txt
│
├── data/
│   └── resume_job_dataset.csv
│
├── models/
│   ├── best_model.pkl
│   └── best_model_name.txt
│
├── reports/
│   ├── plots/
│   ├── findings.md
│   ├── model_comparison.csv
│   └── error_analysis.md
│
└── experiments/
    └── experiment_log.md
```

## 8. Installation

Clone or download the project.

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the dataset:

```bash
python generate_dataset.py
```

Perform data analysis:

```bash
python analysis.py
```

Train the models:

```bash
python train.py
```

Run the application:

```bash
streamlit run app.py
```

## 9. Prediction Output

The application provides:

- Suitability score (0–100).
- Suitable, Partially Suitable or Unsuitable classification.
- Matched skills.
- Missing skills.
- Experience assessment.
- Education assessment.
- Machine Learning prediction.
- Explanation of the assessment.

## 10. Limitations

- The dataset is synthetic.
- Skill extraction depends on a predefined skill database.
- PDF formatting may affect text extraction.
- Experience and education extraction use basic text patterns.
- Model predictions may differ from rule-based assessments.
- The system cannot fully understand every aspect of a candidate's abilities.

## 11. Ethical Considerations

The application is intended to support initial recruitment screening. It should not independently determine hiring decisions. Human review is necessary to reduce unfair or misleading assessments.

## 12. Conclusion

The AI Resume–Job Matcher demonstrates how Natural Language Processing, Machine Learning and rule-based assessment can be combined to evaluate resume and job-description compatibility.