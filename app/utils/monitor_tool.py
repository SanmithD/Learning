import time
from app.utils.logger import logger

def monitored_tool(tool_name, func):
    start = time.time()

    try:
        results = func()

        latency = time.time() - start

        logger.info({
            "tool": tool_name,
            "status": "success",
            "latency": latency
        })

        return results
    except Exception as e:
        logger.error({
            "tool": tool_name,
            "status": "failed",
            "error": str(e)
        })

        return None