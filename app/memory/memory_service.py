from app.memory.session_store import SessionStore
from app.memory.profile_store import ProfileStore


class MemoryService:

    def __init__(self):

        self.session = SessionStore()
        self.profile = ProfileStore()


    def load_context(self, session_id: str, user_id: str):

        session_data = self.session.load(session_id)
        profile_data = self.profile.get_profile(user_id)

        return {
            "session": session_data,
            "profile": profile_data
        }


    def save_context(self, session_id: str, user_id: str, state: dict):

        self.session.save(session_id, state)

        # profile update (important fields only)
        if state.get("customer_name"):
            self.profile.update_profile(user_id, {
                "name": state["customer_name"]
            })

        if state.get("company_name"):
            self.profile.update_profile(user_id, {
                "company": state["company_name"]
            })
