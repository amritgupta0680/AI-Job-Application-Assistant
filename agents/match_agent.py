from tools.similarity import check_skills_match

def match_agent(state):
    """
    Agent that matches the extracted resume skills with the required job description skills.
    """
    resume_skills = state.get("resume_skills", [])
    jd_skills = state.get("jd_skills", [])
    
    matched, missing = check_skills_match(resume_skills, jd_skills)
    
    state["matched_skills"] = matched
    state["missing_skills"] = missing
    
    return state