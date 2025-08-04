from google.adk.agents import LlmAgent
from google.genai import types

from SRC.agent_prompts import get_triage_agent_instructions

GCP_MODEL = "gemini-2.0-flash-001"

triage_agent = LlmAgent(
    name="triage_agent",
    model=GCP_MODEL,
    description="A triage agent for assessing if a case is high-priority to be escalated.",
    instruction=get_triage_agent_instructions(),
    output_key="triage_data",
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
)
