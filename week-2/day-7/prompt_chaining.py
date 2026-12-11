import os 
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid Api key ")

client = Groq(api_key=api_key)

model = model = "openai/gpt-oss-120b"

JD="""
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- Git
- REST APIs
- 2+ years of experience
"""

RESUME="""
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""


def ask_llm(system_prompt,user_prompt):
  system_message = {
    "role" : "system",
    "content": system_prompt
  }

  user_message = {
    "role" : "user",
    "content" : user_prompt
  }

  messages = [system_message,user_message]

  resposne = client.chat.completions.create(model=model,messages=messages,temperature=0)
  answer = resposne.choices[0].message.content
  return answer

def step_1():
  # extract skills from resume 
  system_prompt = """
  You're a Professional hr assistant , extractt the skills from the candidates resume provide only return the skills no other information , do not invent any skills by yourself 
  """

  user_prompt =f"""
  Extract the skills from this resume {RESUME}
  """

  return ask_llm(system_prompt,user_prompt)


def step_2():
  # extract Jd requirements  from JD
  system_prompt = """
  You're a Professional hr assistant , extractt the skills from the Job Description provide only return the skills no other information , do not invent any skills by yourself 
  """

  user_prompt =f"""
  Extract the skills from this Jd {JD}
  """

  return ask_llm(system_prompt,user_prompt)

def step_3(candidate,jd):
  # matching skills 
  system_prompt = """
  You're a Professional hr assistant , compare the skills of the candidate and the skills required in the jd and produce a final score between 1 to 100 , also produce a short verdict whethere the candidate is a good fit for the role
  """

  user_prompt = f"""
  Compare and match the skills 
  JD : {jd}
  candidate:{candidate}
  """

  return ask_llm(system_prompt,user_prompt)

candiate = step_1()
sleep(2)
jd = step_2()
sleep(2)
score = step_3(candiate,jd)

print(score)