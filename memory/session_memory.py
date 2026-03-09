import redis
import os

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=os.getenv("REDIS_PORT")
)

def store_session(session_id, data):
    redis_client.set(session_id, data)

def get_session(session_id):
    return redis_client.get(session_id)