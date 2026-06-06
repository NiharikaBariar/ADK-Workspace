"""
Test state namespaces to see persistence differences.

Run with: python test_namespaces.py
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
    app_name="namespace_demo_app",
    user_id="user1",
    session_id="session1",
)

runner = Runner(
    agent=root_agent,
    app_name="namespace_demo_app",
    session_service=session_service,
)

# set 4 ns types to different values
print("\n===Test 1: Default values===")
session.state["app:name"] = "Namespace Demo"
session.state["app:version"] = "2.0"
session.state["user:theme"] = "dark"
session.state["topic"] = "state namespaces"
session.state["temp:step"] = "initializing"

print(f"\n===State before run: {session.state}\n")

# run agent and show response
print("===Running Agent(Turn 1)===")
result = runner.run(
    user_id="user1",
    session_id="session1",
    new_message=Content(parts=[Part(text="Show me the namespace values")]),
)

# show final response
for event in result:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: \n{event.content.parts[0].text}\n")

# check state after turn 1
print(f"\n===State after turn 1===")
print(f"Full state: {session.state}")
print(f"temp:step: {session.state.get('temp:step')}") # should be gone
print(f"topic: {session.state.get('topic')}") # should persist
print(f"user:theme: {session.state.get('user:theme')}") # should persist
print(f"app:version: {session.state.get('app:version')}") #should persist

# simulate second session
print("\n===Running Agent(Turn 2)===")
result2 = runner.run(

 user_id = "user1",
 session_id = "session1",
 new_message=Content(parts=[Part(text="Check state again")])
)

for event in result2:
    if event.is_final_response() and event.content and event.content.parts:
        print(f"\nAgent Response: {event.content.parts[0].text}\n")

print("=== State after Turn 2 ===")
print(f"Full state: {session.state}")
print(f"temp: step: {session.state.get('temp:step')}") # Still GONE
print(f"topic: {session.state.get('topic')}") # Still here (session state)
print(f"user:theme: {session.state.get('user:theme')}") # Still here (user state)

#Simulate new session (session 2)

session2 = session_service.create_session_sync(
    app_name="namespace_demo_app",
    user_id="user1",
    session_id="session2" # different session
)

print(f"\n===State for new session: {session2.state}\n")
print(f"topic: {session2.state.get('topic')}") #should be gone(session scoped)
print(f"user:theme: {session2.state.get('user:theme')}") #should persist (user scoped)
print(f"app:version: {session2.state.get('app:version')}")  #should persist (app scoped)