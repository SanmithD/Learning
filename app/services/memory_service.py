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