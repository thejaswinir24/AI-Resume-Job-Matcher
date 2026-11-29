# Error Analysis – AI Resume–Job Matcher

## 1. Test Cases

| Test Case | Scenario | Expected Behaviour |
|---|---|---|
| 1 | Candidate has all required skills and qualifications | Suitable |
| 2 | Candidate is missing one required skill | Score decreases |
| 3 | Candidate has no relevant skills | Unsuitable |
| 4 | Resume does not mention experience | Experience marked as insufficient information |
| 5 | Resume does not mention education | Education marked as insufficient information |

## 2. Observed Test Case

The application was tested using a Software Developer resume.

- Matched skills: Java, Python, React, SQL
- Missing skill: JavaScript
- Experience: Meets requirement
- Education: Meets requirement
- Suitability score: 88/100
- Rule-based result: Suitable
- Machine Learning result: Partially Suitable

## 3. Challenges and Limitations

1. Different skill names and abbreviations may not always be recognized.
2. Incorrect or incomplete PDF text extraction can affect predictions.
3. Missing information can reduce assessment coverage.
4. The synthetic dataset may not represent real recruitment decisions.
5. Machine Learning and rule-based predictions may produce different results.

## 4. Improvements

- Expand the skill database.
- Improve PDF text extraction.
- Collect real-world resume and job description datasets.
- Improve experience and education extraction.
- Regularly evaluate and retrain the model.

## 5. Conclusion

The system provides an automated initial assessment of candidate suitability. It should support, not replace, human recruitment decisions.
## Experimental Test Case Analysis

Five test cases were executed to evaluate the reliability of the AI Resume–Job Matcher.

| Test Case | Scenario | Score | Expected Result | Actual Result |
|---|---|---:|---|---|
| 1 | Strong candidate with all required skills | 100 | Suitable | Suitable |
| 2 | Candidate missing one required skill | 88 | Partially Suitable | Partially Suitable |
| 3 | Candidate with no relevant technical skills | 15 | Unsuitable | Unsuitable |
| 4 | Candidate with missing experience information | 100 | Partially Suitable | Partially Suitable |
| 5 | Candidate with missing education information | 100 | Partially Suitable | Partially Suitable |

### Observations

- The system successfully identified matched and missing skills.
- Strong candidates received higher suitability scores.
- Candidates lacking relevant skills received lower scores.
- Missing experience and education information were identified correctly.
- Assessment coverage helped indicate how much candidate information was available.

### Limitations

- The score is calculated using available assessment criteria when information is missing.
- The machine learning prediction may differ from the rule-based suitability result.
- The dataset is synthetic and requires validation using diverse real-world resume data.

### Conclusion

The five test cases demonstrate that the system can evaluate different candidate profiles and identify missing information. Further testing with real-world data is required to improve reliability and generalization.