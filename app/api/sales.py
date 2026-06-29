from fastapi import APIRouter
from app.core.redis import redis_client
import json

router = APIRouter()


# -------------------------
# GET PENDING LEADS
# -------------------------
@router.get("/leads")
def get_leads():

    leads = redis_client.lrange("sales:handover_queue", 0, -1)

    return [
        json.loads(lead)
        for lead in leads
    ]

@router.post("/assign")
def assign_lead(lead_index: int, agent_name: str):

    leads = redis_client.lrange("sales:handover_queue", 0, -1)

    if lead_index >= len(leads):
        return {"error": "invalid lead index"}

    lead = json.loads(leads[lead_index])

    lead["assigned_to"] = agent_name
    lead["status"] = "assigned"

    # remove old
    redis_client.lrem("sales:handover_queue", 1, leads[lead_index])

    # add to assigned queue
    redis_client.lpush(
        "sales:assigned_queue",
        json.dumps(lead)
    )

    return {
        "message": "lead assigned",
        "lead": lead
    }

@router.get("/assigned")
def get_assigned():

    data = redis_client.lrange("sales:assigned_queue", 0, -1)

    return [
        json.loads(d)
        for d in data
    ]