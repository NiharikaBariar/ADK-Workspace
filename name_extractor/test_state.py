"""
Test script to see state access 
directly.
Run with: python test_state.py
"""

from pathlib import Path

from dotenv import load_dotenv

from agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

_APP_DIR = Path(__file__).resolve().parent
load_dotenv(_APP_DIR / ".env")

# Setup session and runner
session_service = InMemorySessionService()
session = session_service.create_session_sync(
    app_name="name_extractor_app",
    user_id="test_user",
    session_id="test_session",
)


def _refresh_session():
    return session_service.get_session_sync(
        app_name="name_extractor_app",
        user_id="test_user",
        session_id="test_session",
    )


runner = Runner(
    agent=root_agent,
    app_name="name_extractor_app",
    session_service=session_service,
)

# Test: extract name
user_message = Content(parts=[Part(text="Hi, my name is Nihu")])

print("===Running Agent===")
result = runner.run(
    user_id="test_user",
    session_id="test_session",
    new_message=user_message,
)

# show final response
for event in result:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: {event.content.parts[0].text}")

session = _refresh_session()

# Access state programmatically
print(f"\n===State after Execution===")
print(f"Full state : {session.state}")
print(f"Extracted name: {session.state.get('user_name')}")

# Your code can now make decisions based on the state
if session.state.get("user_name"):
    print("Name extracted successfully and stored in state")
else:
    print("Name extraction failed")

# test accessing in subsequent turns
print("\n===Simulating second turn===")
result2 = runner.run(
    user_id="test_user",
    session_id="test_session",
    new_message=Content(parts=[Part(text="Hi, my name is Nihu")]),
)

# show final response
for event in result2:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: {event.content.parts[0].text}")

session = _refresh_session()
print(f"\n State still contains name: {session.state.get('user_name')}")
print("state persists between turns!")
