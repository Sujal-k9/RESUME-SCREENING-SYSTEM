import os
from fastapi import FastAPI
from ai_engine.backend.database.db import engine
from ai_engine.backend.database.models import Base
from ai_engine.ai_pipeline import run_pipeline, get_ranked_results

app = FastAPI()

# ✅ Create Tables
Base.metadata.create_all(bind=engine)

# ===============================
# 🚀 Auto Resume Processing
# ===============================
@app.on_event("startup")
def auto_process_resumes():

    folder_path = "resumes"
    job_text = "Looking for Python developer with AI and Docker experience"

    if not os.path.exists(folder_path):
        print("Resumes folder not found.")
        return

    for file in os.listdir(folder_path):
        if file.endswith((".pdf", ".docx", ".txt", ".png", ".jpg", ".jpeg")):
            file_path = os.path.join(folder_path, file)
            print(f"Processing {file}...")
            run_pipeline(file_path, job_text)


@app.get("/")
def root():
    return {"status": "Hybrid Resume AI System Running"}


# ===============================
# 🏆 Show Ranked Results
# ===============================
@app.get("/rankings")
def show_rankings():
    results = get_ranked_results()

    return [
        {
            "file_name": r[0],
            "score": f"{round(float(r[1]) * 100, 2)}%"
        }
        for r in results
    ]
