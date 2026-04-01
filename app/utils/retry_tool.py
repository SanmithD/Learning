def excute_tool(tool_func, retries=2):

    for i in range(2):
        try:
            return tool_func()
        except Exception as e:
            print("Retry limit crossed")
    return None