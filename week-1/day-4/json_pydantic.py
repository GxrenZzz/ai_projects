import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid Api Key")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

# structured response 
class Ticket(BaseModel):
  name:str
  email:str
  issue:str


schema = Ticket.model_json_schema()
response_format = {
  "type" : "json_object"
}

system_prompt  = f"""Extract the personal information from the ticket strictly based on json schema {schema}"""

system_message = {
  "role":"system",
  "content":system_prompt
}

text  =  "Hi, my name is Aarav Sharma and you can reach me at aarav.sharma92@email.com.I'm having a major technical issue with my Galaxy S24 smartphone—it keeps overheating during normal use . My girlfreind name is sheetal "

user_prompt  = f"""This is a customer ticker , please extract the personal information from this {text}"""

user_message = {
  "role" : "user",
  "content" : user_prompt
}

messages = [system_message,user_message]

response = client.chat.completions.create(model=model,response_format=response_format,messages=messages)
answer = response.choices[0].message.content


raw_json = answer
data = json.loads(raw_json)
ticket = Ticket(**data)

print(ticket.name)
print(ticket.email)
print(ticket.issue)