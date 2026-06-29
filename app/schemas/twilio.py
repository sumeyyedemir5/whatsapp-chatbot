from pydantic import BaseModel


class TwilioWebhookRequest(BaseModel):

    From_: str
    Body: str