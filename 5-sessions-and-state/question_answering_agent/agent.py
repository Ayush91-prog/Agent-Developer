from google.adk.agents import Agent

question_answering_agent = Agent(
    name = "question_answering_agent",
    model ="gemini-2.5-flash",
    description ="Question Answering Agent",
    instruction = """you are a helpful assistant that answers questions about the user's preferences.
              Here is some information about the user:
              Name : {user_name}
              preferences :{user_preference}""",
) 