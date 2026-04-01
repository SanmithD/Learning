from app.llm import generate_response
from app.tools.tools import TOOLS
import json

def decide_decision(user_input: str):
    prompt = f"""
You are a decision making AI.

Available TOOLS:
1. get_current_time
2. get_user_info

Classify the user query into ONE of these:

1. rag -> If question needs extrnal documents
2. tool -> if a tool is required
3. direct -> if you can answer directly 

STRICT RULE:
- Only return json
- No explanation
- Max in 3 senetnce only

Format:
{{ "action" : "rag }}

User: {user_input}

"""
    response = generate_response(prompt)

    try:
        data = json.loads(response)
        return data.get("action")
    except:
        return "direct"
    

def decide_action(user_input: str):

    tool_description = ""

    for name, tool in TOOLS.items():
        tool_description += f"{name}: {tool["description"]}\n"

    prompt = f"""
You are an intelligent AI Decision Making AI System.

Available tools:
{tool_description}

Decide:

1. If a tool is needed → return tool name
2. If documents needed → return "rag"
3. Else → return "direct"

Instructions:

- Use a tool ONLY if it is absolutely necessary
- Do NOT use tools for general knowlegde questions
- Historical, factual, or informational questions -> direct
- Use RAG only if user refers to documents

STRICT:
Return ONLY JSON

Decide the best action.

Return ONLY ONE action

Do NOT return a list.
Do NOT return multiple actions.

Examples:
{{ 
    "action": "get_current_time",
    "confidence": 0-1
}}
{{ 
    "action": "rag",
    "confidence": 0-1
}}
{{ 
    "action": "direct",
    "confidence": 0-1
}}

RULES:
- confidence > 0.7 -> strong decision
- confidence < 0.7 -> uncertain

User: {user_input}
"""
    
    response = generate_response(prompt)

    try:
        data = json.loads(response)
        return data
    except:
        return { "action": "direct", "confidence": 0.5 }