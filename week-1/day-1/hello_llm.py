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


prompt = "Do you know padho with pratyush"

message = {
  "role" : "user",
  "content" : prompt
}

messages = [message]

response = client.chat.completions.create(model=model,messages=messages)
answer = response.choices[0].message.content
print(answer)