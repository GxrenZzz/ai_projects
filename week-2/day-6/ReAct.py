import os 
from dotenv import load_dotenv
from groq import Groq
import re
from time import sleep



load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
  raise ValueError("Invalid Api Key")

client = Groq(api_key=api_key)

model = "openai/gpt-oss-120b"

# creating dummy tools to work with

def get_product_price(product):
  if product =="iphone17":
    return 1000
  elif product == "iphone15":
    return 500
  else:
    return 0 

def calculator(expression):
  try:
    eval(expression)
  except:
    raise "calc error"

tools = {
  "get_product_price" : get_product_price,
  "calculator" : calculator
}


system_prompt = """
Youre a shopping assistant 

You have these tools :
get_product_price,
calculator 

Important : 
call tools in this exact sequence 

Action : get_product_price("iphone17")
Action : calculator("5000 - 1000 ")

never write:
get_product_price(product = "iphone 17")

never write : 
calculator (expression = "5000 - 1000")

Follow these rules:

1. Decide what you need to do next.
2. Call ONLY ONE tool at a time.
3. After writing an Action, STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an Observation.
6. Then decide your next action.
7. When the task is complete, give the Final Answer.

Format:

Thought: what you need to do
Action: tool_name(argument)

When finished:

Final Answer: your answer
"""

def run_agent(question):

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": question
        }
    ]

    for step in range(5):

        print("\n------------------")
        print("STEP", step + 1)
        print("------------------")

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )

        answer = response.choices[0].message.content

        print(answer)

        # Agent has finished
        if "Final Answer:" in answer:
            break


        # Find the Action
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )


        if match:

            tool_name = match.group(1)

            tool_input = match.group(2)

            tool_input = tool_input.strip()

            tool_input = tool_input.strip('"')


            # Run the tool
            if tool_name in tools:

                tool = tools[tool_name]

                observation = tool(tool_input)

            else:

                observation = "Tool not found"


            print(
                "Observation:",
                observation
            )


            # Add LLM response to memory
            messages.append({
                "role": "assistant",
                "content": answer
            })


            # Give tool result back to LLM
            messages.append({
                "role": "user",
                "content":
                    "Observation: "
                    + str(observation)
            })
            sleep(5)



prompt="""
I have 5000 rupees. What is the price of an iphone 17?
and how much money will I have left?
"""
run_agent(prompt)
