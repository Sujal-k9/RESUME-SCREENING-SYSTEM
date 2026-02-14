from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def match_score(resume_embedding, job_embedding):
    resume_vec = np.array(resume_embedding).reshape(1, -1)
    job_vec = np.array(job_embedding).reshape(1, -1)

    score = cosine_similarity(resume_vec, job_vec)[0][0]
    return float(score)
