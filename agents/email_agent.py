from tools.email_tool import send_email


def email_agent(state):

    send_email(

        state["recruiter_email"],

        state["email_subject"],

        state["generated_email"]

    )

    return state