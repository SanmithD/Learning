from app.services.planner_service import create_plan, execute_plan, generate_final_answer
from app.services.decision_service import decide_action
from app.services.memory_service import format_memory, get_history, get_feedback
from app.services.rag_service import rag_pipeline
from app.utils.retry_tool import excute_tool
from app.llm import generate_response
from app.tools.tools import TOOLS

def handle_request(user_input: str, session_id: str):

    decision = decide_action(user_input)

    action = decision.get("action")
    confidence = decision.get("confidence", 0.5)

    print("Decided decision", action, "Confidence", confidence)

    if confidence < 0.6:
        print("Low confidence -> using RAG")
        return rag_pipeline(user_input, session_id)

    if action in TOOLS:
        try:
            result = excute_tool(TOOLS[action]["function"])

            if result:
                return result
            
            if not result or result == "":
                print("Invalid tool result -> fallback")
                return generate_response(user_input)
            
            return generate_response(user_input)
        except Exception as e:
            print("Tool failed", e)
            return generate_response(user_input)
    
    elif action == "rag":
        return rag_pipeline(user_input, session_id)
    else:
        return generate_response(user_input)
    

def handle_steps_request(user_input, session_id):

    decision = decide_action(user_input)

    print("Model decision", decision)

    if isinstance(decision, list):
        print("Returned list")
        decision = decision[0]

    action = decision.get("action")

    print("Selected action", action)

    history = get_history(session_id)
    memory = format_memory(history)
    feedback = get_feedback()

    plan = create_plan(user_input, memory, feedback)

    print("Created plan", plan)

    if plan.get("steps"):
        print("Steps")

        result = execute_plan(plan)

        print("excuted result", result)
        
        return generate_final_answer(user_input, memory, result)
    
    if action in TOOLS:
        tool = TOOLS[action]["function"]()
        return generate_final_answer(user_input, memory, tool)
    
    elif action == "rag":
        return rag_pipeline(user_input, session_id)
    
    else:
        return generate_response(user_input)



