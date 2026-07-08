def calculate_ats_score(resume_text):
    required_skills = [
        "python",
        "machine learning",
        "react",
        "sql",
        "mongodb",
        "fastapi",
        "javascript",
        "node.js"
    ]

    resume_text = resume_text.lower()

    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill in resume_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    score = (len(matched_skills) / len(required_skills)) * 100

    return {
        "ats_score": round(score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }