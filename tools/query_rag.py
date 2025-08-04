import os

from dotenv import load_dotenv
from google.adk.tools.retrieval import VertexAiRagRetrieval


load_dotenv()
retrieve_knowledge_base = VertexAiRagRetrieval(
    name="retrieve_knowledge_base",
    description="""The retrieve_knowledge tool allows you to search and retrieve relevant information from our internal knowledge base. This knowledge base contains two main types of documents:

    Customer-facing FAQs: These are direct answers to common customer questions, designed to be understood and used directly by end-users.
    Internal Support Guides: These are documents providing our support agents with step-by-step instructions, troubleshooting methods, or process flows for handling specific customer issues. You will need to adapt and rephrase this internal guidance into clear, user-friendly language suitable for direct communication to the customer.
    
    When using this tool, prioritize retrieving information that directly addresses the user's explicit question or problem. The goal is to find content that enables you to formulate a complete and confident answer for the user.""",
    rag_corpora=[
        os.environ["KNOWLEDGE_BASE_RAG_CORPUS"]
    ],
    similarity_top_k=5,
    vector_distance_threshold=0.45,
)

retrieve_categories = VertexAiRagRetrieval(
    name="retrieve_categories",
    description="""Retrieves the most relevant support categorization based on a user's natural language query.

This tool performs a semantic search across a knowledge base of structured JSON objects. Each object represents a single, complete, and valid support classification with the following schema:
type: A high-level category (e.g., 'Membership Advice', 'Vetting').
subtype: A more specific sub-category within a type.
category: The most granular classification level.
description: A detailed explanation of the category, which is used for the semantic search.

Given a query, the tool returns one or more complete JSON objects that represent the most relevant ground-truth classifications for the user's support request. Your primary goal is to use the returned object(s) to determine the correct classification.""",
    rag_corpora=[
        os.environ["CATEGORIES_RAG_CORPUS"]
    ],
    similarity_top_k=4,
    vector_distance_threshold=0.55,
)
