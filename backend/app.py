from fastapi import FastAPI, UploadFile, File
from parser import extract_text
from ats import calculate_ats_score
from analyzer import extract_skills, grammar_check, match_job_role
from fastapi.middleware.cors import CORSMiddleware
from db import collection

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Resume Analyzer API Running"}


@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    content = await file.read()
    text = extract_text(content)

    ats_result = calculate_ats_score(text)
    skills_found = extract_skills(text)
    grammar_suggestions = grammar_check(text)
    job_role = match_job_role(skills_found)

    analysis_data = {
        "resume_text": text,
        "skills_found": skills_found,
        "ats_analysis": ats_result,
        "grammar_suggestions": grammar_suggestions,
        "best_matching_role": job_role
    }

    # Save into MongoDB
    collection.insert_one(analysis_data)
    analysis_data.pop("_id", None)

    return analysis_data


@app.get("/history")
def get_history():
    data = list(collection.find({}, {"_id": 0}))
    return data