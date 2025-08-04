from google.adk.agents import SequentialAgent

from .sub_agents.json_generator import json_generator
from .sub_agents.resolution_agent import resolution_agent
from .sub_agents.triage_agent import triage_agent

# --- Root Agent Definition ---


pipeline = SequentialAgent(
    name="pipeline",
    description="This agent orchestrates the triage, categorisation, and resolution of support tickets.",
    sub_agents=[
        triage_agent,
        resolution_agent,
        json_generator
    ],
)

root_agent = pipeline
