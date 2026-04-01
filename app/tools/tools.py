def get_current_time():
    from datetime import datetime
    print("Time:", str(datetime.now()))
    return str(datetime.now())

def get_user_info():

    return "Sanmith Devadiga"

def uppercase(text: str):

    return text.upper()

def greet(text: str):
    return f"Hello {text} 🌺"

def fallback_message():
    return "Unknown User"

TOOLS = {
    "get_current_time": {
        "function": get_current_time,
        "description": "ONLY use when user explicitly asks for current time or date. NOT for historical or general knowledge questions."
    },
    "get_user_info": {
        "function": get_user_info,
        "description": "ONLY use when user asks about their own identity, name, or personal info."
    },
    "uppercase": {
        "function": uppercase,
        "description": "Convert given text to uppercase. Requires input text."
    },
    "greet": {
        "function": greet,
        "description": "Greet user using given name"
    },
    "fallback_message": {
        "function": fallback_message,
        "description": "Used when user info is not available"
    }
}