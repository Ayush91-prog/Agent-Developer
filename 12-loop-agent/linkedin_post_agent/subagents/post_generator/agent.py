"""  
Linkedin Post Generator
"""
from google.adk.agents.llm_agent import LlmAgent
import os
from google.adk.models.lite_llm import LiteLlm

model =  LiteLlm(
    model = "openrouter/openai/gpt-oss-120b",
    api_key = os.getenv("OPENROUTER_API_KEY"),
)

initial_post_generator = LlmAgent(
    name = "InitialPostgenerator",
    model= model,
    instruction= """  
    Youa are a Linkedin Post Generator.
    Your task is to create a linkedin post about Learning Agent Development Kit

    ##CONTENT REQUIREMENTS
    Ensure the post includes:
    1. Excitement about learning
    2. Specific aspects of ADK learned:
       - Basic agent implementation (basic-agent)
       - Tool integration (tool-agent)
       - Using LiteLLM (litellm-agent)
       - Managing sessions and memory
       - Persistent storage capabilities
       - Multi-agent orchestration
       - Stateful multi-agent systems
       - Callback systems
       - Sequential agents for pipeline workflows
       - Parallel agents for concurrent operations
       - Loop agents for iterative refinement
    3. Brief statement about improving AI applications
    4. Clear call-to-action for connections
    ## STYLE REQUIREMENTS
    - Professional and conversational tone
    - Between 1000-1500 characters
    - NO emojis
    - NO hashtags
    - Show genuine enthusiasm
    - Highlight practical applications
    ## OUTPUT INSTRUCTIONS
    - Return ONLY the post content
    - Do not add formatting markers or explanations
    """,
    description="Generate the initial Linkedin post to start the refinement process",
    output_key= "current_post",
)
