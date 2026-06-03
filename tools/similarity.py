from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# FIXED: lazy load - model is NOT loaded at import time
# Previously: model = SentenceTransformer('all-MiniLM-L6-v2')  <-- this crashed Streamlit on startup
_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def check_skills_match(resume_skills, jd_skills, threshold=0.7):
    """
    Compares resume skills against required job description skills using semantic similarity.
    Returns:
        matched_skills (list): Subset of jd_skills that are semantically close to resume_skills.
        missing_skills (list): Subset of jd_skills that do not match any resume_skills.
    """
    if not resume_skills or not jd_skills:
        return [], list(jd_skills)
    
    resume_skills = [s.strip() for s in resume_skills if s.strip()]
    jd_skills = [s.strip() for s in jd_skills if s.strip()]
    
    if not resume_skills or not jd_skills:
        return [], list(jd_skills)

    model = get_model()  # only loads when button is clicked, not at startup
    
    resume_embeddings = model.encode(resume_skills)
    jd_embeddings = model.encode(jd_skills)
    
    similarity_matrix = cosine_similarity(jd_embeddings, resume_embeddings)
    
    matched_skills = []
    missing_skills = []
    
    for i, jd_skill in enumerate(jd_skills):
        max_sim = np.max(similarity_matrix[i])
        if max_sim >= threshold:
            matched_skills.append(jd_skill)
        else:
            missing_skills.append(jd_skill)
            
    return matched_skills, missing_skills