import re


def extract_personal_info(text):
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    phone_match = re.search(r'\+?\d[\d\s\-]{8,15}', text)

    lines = text.split("\n")
    first_line = lines[0].strip() if lines else ""
    name_parts = first_line.split()

    return {
        "first_name": name_parts[0] if len(name_parts) > 0 else None,
        "last_name": name_parts[1] if len(name_parts) > 1 else None,
        "email": email_match.group(0) if email_match else None,
        "phone": phone_match.group(0) if phone_match else None
    }


def extract_skills(text):
    common_skills = [
        "python", "java", "c++", "sql", "machine learning",
        "deep learning", "docker", "kubernetes", "aws",
        "azure", "react", "angular", "node", "flask",
        "django", "postgresql", "mongodb"
    ]

    found_skills = []
    text_lower = text.lower()

    for skill in common_skills:
        if skill in text_lower:
            found_skills.append(skill)

    return {
        "technical": found_skills,
        "soft": [],
        "tools": [],
        "frameworks": [],
        "databases": [],
        "cloud_platforms": [],
        "operating_systems": [],
        "other": []
    }


def extract_education(text):
    education_patterns = [
        r"(Bachelor.*|B\.Tech.*|BSc.*|MSc.*|Master.*|MBA.*)"
    ]

    education_list = []

    for pattern in education_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        education_list.extend(matches)

    return education_list


def extract_experience(text):
    experience_patterns = [
        r"(\d+\+?\s+years? of experience)",
        r"(worked at .*?)(?:\.|\n)"
    ]

    experience_list = []

    for pattern in experience_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        experience_list.extend(matches)

    return experience_list


def extract_projects(text):
    project_pattern = r"(project:.*?)(?:\.|\n)"
    matches = re.findall(project_pattern, text, re.IGNORECASE)
    return matches


def extract_certifications(text):
    cert_pattern = r"(certified .*?)(?:\.|\n)"
    matches = re.findall(cert_pattern, text, re.IGNORECASE)
    return matches


def parse_resume(text):
    return {
        "personal_info": extract_personal_info(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "skills": extract_skills(text),
        "skill_metadata": [],
        "projects": extract_projects(text),
        "certifications": extract_certifications(text),
        "achievements": [],
        "preferences": {},
        "online_profiles": {}
    }
