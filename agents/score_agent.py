def score_agent(state):

    total = len(
        state["jd_skills"]
    )

    matched = len(
        state["matched_skills"]
    )

    score = (
        matched / total
    ) * 100 if total else 0

    state["match_score"] = round(
        score,
        2
    )

    return state