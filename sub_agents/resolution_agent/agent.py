from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from google.genai import types

from SRC.sub_agents.categorisation_agent import categorisation_agent
from SRC.sub_agents.tier1_agent import tier1_agent
from SRC.agent_prompts import RESOLUTION_AGENT_INSTRUCTIONS

GCP_MODEL = "gemini-2.0-flash-001"

resolution_agent = LlmAgent(
    name="resolution_agent",
    model=GCP_MODEL,
    description="Interprets the Tier 1 knowledge base results to assign the final support tier (Tier 1 or Tier 2), or confirms Tier 3.",
    instruction=RESOLUTION_AGENT_INSTRUCTIONS,
    tools=[AgentTool(agent=tier1_agent), AgentTool(agent=categorisation_agent)],
    output_key="resolution_data",
    generate_content_config=types.GenerateContentConfig(temperature=0.3, top_p=0.95),
)
