from google.adk.sessions import InMemorySessionService


# --- Session Service Builder for In-Memory Sessions ---
def session_service_builder():
    return InMemorySessionService()


session_service = session_service_builder
