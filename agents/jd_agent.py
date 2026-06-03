from tools.llm import invoke_llm

def jd_agent(state):

    prompt = f"""

    Extract required skills.

    Job Description:

    {state['job_description']}

    Return only comma separated skills.

    """

    result = invoke_llm(prompt)

    skills = [
        s.strip()
        for s in result.split(",")
    ]

    state["jd_skills"] = skills

    return state