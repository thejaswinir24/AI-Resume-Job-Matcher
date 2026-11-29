import streamlit as st
import fitz
from predict import predict

st.set_page_config(
    page_title="AI Resume Job Matcher",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Resume–Job Matcher")
st.write(
    "Analyze your resume against a job description "
    "using Machine Learning."
)

st.divider()

# Resume input
st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload resume in PDF format",
    type=["pdf"]
)

resume_text = ""

if uploaded_file:
    pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    for page in pdf:
        resume_text += page.get_text()

    st.success("Resume uploaded successfully!")

st.subheader("Or Enter Resume Text")

manual_resume = st.text_area(
    "Paste your resume details here",
    height=200,
    placeholder="Enter education, experience and skills..."
)

if manual_resume.strip():
    resume_text = manual_resume

# Job description
st.subheader("💼 Job Description")

job_description = st.text_area(
    "Paste the complete job description",
    height=200,
    placeholder="Enter job role, required skills, experience and qualification..."
)

st.divider()

# Analyze button
if st.button("🚀 Analyze Resume", use_container_width=True):

    if not resume_text.strip():
        st.warning("Please upload a resume or enter resume text.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        with st.spinner("Analyzing resume..."):

            result = predict(
                resume_text,
                job_description
            )

        st.success("Resume analysis completed!")

        st.divider()

        # Score
        st.subheader("📊 Suitability Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Suitability Score",
                f"{result['score']}/100"
            )

        with col2:
            st.metric(
                "Suitability",
                result["suitability"]
            )

        st.progress(
            min(max(result["score"] / 100, 0.0), 1.0)
        )

        # Skills
        st.subheader("🛠️ Skills Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### ✅ Matched Skills")

            if result["matched_skills"]:
                for skill in result["matched_skills"]:
                    st.write(f"✔️ {skill}")
            else:
                st.write("No matched skills found.")

        with col2:
            st.markdown("### ❌ Missing Skills")

            if result["missing_skills"]:
                for skill in result["missing_skills"]:
                    st.write(f"• {skill}")
            else:
                st.write("No missing skills found.")

        st.divider()

        # Qualification assessment
        st.subheader("🎓 Qualification Assessment")

        st.write(
            "**Experience:**",
            result["experience_status"]
        )

        st.write(
            "**Education:**",
            result["education_status"]
        )

        # ML prediction
        st.subheader("🤖 Machine Learning Prediction")

        st.info(
            f"Linear SVM Prediction: {result['ml_prediction']}"
        )

        # Explanation
        st.subheader("📝 Explanation")

        st.write(result["explanation"])

        st.caption(
            "This tool provides an automated assessment "
            "and should support, not replace, human recruitment decisions."
        )