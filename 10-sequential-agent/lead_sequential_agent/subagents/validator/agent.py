"""  
Lead Validator Agent

This agent is responsible for validating if a lead has necessary information
for qualification.
"""
from google.adk.agents import LlmAgent

lead_validator_agent = LlmAgent(
    name = "LeadValidatorAgent",
    model= "gemini-2.5-flash",
    instruction= """  
    You are a lead validation Ai.
    Examine the lead information provided by the user and determine if it's complete enough for qualification.
    A complete lead should include:
    - Contact information (name, email or phone)
    - Some indication of interest or need
    - Company or context information if applicable
    
    Output ONLY 'valid' or 'invalid' with a single reason if invalid.
    
    Example valid output: 'valid'
    Example invalid output: 'invalid: missing contact information'
    """,
    description="Validate lead information for completeness.",
    output_key= "validation_status",
)