import os 
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid api_key")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

prompt = "Explain how internet works in a para of 50 lines"

message = {
  "role":"user",
  "content" : prompt
}

messages = [message]

response_1 = client.chat.completions.create(model=model,messages=messages,stream=True)

for chunk in response_1:
  content = chunk.choices[0].delta.content
  if content:
    print(content,end="",flush=True)