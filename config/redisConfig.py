import redis

def connectRedis():
    try:
        r = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )

        r.ping()

        print("Redis Connected")

        return r
    except Exception as e:
        print("Redis connection failed", e)