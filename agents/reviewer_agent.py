from tools.llm import invoke_llm

def reviewer_agent(state):

    prompt = f"""
    Improve the grammar, flow, and professionalism of the following job application email body.

    Email Body to Improve:
    {state['generated_email']}

    CRITICAL INSTRUCTIONS:
    You must format your entire response using the XML tags below. Do not include any other text outside these tags.

    <email_body>
    [Insert the improved email body here. Start directly with the greeting, e.g. "Dear Hiring Manager,", and end with the sign-off, e.g. "Best regards, [Your Name]"]
    </email_body>

    <change_notes>
    [Insert bullet points explaining the improvements and changes made to improve the vocabulary, grammar, and style here]
    </change_notes>
    """

    state["generated_email"] = invoke_llm(
        prompt
    )

    return state