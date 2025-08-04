from typing import Optional

from google.adk.agents import LlmAgent
from google.genai import types
from pydantic import BaseModel, Field

from SRC.agent_prompts import JSON_CALLER_INSTRUCTIONS

GCP_MODEL = "gemini-2.0-flash-001"


class ResolutionOutput(BaseModel):
    """
    Defines the structured output for the resolution_agent.
    It specifies the final determined tier and includes the answer if the tier is 1.
    """
    CaseId: str = Field(description="The CaseId from the original query.")
    CaseTierCategorisation__c: int = Field(
        description="The final support tier decision (1, 2, or 3)."
    )
    CaseTierType__c: str = Field(description="The type of the support request")
    CaseTierSubtype__c: str = Field(description="The subtype of the support request")
    CaseTierSubtypeCategory__c: str = Field(
        description="The category of the support request"
    )
    CaseTierResponse__c: Optional[str] = Field(
        default=None,
        description="The answer to the support request. Should only be present if tier is 1.",
    )

json_generator = LlmAgent(
    name="json_generator",
    model=GCP_MODEL,
    description="Analyzes resolution data and structures it as the final json output.",
    instruction=JSON_CALLER_INSTRUCTIONS,
    output_key="final_json",
    output_schema=ResolutionOutput,
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
)
