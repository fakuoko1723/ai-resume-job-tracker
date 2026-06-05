from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


COMMON_SKILLS = [
    "python",
    "java",
    "javascript",
    "html",
    "css",
    "sql",
    "mongodb",
    "react",
    "node.js",
    "express",
    "git",
    "github",
    "machine learning",
    "data analysis",
    "pandas",
    "numpy",
    "scikit-learn",
    "streamlit",
    "api",
    "flask",
    "django",
    "linux",
    "aws",
    "azure",
    "docker",
    "excel",
    "communication",
    "teamwork",
    "problem solving"
]


def calculate_match_score(resume_text, job_description):
    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]

    score = round(similarity * 100, 2)

    return score


def find_skills(text):
    text = text.lower()
    found_skills = []

    for skill in COMMON_SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_text, job_description):
    resume_skills = find_skills(resume_text)
    job_skills = find_skills(job_description)

    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return matched_skills, missing_skills