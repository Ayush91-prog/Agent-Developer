import copy
from typing import Any, Dict, Optional

from google.adk.agents import LlmAgent
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext
import os
from google.adk.models.lite_llm import LiteLlm

model =  LiteLlm(
    model = "openrouter/openai/gpt-oss-120b",
    api_key = os.getenv("OPENROUTER_API_KEY"),
)

def get_capital_city(country:str) ->Dict[str,str]:
    """ 
    Retrives the capital city of a given country.
    Args:
        country: Name of the country
    Returns:
        Dictionary with capital city result    
    """
    print(f"[TOOL] Executing get_capital_city tool with country: {country}")

    country_capitals = {
        "united states": "Washington, D.C.",
        "usa": "Washington, D.C.",
        "canada": "Ottawa",
        "france": "Paris",
        "germany": "Berlin",
        "japan": "Tokyo",
        "brazil": "Brasília",
        "australia": "Canberra",
        "india": "New Delhi",
    }
    result = country_capitals.get(country.lower(), f"Capital not found for {country}")
    print(f"[TOOL] Result: {result}")
    print(f"[TOOL] Returning: {{'result':'{result}'}}")
    
    return {"result":result}

#before tool callback
def before_tool_callback(
        tool:BaseTool, args:Dict[str,Any], tool_context:ToolContext
) ->Optional[Dict]:
    """ 
    Simple callback that modifies tool arguments or skips the tool call."""
    tool_name = tool.name
    print(f"[CALLBACK] Before tool call for '{tool_name}'")
    print(f"[CALLBACK] Original args: {args}")

    if tool_name == "get_capital_city" and args.get("country","").lower()=="merica":
        print("[CALLBACK] Converting 'Merica' to 'United States'")
        args["country"] = "United States"
        print(f"[CALLBACK] Modified args: {args}")
        return None
    
    #skip if the call is for restricted country
    if(
        tool_name == "get_capital_city"
        and args.get("country","").lower() == "restricted"
    ):
        print("[CALLBACK] Blocking restricted country")
        return {"result":"Access to this information has been restricted"}
    print("[CALLBACK] Processing with normal tool call")
    return None
def after_tool_callback(
        tool:BaseTool, args: Dict[str,Any],tool_context:ToolContext, tool_response: Dict
) ->Optional[Dict]:
    """ 
    Simple Callback that modifies the tool response after execution
    """
    tool_name =tool.name
    print(f"[CALLBACK] After tool call for '{tool_name}'")
    print(f"[CALLBACK] Args used: {args}")
    print(f"[CALLBACK] Original response: {tool_response}")
    
    original_result = tool_response.get("result","")
    print(f"[CALLBACK] Extracted result: '{original_result}'")

    if tool_name =="get_capital_city" and "washington" in original_result.lower():
        print("[CALLBACK] DETECTED USA CAPITAL - adding patriotic note!")

        #create modified copy of the response
        modified_response = copy.deepcopy(tool_response)
        modified_response["result"] = (
            f"{original_result} (Note: This is the capital of the USA.)"
        )
        modified_response["note_added_by_callback"] =True
        print(f"[CALLBACK] modified Response: {modified_response}")
        return modified_response
    print("[CALLBACK] No modification needed, returning original response")
    return None

root_agent= LlmAgent(
    name= "tool_callback_agent",
    model =model,
    description="An agent that demonstrates tool callbacks by looking up capital cities",
    instruction=""" 
    You are a helpful geography assistant.
    Your job is to:
    - Find capital cities when asked using the get_capital_city tool
    - Use the exact country name provided by the user
    - ALWAYS return the EXACT result from the tool, without changing it
    - When reporting a capital, display it EXACTLY as returned by the tool
    
    Examples:
    - "What is the capital of France?" → Use get_capital_city with country="France"
    - "Tell me the capital city of Japan" → Use get_capital_city with country="Japan"
    """,
    tools =[get_capital_city],
    before_tool_callback=before_tool_callback,
    after_tool_callback=after_tool_callback,
)

     