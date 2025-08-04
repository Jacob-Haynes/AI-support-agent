from google.adk.agents import LlmAgent
from google.genai import types

from SRC.tools.query_rag import retrieve_categories
from SRC.agent_prompts import CATEGORISER_AGENT_INSTRUCTIONS

GCP_MODEL = "gemini-2.0-flash-001"

categorisation_agent = LlmAgent(
    name="categorisation_agent",
    model=GCP_MODEL,
    description="Categorise the type, subtype, and category of the user query based on retrieved categories.",
    instruction=CATEGORISER_AGENT_INSTRUCTIONS,
    tools=[retrieve_categories],
    output_key="category_data",
    generate_content_config=types.GenerateContentConfig(temperature=0.2, top_p=0.95),
)
