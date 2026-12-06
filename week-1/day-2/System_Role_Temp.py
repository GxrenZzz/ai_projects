import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid Key")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

system_prompt = """You are a Brand Manager , Suggest me a name of my product , Whenever i tell you the working and ideology of my business , Suggest only one name """

system_message = {
  "role" : "system",
  "content" : system_prompt
}

prompt = "I am thinking to start my own business of chips , So according to you what will be a good name for my business"

message = {
  "role" : "user",
  "content" : prompt
}

messages = [system_message, message]

response = client.chat.completions.create(model=model,messages=messages,temperature=2)
answer = response.choices[0].message.content
print(answer)