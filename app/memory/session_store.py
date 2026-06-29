from app.memory.redis_memory import RedisMemory


class SessionStore:

    def __init__(self):

        self.redis = RedisMemory()


    def load(self, session_id: str):

        return self.redis.get_session(session_id) or {}


    def save(self, session_id: str, state: dict):

        self.redis.set_session(session_id, state)
