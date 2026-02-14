import os

def load_resumes(resume_folder):
    resumes = {}
    for file in os.listdir(resume_folder):
        if file.endswith((".txt", ".pdf", ".docx")):
            with open(os.path.join(resume_folder, file), "r", encoding="utf-8", errors="ignore") as f:
                resumes[file] = f.read()
    return resumes
