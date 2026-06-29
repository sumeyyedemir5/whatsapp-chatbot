from datetime import datetime


class EventStore:

    def __init__(self):
        self.events = []  # later: PostgreSQL table


    def log(self, session_id: str, event_type: str, data: dict):

        event = {
            "session_id": session_id,
            "event_type": event_type,
            "data": data,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.events.append(event)

        # TODO: insert into PostgreSQL table

        return event