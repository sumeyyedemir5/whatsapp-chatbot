import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)


class RedisMemory:

    def set_session(self, session_id: str, data: dict, ttl: int = 3600):

        r.setex(session_id, ttl, json.dumps(data))


    def get_session(self, session_id: str):

        data = r.get(session_id)

        if data:
            return json.loads(data)

        return None
