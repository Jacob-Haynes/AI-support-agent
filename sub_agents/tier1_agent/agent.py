from google.adk.agents import LlmAgent
from google.genai import types

from SRC.tools.query_rag import retrieve_knowledge_base
from SRC.agent_prompts import TIER1_AGENT_INSTRUCTIONS

GCP_MODEL = "gemini-2.0-flash-001"

tier1_agent = LlmAgent(
    name="tier1_agent",
    model=GCP_MODEL,
    description="Queries the knowledge base for tier 1 support based on the triage decision.",
    instruction=TIER1_AGENT_INSTRUCTIONS,
    tools=[retrieve_knowledge_base],
    output_key="tier1_result",
    generate_content_config=types.GenerateContentConfig(temperature=0.3, top_p=0.95),
)
