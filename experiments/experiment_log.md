# Experiment Log – AI Resume–Job Matcher

## Experiment 1: Dataset Generation
- Generated 2,000 synthetic resume and job-description records.
- Created three suitability categories.
- Saved the dataset as `resume_job_dataset.csv`.

## Experiment 2: Exploratory Data Analysis
- Analyzed candidate skills and job requirements.
- Studied skill distributions and correlations.
- Generated visualizations using Matplotlib and Seaborn.

## Experiment 3: Model Training

Evaluated three machine learning algorithms.

| Model | Accuracy |
|---|---:|
| Logistic Regression | 79.75% |
| Random Forest | 75.25% |
| Linear SVM | 86.75% |

Linear SVM was selected as the best-performing model.

## Experiment 4: Prediction Development
- Implemented skill extraction.
- Added experience and education assessment.
- Developed a suitability scoring mechanism.
- Integrated machine learning predictions.

## Experiment 5: Application Development
- Developed the Streamlit user interface.
- Added PDF upload and manual resume input.
- Displayed suitability score and assessment details.

## Experiment 6: Testing
- Tested resume and job-description matching.
- Verified matched and missing skills.
- Checked experience and education assessment.
- Observed differences between ML and rule-based predictions.

## Final Outcome
Successfully developed a working AI Resume–Job Matcher prototype.