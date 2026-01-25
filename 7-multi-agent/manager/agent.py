from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from .sub_agents.funny_nerd.agent import funny_nerd
from .sub_agents.news_analyst.agent import news_analyst
from .sub_agents.stock_analyst.agent import stock_analyst
from .tools.tools import get_current_time
import os
from google.adk.models.lite_llm import LiteLlm

model =  LiteLlm(
    model = "openrouter/openai/gpt-oss-120b",
    api_key = os.getenv("OPENROUTER_API_KEY"),
)
root_agent = Agent(
    name = "manager",
    model= model,
    description="Manager Agent",
    instruction = """
    You are a manager that is responsible for overseeing the work of the other agents.
    
    Always delegate the task to the appropriate agent. Use your best judgement
    to determine which agent to delegate to.
    
    You are responsible for delegating task to the following agent:
    - stock_analyst
    - funny_nerd
    
    You also have access to the following tools:
    - news_analyst
    - get_current_time""",

    sub_agents=[stock_analyst,funny_nerd],
    tools=[
        AgentTool(news_analyst), # wraping in agent tool because news_analyst is using built_in_tool
        get_current_time,
    ],
)