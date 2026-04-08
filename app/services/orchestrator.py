from app.services.planner_service import create_plan, execute_plan, generate_final_answer
from app.services.decision_service import decide_action
from app.services.memory_service import format_memory, get_history, get_feedback, save_trace
from app.services.rag_service import rag_pipeline
from app.services.metrics_service import metrics
from app.utils.retry_tool import excute_tool
from app.utils.logger import logger
from app.utils.monitor_tool import monitored_tool
from app.llm import generate_response
from app.tools.tools import TOOLS
import time
import uuid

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

    try: 
        start = time.time()

        trace = {
            "request_id": str(uuid.uuid4()),
            "query": user_input,
            "steps": [],
            "decision": None,
            "final_answer": None,
            "total_latency": None
        }

        decision = decide_action(user_input)

        logger.info("Decision", extra={"decision": decision})

        trace["decision"] = decision

        if isinstance(decision, list):
            print("Returned list")
            decision = decision[0]

        action = decision.get("action")

        logger.info("Action", extra={"action": action})

        history = get_history(session_id)
        memory = format_memory(history)

        memory_end_time = time.time() - start

        trace["steps"].append({
            "step": "memory",
            "input": history,
            "output": memory,
            "latency": memory_end_time,
            "status": "success"
        })

        feedback = get_feedback()

        plan = create_plan(user_input, memory, feedback)

        logger.info("Created Plan", extra={"plan": plan})

        if plan.get("steps"):
            print("Steps")

            result = execute_plan(plan)

            logger.info("Execution", extra={"execution": result})

            final = generate_final_answer(user_input, memory, result)

            trace["final_answer"] = final
            trace["total_latency"] = time.time() - start
            save_trace(trace)
        
            return final
    
        metrics["total_requests"] += 1

        if action in TOOLS:
            tool = monitored_tool(action, TOOLS[action]["function"])
            return generate_final_answer(user_input, memory, tool)
    
        elif action == "rag":
            return rag_pipeline(user_input, session_id)
    
        else:
            return generate_response(user_input)
    
    except Exception as e:
        print("Error", e)
        metrics["failuers"] += 1
        logger.error("Logic failed", exc_info=True)

    



