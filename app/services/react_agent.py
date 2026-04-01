from app.llm import react_prompt, generate_response
from app.tools.tools import TOOLS

def run_react_agent(user_input, max_steps=5):

    history = ""

    for step in range(max_steps):

        prompt = react_prompt(user_input, history)

        try:
            response = generate_response(prompt)
        except Exception as e:
            return "LLM Failed"

        print("Steps", step, "LLM:", response)

        if "Final Answer:" in response:
            return response.split("Final Answer:")[1].strip()
        
        if "Action:" in response:

            raw_action = response.split("Action:")[1].strip().split("\n")[0]


            action = raw_action.split(",")[0].strip()

            print("Action", action)
            if action == "NONE":
                return "No action needed"

            if action in TOOLS:

                result = TOOLS[action]()

                print("Result", result)

                history += f"""

                Thought and Action:
                {response}

                Observation: {result}
                """

            else:
                return "Unknown Tool"
            
    return "Agent Stopped after max steps"

            
    