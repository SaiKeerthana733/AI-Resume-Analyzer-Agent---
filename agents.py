import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Predefined demo outputs for different roles
demo_analysis = {
    "data analyst": """
    Resume Analysis (Demo Mode):
    - Strengths: Strong foundation in Python, SQL, and Excel for data handling.
    - Weaknesses: Limited exposure to Tableau and advanced statistics.
    - Suggestions: Add projects highlighting data visualization and statistical modeling.
    """,
    "frontend developer": """
    Resume Analysis (Demo Mode):
    - Strengths: Solid knowledge of HTML, CSS, and JavaScript.
    - Weaknesses: Missing experience with React and TypeScript.
    - Suggestions: Build portfolio projects using modern frontend frameworks.
    """,
    "java developer": """
    Resume Analysis (Demo Mode):
    - Strengths: Good understanding of Java and SQL.
    - Weaknesses: No mention of Spring Boot or Microservices.
    - Suggestions: Gain hands-on experience with Docker and microservice architecture.
    """,
    "backend developer": """
    Resume Analysis (Demo Mode):
    - Strengths: Experience with Python and SQL for backend systems.
    - Weaknesses: Limited exposure to Django/Flask and API development.
    - Suggestions: Build REST API projects and explore deployment with Docker.
    """,
    "ml engineer": """
    Resume Analysis (Demo Mode):
    - Strengths: Knowledge of Python, Pandas, and machine learning basics.
    - Weaknesses: Missing experience with TensorFlow, deep learning, and model deployment.
    - Suggestions: Add projects involving neural networks and production ML pipelines.
    """
}

demo_interview = {
    "data analyst": """
    Interview Prep (Demo Mode):
    Technical Questions:
    1. How would you clean a messy dataset in Python?
    2. What SQL query would you use to find duplicate records?
    3. How do you handle missing values in data analysis?

    HR Questions:
    1. Tell me about a time you solved a problem with data.
    2. How do you prioritize tasks when deadlines are tight?
    """,
    "frontend developer": """
    Interview Prep (Demo Mode):
    Technical Questions:
    1. Explain the difference between Flexbox and CSS Grid.
    2. How would you optimize a React app for performance?
    3. What are the advantages of using TypeScript in frontend development?

    HR Questions:
    1. Describe a time you worked on a team project with tight deadlines.
    2. How do you stay updated with new frontend technologies?
    """,
    "java developer": """
    Interview Prep (Demo Mode):
    Technical Questions:
    1. Explain the difference between HashMap and Hashtable.
    2. How would you design a REST API using Spring Boot?
    3. What is the role of Docker in Java application deployment?

    HR Questions:
    1. Tell me about a time you debugged a complex issue in production.
    2. How do you handle conflicts in a development team?
    """,
    "backend developer": """
    Interview Prep (Demo Mode):
    Technical Questions:
    1. How would you design a REST API in Flask or Django?
    2. Explain how you would optimize database queries.
    3. What is the role of Docker in backend deployment?

    HR Questions:
    1. Tell me about a time you worked on backend scalability.
    2. How do you collaborate with frontend teams effectively?
    """,
    "ml engineer": """
    Interview Prep (Demo Mode):
    Technical Questions:
    1. Explain the difference between supervised and unsupervised learning.
    2. How would you deploy a machine learning model into production?
    3. What are common challenges in training deep learning models?

    HR Questions:
    1. Tell me about a time you solved a problem using ML.
    2. How do you keep up with new ML frameworks and tools?
    """
}

def resume_analysis_agent(resume_text, job_role):
    try:
        prompt = f"Analyze this resume for a {job_role} role..."
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception:
        # Role-specific demo output
        return demo_analysis.get(job_role.lower(), "⚠️ AI analysis unavailable.")

def interview_prep_agent(job_role):
    try:
        prompt = f"Generate interview questions for a {job_role} role..."
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception:
        # Role-specific demo output
        return demo_interview.get(job_role.lower(), "⚠️ Interview prep unavailable.")