import os
from sqlalchemy import desc
from ai_engine.preprocessing.text_cleaner import clean_text
from ai_engine.preprocessing.text_extractor import extract_text
from ai_engine.preprocessing.resume_parser import parse_resume
from ai_engine.models.embedding_model import EmbeddingModel
from ai_engine.similarity.matcher import match_score
from ai_engine.backend.database.db import engine, SessionLocal
from ai_engine.backend.database.models import Base, Resume, JobDescription, MatchResult

# ✅ Create tables (safe to call multiple times)
Base.metadata.create_all(bind=engine)


# =====================================================
# 🚀 RUN PIPELINE (Hybrid Resume Storage)
# =====================================================
def run_pipeline(resume_path, job_text):
    db = SessionLocal()
    embedder = EmbeddingModel()

    try:
        file_name = os.path.basename(resume_path)

        # -------------------------
        # ✅ Prevent duplicate resume insertion
        # -------------------------
        existing = db.query(Resume).filter_by(file_name=file_name).first()
        if existing:
            print(f"{file_name} already processed. Skipping.")
            return

        # -------------------------
        # STEP 1: Extract Resume Text
        # -------------------------
        raw_text = extract_text(resume_path)
        cleaned_text = clean_text(raw_text)

        # -------------------------
        # STEP 2: Generate Resume Embedding
        # -------------------------
        resume_embedding = embedder.get_embedding(cleaned_text)


        # -------------------------
        # STEP 3: Parse Resume (Structured Extraction)
        # -------------------------
        parsed_data = parse_resume(cleaned_text)
        # -------------------------
        # STEP 4: Store Resume (Hybrid Model)
        # -------------------------
        resume_record = Resume(
            file_name=file_name,
            extracted_text=cleaned_text,
            embedding=resume_embedding,

            # 🔥 Hybrid JSONB fields
            personal_info=parsed_data["personal_info"],
            education=parsed_data["education"],
            experience=parsed_data["experience"],
            skills=parsed_data["skills"],
            skill_metadata=parsed_data["skill_metadata"],
            projects=parsed_data["projects"],
            certifications=parsed_data["certifications"],
            achievements=parsed_data["achievements"],
            preferences=parsed_data["preferences"],
            online_profiles=parsed_data["online_profiles"],
        )

        db.add(resume_record)
        db.commit()
        db.refresh(resume_record)

        # -------------------------
        # STEP 5: Get or Create Job Description
        # -------------------------
        job_record = db.query(JobDescription).filter_by(title="Job Role").first()

        if not job_record:
            job_embedding = embedder.get_embedding(job_text)

            job_record = JobDescription(
                title="Job Role",
                description=job_text,
                embedding=job_embedding
            )

            db.add(job_record)
            db.commit()
            db.refresh(job_record)

        # -------------------------
        # STEP 6: Calculate Match Score
        # -------------------------
        score = match_score(resume_embedding, job_record.embedding)

        match_record = MatchResult(
            resume_id=resume_record.id,
            job_id=job_record.id,
            score=score
        )

        db.add(match_record)
        db.commit()

        print(f"{file_name} Match Score: {score}")

    except Exception as e:
        print("Error in pipeline:", str(e))

    finally:
        db.close()


# =====================================================
# 🏆 GET RANKED RESULTS
# =====================================================
def get_ranked_results():
    db = SessionLocal()

    try:
        results = (
            db.query(Resume.file_name, MatchResult.score)
            .join(MatchResult, Resume.id == MatchResult.resume_id)
            .order_by(desc(MatchResult.score))
            .all()
        )

        return results

    finally:
        db.close()
