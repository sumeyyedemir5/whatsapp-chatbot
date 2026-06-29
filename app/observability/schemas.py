from typing import TypedDict, Optional


class TraceEvent(TypedDict):

    session_id: str
    event_type: str
    data: dict
    timestamp: str
