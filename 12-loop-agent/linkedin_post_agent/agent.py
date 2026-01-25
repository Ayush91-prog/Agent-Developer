"""
LinkedIn Post Generator Root Agent
"""
from google.adk.agents import LoopAgent , SequentialAgent

from .subagents.post_generator import initial_post_generator
from .subagents.post_refiner import post_refiner
from .subagents.post_reviewer import post_reviewer

refinement_loop= LoopAgent(
    name= "PostRefinementAgent",
    max_iterations=10,
    sub_agents=[
        post_reviewer,
        post_refiner,
    ],
    description= "Iteratively reviews and reflects a LinkedIn post until qualityequirements are met",
)

root_agent = SequentialAgent(
    name="LinkedInPostGenerationPipeline",
    sub_agents=[
        initial_post_generator,  
        refinement_loop, 
    ],
    description="Generates and refines a LinkedIn post through an iterative review process",
)