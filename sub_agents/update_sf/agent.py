from google.adk.agents import LlmAgent
from google.genai import types

from SRC.tools.sf_api import update_salesforce_case
from SRC.agent_prompts import UPDATE_SF_INSTRUCTIONS

GCP_MODEL = "gemini-2.0-flash-001"

update_sf = LlmAgent(
    name="update_sf",
    model=GCP_MODEL,
    description="Has the ability to process the session state and update the Salesforce ticket with the appropriate tier based on the triage and tier 1 results.",
    instruction=UPDATE_SF_INSTRUCTIONS,
    tools=[update_salesforce_case],
    output_key="api_response",
    generate_content_config=types.GenerateContentConfig(temperature=0.1, top_p=0.95),
)
