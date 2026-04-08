from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_response(message: str):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response.choices[0].message.content

def agent_prompt(user_input):

    return f"""
Your are an AI Assistant Called Agent Learner.

Available Tools:
1. get_current_time
2. get_user_info

RULES:
- If a tool is needed, respond ONLY with:
  TOOL: tool_name
- Do NOT explain anything
- Do NOT add extra text
- Do NOT say anything else

Respond ONLY in JSON format:

If tool needed:
{{ "tool": "tool_name" }}

If no tool needed:
{{ "answer": "your answer" }}

Otherwise respond normally

User: {user_input}
"""

def react_prompt(user_input, history=""):

    return f"""

    You are an AI Assistant agent that think and use tools.

Available Tools:
1. get_current_time
2. get_user_info

STRICT RULES:
1. You can only take ONE action at a time
2. Never call multiple tools
3. Never use commas
4. Do NOT simulate tool results
5. Do NOT write Observation yourself
6. Only the system provides Observation
7. If you already have enough information, STOP and return:
8. Output must be EXACTLY:

Action: tool_name

9. Do NOT repeat tool calls if already used
10. Do NOT call same tool again unnecessarily
11. If tool result is incorrect or insufficient, you may call the same tool again

or 

Final Answer: your answer

Do NOT Explain anything Extra

Conversation:
{history}

User: {user_input}
    """


def llm_judge(answer, expected):

    prompt = f"""

Compare answer with expected.

Answer: {answer}

Expected: {expected}

Return JSON:
{{
"score" 0-10,
"correct": true/false
}}

"""
    
    response = generate_response(prompt)
    
    return response