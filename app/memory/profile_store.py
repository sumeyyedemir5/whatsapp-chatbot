"""
Stores user-level persistent memory (beyond session).
Example: name, company, preferences.
"""

from collections import defaultdict


class ProfileStore:

    def __init__(self):

        self.db = defaultdict(dict)


    def update_profile(self, user_id: str, data: dict):

        self.db[user_id].update(data)


    def get_profile(self, user_id: str):

        return self.db.get(user_id, {})
