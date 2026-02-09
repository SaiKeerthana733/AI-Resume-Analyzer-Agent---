import streamlit as st
from resume_parser import extract_text_from_pdf, extract_skills, ats_score
from agents import resume_analysis_agent, interview_prep_agent

# Dictionary of skills per role (basic demo)
role_skills = {
    "java developer": ["java", "spring", "sql", "docker", "microservices"],
    "data analyst": ["python", "sql", "excel", "tableau", "statistics"],
    "ml engineer": ["python", "tensorflow", "pandas", "scikit-learn", "deep learning"],
    "frontend developer": ["javascript", "react", "html", "css", "typescript"],
    "backend developer": ["python", "django", "flask", "sql", "api development"]
}

st.sidebar.title("ATS Resume Analyzer")
job_role = st.sidebar.text_input("Target Job Role")
uploaded_file = st.sidebar.file_uploader("Upload Resume (PDF)", type="pdf")

st.title("AI Resume Analyzer & Interview Prep Agent")

if uploaded_file and job_role:
    # Extract resume text
    resume_text = extract_text_from_pdf(uploaded_file)

    # Get skills for the chosen role
    jd_skills = role_skills.get(job_role.lower(), [])
    if not jd_skills:
        st.warning("No predefined skills for this role. Try Java Developer, Data Analyst, ML Engineer, etc.")
    else:
        # Extract skills from resume
        resume_skills = extract_skills(resume_text, jd_skills)
        score = ats_score(resume_skills, jd_skills)

        # Display ATS results
        st.metric("ATS Match Score", f"{score}%")

        st.write("Matched Skills:")
        st.markdown(", ".join(resume_skills) if resume_skills else "None")

        st.write("Missing Skills:")
        missing = list(set(jd_skills) - set(resume_skills))
        st.markdown(", ".join(missing) if missing else "None")

        # Resume analysis (LLM)
        st.subheader("Resume Analysis")
        st.write(resume_analysis_agent(resume_text, job_role))

        # Interview prep (LLM)
        st.subheader("Interview Prep")
        st.write(interview_prep_agent(job_role))