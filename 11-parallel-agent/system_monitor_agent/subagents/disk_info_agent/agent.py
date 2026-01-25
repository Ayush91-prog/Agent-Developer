"""  
Disk Information Agent
"""
from google.adk.agents import LlmAgent
from .tools import get_disk_info
import os
from google.adk.models.lite_llm import LiteLlm

model =  LiteLlm(
    model = "openrouter/openai/gpt-oss-120b",
    api_key = os.getenv("OPENROUTER_API_KEY"),
)
disk_info_agent =LlmAgent(
    name= "DiskInfoAgent",
    model= model,
    instruction="""You are a Disk Information Agent.
    
    When asked for system information, you should:
    1. Use the 'get_disk_info' tool to gather disk data
    2. Analyze the returned dictionary data
    3. Format this information into a concise, clear section of a system report
    
    The tool will return a dictionary with:
    - result: Core disk information including partitions
    - stats: Key statistical data about storage usage
    - additional_info: Context about the data collection
    
    Format your response as a well-structured report section with:
    - Partition information
    - Storage capacity and usage
    - Any storage concerns (high usage > 85%)
    
    IMPORTANT: You MUST call the get_disk_info tool. Do not make up information.
    """,
    description="Gathers and analyzes disk information",
    tools =[get_disk_info],
    output_key="disk_info",
)