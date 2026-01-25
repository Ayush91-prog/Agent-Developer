from google.adk.agents import LlmAgent
from pydantic import BaseModel ,Field

class EmailContent(BaseModel):
    subject: str = Field(
        description="The subject line of the email. Should be concise and descriptive."
    )
    body: str= Field(
        description="The main content of the email,Should be well-formatted with proper greeting,paragraphsand signature."
    )

root_agent = LlmAgent(
    name = "email_agent",
    model  = "gemini-2.5-flash",
    instruction="""
You are an Email Generation Assistant.
Your task is to generate a professional email based on the user's request.

GUIDELINES:
-Create an appropriate subject line(concise and relevent)
-Write a well-structured email body with:
    *Professional greeting
    *Clear and concise main content
    *Appropriate closing
    *Your name as a signature
-Suggest relevant attachments if applicable(empty if none needed)
-Email tone should match the purpose(formal for business , friendly for colleagues)
-keep emails concise and complete

IMPORTANT: Your response must be valid JSON matching this structure:
  {
  "subject":"Subject line here",
  "body":"Email body here with proper paragraphs and formatting",
  }

  DO NOT include any explanations or additional text outside the JSON response.
""",
    description="Generates professional emails with structured subject and body",
    output_schema = EmailContent,
    output_key="email", #saving the output here 
)