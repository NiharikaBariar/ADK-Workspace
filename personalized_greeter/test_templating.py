"""

Test state templating with different
state values.

Run with: python test_templating.py
"""
from pathlib import Path

from dotenv import load_dotenv
from agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

_APP_DIR = Path(__file__).resolve().parent
load_dotenv(_APP_DIR / ".env")

# setup
session_service = InMemorySessionService()
session = session_service.create_session_sync(
    app_name="greeter_app",
    user_id="user1",
    session_id="session1",
)


runner = Runner(

    agent=root_agent,

    app_name="greeter_app",

    session_service=session_service

)
"""

Test state templating with different
state values.

Run with: python test_templating.py

"""
# Test 1: Default values

print("\n===Test 1: Default values===")
result1 = runner.run(
    user_id="user1",
    session_id="session1",
    new_message=Content(parts=[Part(text="Hello, how are you?")]),
)

for event in result1:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: {event.content.parts[0].text}")

# Test 2: Set user name only

print("\n===Test 2: Set user name only===")
session.state["user_name"] = "Nicks"
result2 = runner.run(
    user_id="user1",
    session_id="session1",
    new_message=Content(parts=[Part(text="Hello again!!")]),
)

for event in result2:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: {event.content.parts[0].text}")

# Test 3: Set all variables
print("\n===Test 3: Set all variables===")
session.state["user_name"] = "Nick"
session.state["user_language"] = "Spanish"
session.state["membership_tier"] = "Gold"
result3 = runner.run(
    user_id="user1",
    session_id="session1",
    new_message=Content(parts=[Part(text="Hola de nuevo!!")]),
)

for event in result3:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: {event.content.parts[0].text}")

# print current state
print("\n===Current state===")
print(f"Current state : {session.state}")