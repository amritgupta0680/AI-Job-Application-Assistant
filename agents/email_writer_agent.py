from tools.llm import invoke_llm

def email_writer_agent(state):

    prompt = f"""
    Write a highly professional and tailored job application email body based on the match details below.

    Resume Skills:
    {state['resume_skills']}

    Job Skills:
    {state['jd_skills']}

    Match Score:
    {state['match_score']}%

    CRITICAL INSTRUCTIONS:
    - Do NOT include any conversational preamble, notes, greetings to the user (e.g. "Here is your email..."), or sign-offs to the user.
    - Do NOT include any Subject line (e.g. "Subject: ...") because the subject is handled separately in the UI. Start directly with the email greeting (e.g., "Dear Hiring Manager,").
    - Do NOT include any markdown code block formatting (such as ```) or lists of changes.
    - Output ONLY the plain text email body itself.
    """

    state["generated_email"] = invoke_llm(
        prompt
    )

    return state