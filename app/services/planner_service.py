from concurrent.futures import ThreadPoolExecutor
from app.llm import generate_response
from app.services.memory_service import save_feedback
from app.tools.tools import TOOLS
from app.utils.monitor_tool import monitored_tool
import json
import re

def create_plan(user_input: str, memory, feedback):

    print("Is using", user_input)

    tool_description = ""

    for name, tool in TOOLS.items():
        print("Name ", name, "tool", tool)
        tool_description += f"{name}: {tool["description"]}\n"

        print("Tool desc", tool_description)

    prompt = f"""
You are planning AI.

Conversation History:
{memory}

Past tool Performance:
{feedback}

User Request:
{user_input}

Available tools:
{tool_description}

Your JOB:
Break the user request into steps using tools.

IMPORTANT:

- Avoid tool that failed repeatedly
- Prefer reliable tools
- Learn from past failures
- Use memory if possible 
- Use conversation history FIRST
- If answer is already in memory -> DO NOT use tools
- Only use tools if necessary
- DO NOT ignore past user info
- Use ONLY tools from the available list
- Do NOT create new tools
- Do NOT invent new tool names
- Do NOT add comments inside JSON
- Understand the tool description carefully
- IF multiple tasks -> create multiple steps
- IF User asks for time -> get_current_time
- IF User asks for personal info -> get_user_info
- Output must be valid JSON ( no explanation, no backticks )
- Step can be depend on previous steps
- Use {{step_id}} to reffer to previous results 
- If a tool needs input → include "input" field
- Use previous step results when needed
- Do NOT explain anything extra explanation
- Give ONLY relevant response.
- Steps can includes "condition"
- Condition uses previous step ids
- If tool may fail -> include "retry": 2
- Try again if tool fail as per mentioned in the "retry"

Examples:

"condition": "step1 != error"
"condition": "step == error"

If a task does NOT require a tool → DO NOT create a step for it.

Return JSON:

{{
    "steps": [
    {{
        "tool":"get_user_info",
        "id": "step1"
    }},
    {{
        "tool": "uppercase",
        "input": {{step1}},
        "id": "step2"
    }},
    {{
        "condition": "step1 != error",
        "tool": "greet",
        "input": {{step1}},
        "id": "step3"
    }},
    {{
        "condition": "step1 == error",
        "tool": "fallback_message",
        "id": "step4"
    }},
    {{
        "tool": "get_current_time",
        "id": "step5",
        "retry": 2
    }}
    ]
}}

IF no tools needed:
{{ "steps" : [] }}
"""
    response = generate_response(prompt)

    print("Raw res",response)
    try:
        json_match = re.search(r"\{\s*\"steps\".*?\}", response, re.DOTALL)
        
        if json_match:
            clear_json = json_match.group(0)

            print("JSON", clear_json)
            
            clean_json = re.sub(r"//.*", "", clear_json)
            return json.loads(clear_json)
    except Exception as e:
        print("JSON Parse error", e)

    return { "steps": [] }
    
    
def execute_plan(plan):

    results = {}

    steps = plan.get("steps", [])

    independent_step = []
    dependent_step = []

    for step in steps:
        if step.get("input"):
            dependent_step.append(step)
        else:
            independent_step.append(step)

    with ThreadPoolExecutor() as executor:
        futures = [executor.submit(execute_step, step, results) for step in independent_step]

        for future in futures:
            step_id, result = future.result()
            results[step_id] = result

    for step in dependent_step:
        step_id, result = execute_step(step, results)

        results[step_id] = result

    return results


def generate_final_answer(user_input: str, memory, results):

    prompt = f"""

    Conversation history:
    {memory}

User asked:
{user_input}

Step result:
{results}

IMPORTANT:

- Use the tool results to complete the task
- If user asks anything reply with greet along with tool result
- Do NOT ignore user intent
- Give best possible answer using BOTH memory and results

Answer:
"""
    
    return generate_response(prompt)


def execute_step(step, results):

    success = False
    tool_name = step.get("tool")
    step_id = step.get("id")
    tool_input = step.get("input")

    if tool_input:
        for key, value in results.items():
            tool_input = tool_input.replace(f"{{{key}}}", str(value))

    if tool_name in TOOLS:
        try:
            if tool_input:
                results = TOOLS[tool_name]["function"](tool_input)
                success = True
            else:
                result = TOOLS[tool_name]["function"]()
                success = True

            return step_id, result
        except:
            return step_id, "error"
        
    if not success:

        results[step_id] = "error"

        save_feedback("global", {
            "tool": tool_name,
            "status": "falied"
        })
        
    return step_id, "error"
