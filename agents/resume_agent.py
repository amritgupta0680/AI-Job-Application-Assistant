from tools.llm import invoke_llm

def resume_agent(state):

    prompt = f"""

    Extract skills from resume.

    Resume:

    {state['resume_text']}

    Return only comma separated skills.

    """

    result = invoke_llm(prompt)

    skills = [
        s.strip()
        for s in result.split(",")
    ]

    state["resume_skills"] = skills

    return state