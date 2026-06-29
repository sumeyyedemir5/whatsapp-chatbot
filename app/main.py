from fastapi import FastAPI

from app.api.orders import router as order_router
from app.api.whatsapp import router as whatsapp_router

app = FastAPI(
    title="Artes Brassco Bot"
)

# Orders API
app.include_router(
    order_router
)

# WhatsApp Webhook API
app.include_router(
    whatsapp_router
)

@app.get("/health")
def health():
    return {
        "status": "ok"
    }