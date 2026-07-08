import spacy
import language_tool_python

nlp = spacy.load("en_core_web_sm")
tool = language_tool_python.LanguageTool('en-US')

skills_database = [
    "python",
    "machine learning",
    "deep learning",
    "react",
    "javascript",
    "node.js",
    "mongodb",
    "sql",
    "fastapi",
    "data science",
    "tensorflow",
    "pandas",
    "numpy"
]

def extract_skills(resume_text):
    resume_text = resume_text.lower()
    found_skills = []

    for skill in skills_database:
        if skill in resume_text:
            found_skills.append(skill)

    return found_skills


def grammar_check(resume_text):
    matches = tool.check(resume_text)

    suggestions = []

    for match in matches[:10]:
        suggestions.append({
            "message": match.message,
            "incorrect_text": match.context
        })

    return suggestions

def match_job_role(skills_found):
    roles = {
        "AI/ML Engineer": ["python", "machine learning", "tensorflow", "numpy"],
        "Frontend Developer": ["react", "javascript"],
        "Backend Developer": ["node.js", "mongodb", "sql", "fastapi"],
        "Data Scientist": ["python", "pandas", "numpy", "data science"]
    }

    best_role = None
    highest_match = 0

    for role, required_skills in roles.items():
        match_count = len(set(skills_found) & set(required_skills))

        if match_count > highest_match:
            highest_match = match_count
            best_role = role

    if best_role is None:
        best_role = "No matching technical role found"

    return best_role