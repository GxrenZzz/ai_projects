import os
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid Api Key")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

# Tokens work 

system_promt = """You're a professional story writer, And i want you to write my story"""

system_message = {
  "role" : "system",
  "content" : system_promt
}

user_promt_1 = """Hi"""
user_promt_2 = """I am making a horry story,give me a good horror story Title"""
user_promt_3 = """I am making a horry story,give me a good horror story with 1000 words"""

prompts = [user_promt_1,user_promt_2,user_promt_3]


for prompt in prompts:
  message = {
    "role":"user",
    "content" : prompt
  }

  messages = [system_message,message]

  resposne = client.chat.completions.create(model=model,messages=messages,max_tokens=5000)
  usage = resposne.usage
  print(f"Prompt : {prompt} --> prompt_tokens :{usage.prompt_tokens} completion_tokens : {usage.completion_tokens} --> Total_tokens : {usage.total_tokens} : Finish_Reason : {resposne.choices[0].finish_reason} ")



  