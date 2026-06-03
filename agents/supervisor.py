from langgraph.graph import (
    StateGraph,
    END
)

from agents.state import AgentState

from agents.resume_agent import resume_agent
from agents.jd_agent import jd_agent
from agents.match_agent import match_agent
from agents.score_agent import score_agent
from agents.email_writer_agent import email_writer_agent
from agents.reviewer_agent import reviewer_agent

builder = StateGraph(
    AgentState
)

builder.add_node(
    "resume_agent",
    resume_agent
)

builder.add_node(
    "jd_agent",
    jd_agent
)

builder.add_node(
    "match_agent",
    match_agent
)

builder.add_node(
    "score_agent",
    score_agent
)

builder.add_node(
    "email_writer_agent",
    email_writer_agent
)

builder.add_node(
    "reviewer_agent",
    reviewer_agent
)

builder.set_entry_point(
    "resume_agent"
)

builder.add_edge(
    "resume_agent",
    "jd_agent"
)

builder.add_edge(
    "jd_agent",
    "match_agent"
)

builder.add_edge(
    "match_agent",
    "score_agent"
)

builder.add_edge(
    "score_agent",
    "email_writer_agent"
)

builder.add_edge(
    "email_writer_agent",
    "reviewer_agent"
)

builder.add_edge(
    "reviewer_agent",
    END
)

graph = builder.compile()