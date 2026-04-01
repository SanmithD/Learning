from app.llm import agent_prompt, generate_response
from app.tools.tools import TOOLS
import json

def run_agent(user_input):

    prompt = agent_prompt(user_input)

    response = generate_response(prompt)

    print("LLM raw:", response)
    try:
        data = json.loads(response)
    except:
        return "LLM Format error"

    if "tool" in data:

        tool_name = data["tool"]

        if tool_name in TOOLS:

            tool_result = TOOLS[tool_name]()

            final_prompt = f"""
TOOL result:
{tool_result}

Now answer the user properly in a simple 2 sentence only.
            """

            final_answer = generate_response(final_prompt)

            return final_answer
    if "answer" in data:
        return data["answer"]
        
    return "Something went wrong"