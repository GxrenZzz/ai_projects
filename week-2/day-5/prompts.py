import os 
from dotenv import load_dotenv
from groq import Groq



load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid Api Key")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

def llm_answer(prompt):
  message= {
    "role" : "user",
    "content" : prompt
  }

  messages = [message]
  resposne = client.chat.completions.create(model=model,messages=messages)
  answer = resposne.choices[0].message.content
  return answer


bad_prompt = """
This is a user complaint
my laptop is not workin
Handle this
"""


good_promt = """
#Role:
Youre a support assistant at a mobile/laptop company 
# Task:
You have to classify the issue in a category 
# Constraint:
You have to classify the issue in one of the three categories namely billin , technical , return 
# output format:
Your answer should be in one word only . The one word should be one of the the categories given in constraint
# Oneshot
For instance if a user complain says he wants a refund then category is return 
# Fallback 
If the issue is unrelated to the categories mentioned in constraints , then the answer should be other

This is a user complaint
My Girlfreind left me
"""

print(llm_answer(good_promt))

