from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types #provides content and part
import uuid
from question_answering_agent import question_answering_agent

load_dotenv()

session_service_stateful = InMemorySessionService()

initial_state = {
    "user_name" : "Ayush Sandal",
    "user_preference" : """
            I like to listen ghazal music.
            My favourite food is Momos.
            I like to play bedminton , and coding.
            My favourite tv show is Game of Thrones.""",
}

#create a new session
APP_NAME = "Ayush bot"
USER_ID = "ayush_sandal"
SESSION_ID = str(uuid.uuid4()) #universally unique identifier
stateful_session = session_service_stateful.create_session(
    app_name=APP_NAME, #identifies application
    user_id=USER_ID, #identifies person
    session_id=SESSION_ID, #identifies conversation
    state = initial_state, #memory
)
print("CREATED NEW SESSION:")
print(f"\t SESSION_ID: {SESSION_ID}")

runner =  Runner(
    #connecting agent, app, session memory
    agent= question_answering_agent,
    app_name = APP_NAME,
    session_service = session_service_stateful,
)
new_message = types.Content(
    role="user",parts = [types.Part(text ="What is Ayush's favourite show?")]
)
for event in runner.run(
    user_id =USER_ID,
    session_id=SESSION_ID,
    new_message=new_message,
):
    if event.is_final_response():
        if event.content and event.content.parts:
            print(f"Full Response: {event.content.parts[0].text}")

print("=== Session Event Exploration ===")
session = session_service_stateful.get_session(
    app_name = APP_NAME, user_id=USER_ID, session_id= SESSION_ID
)

print("=== Final Session State ===")
for key,value in session.state.items():
    print(f"{key}:{value}")
