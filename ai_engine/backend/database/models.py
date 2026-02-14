from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import JSONB, ARRAY
from ai_engine.backend.database.db import Base


# ==========================
# 🟢 Resume (Hybrid Model)
# ==========================
class Resume(Base):
    __tablename__ = "resumes"

    # 🔹 Structured Fields
    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String, nullable=False, index=True)
    extracted_text = Column(Text, nullable=False)

    resume_language = Column(String)
    resume_source = Column(String)
    resume_version = Column(String)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # 🔹 Embedding Vector (Better than JSON)
    embedding = Column(ARRAY(Float))

    # 🔹 Hybrid JSONB Sections
    personal_info = Column(JSONB)
    education = Column(JSONB)
    experience = Column(JSONB)
    skills = Column(JSONB)
    skill_metadata = Column(JSONB)
    projects = Column(JSONB)
    certifications = Column(JSONB)
    achievements = Column(JSONB)
    preferences = Column(JSONB)
    online_profiles = Column(JSONB)


# ==========================
# 🟢 Job Description
# ==========================
class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(Text, nullable=False)

    embedding = Column(ARRAY(Float))
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# ==========================
# 🟢 Match Results
# ==========================
class MatchResult(Base):
    __tablename__ = "match_results"

    id = Column(Integer, primary_key=True, index=True)
    resume_id = Column(Integer, index=True)
    job_id = Column(Integer, index=True)
    score = Column(Float)
