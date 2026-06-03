from typing import TypedDict

class AgentState(TypedDict):

    resume_text: str

    job_description: str

    recruiter_email: str

    email_subject: str

    resume_skills: list

    jd_skills: list

    matched_skills: list

    missing_skills: list

    match_score: float

    generated_email: str