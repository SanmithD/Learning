from config.redisConfig import connectRedis
import json

r = connectRedis()

def save_message(session_id, role, context):

    message = {
        "role": role,
        "content": context
    }

    r.rpush(session_id, json.dumps(message))

def get_history(session_id):

    messages = r.lrange(session_id, 0, -1)

    history = []

    for m in messages:

        history.append(json.loads(m))

    return history

def format_memory(message):
    formatted = ""

    for m in message:
        role = m["role"]
        content = m["content"]

        formatted += f"{role}: {content}\n"

    return formatted

def save_feedback(session_id, feedback):

    r.rpush(f"{session_id}:feedback", json.dumps(feedback))

def get_feedback():

    data = r.lrange("global:feedback", 0, -1)

    feedback = []

    for d in data:
        feedback.append(json.loads(d))

    return feedback

def exact_match(pred, truth):
    return pred.strip().lower() == truth.strip().lower()

def save_trace(trace):
    r.rpush("agent:traces", json.dumps(trace))

def get_trace():

    data = r.lrange("agent:traces", 0, -1)

    return [json.loads(d) for d in data]