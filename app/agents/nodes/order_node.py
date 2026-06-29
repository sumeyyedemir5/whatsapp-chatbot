from langchain_core.runnables import RunnableConfig

from app.core.tracer import tracer
from app.constants.workflow import (
    CUSTOMER_NAME,
    COMPANY_NAME,
    ORDER_DETAIL,
    ORDER_ADDRESS,
    PHONE_NUMBER,
    CONFIRMATION
)

from app.prompts.order_messages import (
    ASK_CUSTOMER_NAME,
    ASK_COMPANY_NAME,
    ASK_ORDER_DETAIL,
    ASK_ORDER_ADDRESS,
    ASK_PHONE_NUMBER,
    CONFIRMATION_TEMPLATE
)


def order_node(state, config: RunnableConfig):

    order_service = config["configurable"].get("order_service")

    step = state.get("current_step")
    message = (state.get("user_message") or "").strip()
    whatsapp_number = state.get("whatsapp_number")

    # ---------------------------
    # 1. INIT STEP
    # ---------------------------
    if step is None:
        return {
            **state,
            "current_step": CUSTOMER_NAME,
            "bot_response": ASK_CUSTOMER_NAME
        }

    # ---------------------------
    # 2. CUSTOMER NAME
    # ---------------------------
    if step == CUSTOMER_NAME:

        if order_service and not order_service.validate_customer_name(message):
            return {
                **state,
                "bot_response": "Lütfen geçerli bir ad soyad giriniz."
            }

        tracer.trace(whatsapp_number, "order_step", {
            "step": "customer_name",
            "value": message
        })

        return {
            **state,
            "customer_name": message,
            "current_step": COMPANY_NAME,
            "bot_response": ASK_COMPANY_NAME
        }

    # ---------------------------
    # 3. COMPANY NAME
    # ---------------------------
    if step == COMPANY_NAME:

        if order_service and not order_service.validate_company_name(message):
            return {
                **state,
                "bot_response": "Lütfen geçerli bir kurum adı giriniz."
            }

        tracer.trace(whatsapp_number, "order_step", {
            "step": "company_name",
            "value": message
        })

        return {
            **state,
            "company_name": message,
            "current_step": ORDER_DETAIL,
            "bot_response": ASK_ORDER_DETAIL
        }

    # ---------------------------
    # 4. ORDER DETAIL
    # ---------------------------
    if step == ORDER_DETAIL:

        if order_service and not order_service.validate_order_detail(message):
            return {
                **state,
                "bot_response": "Lütfen geçerli sipariş detayı giriniz."
            }

        tracer.trace(whatsapp_number, "order_step", {
            "step": "order_detail",
            "value": message
        })

        return {
            **state,
            "order_detail": message,
            "current_step": ORDER_ADDRESS,
            "bot_response": ASK_ORDER_ADDRESS
        }

    # ---------------------------
    # 5. ORDER ADDRESS
    # ---------------------------
    if step == ORDER_ADDRESS:

        if order_service and not order_service.validate_address(message):
            return {
                **state,
                "bot_response": "Lütfen geçerli teslimat adresi giriniz."
            }

        tracer.trace(whatsapp_number, "order_step", {
            "step": "order_address",
            "value": message
        })

        return {
            **state,
            "order_address": message,
            "current_step": PHONE_NUMBER,
            "bot_response": ASK_PHONE_NUMBER
        }

    # ---------------------------
    # 6. PHONE NUMBER
    # ---------------------------
    if step == PHONE_NUMBER:

        if order_service and not order_service.validate_phone_number(message):
            return {
                **state,
                "bot_response": "Lütfen geçerli telefon numarası giriniz. (05XXXXXXXXX)"
            }

        tracer.trace(whatsapp_number, "order_step", {
            "step": "phone_number",
            "value": message
        })

        return {
            **state,
            "phone_number": message,
            "current_step": CONFIRMATION,
            "bot_response": CONFIRMATION_TEMPLATE.format(
                customer_name=state.get("customer_name"),
                company_name=state.get("company_name"),
                order_detail=state.get("order_detail"),
                order_address=state.get("order_address"),
                phone_number=message
            )
        }

    # ---------------------------
    # 7. CONFIRMATION
    # ---------------------------
    if step == CONFIRMATION:

        if order_service:
            is_confirmed = order_service.is_order_confirmed(message)
            crm_payload = order_service.build_crm_payload(state) if is_confirmed else {}
        else:
            is_confirmed = message.lower().strip() in ["evet", "ok", "tamam", "onay"]
            crm_payload = {}

        tracer.trace(whatsapp_number, "order_confirmation", {
            "value": message,
            "confirmed": is_confirmed
        })

        if is_confirmed:
            return {
                **state,
                "order_confirmed": True,
                "crm_payload": crm_payload,
                "current_step": "order_completed",
                "bot_response": "✅ Siparişiniz alındı. Kaydediliyor..."
            }

        return {
            **state,
            "order_confirmed": False,
            "current_step": "order_cancelled",
            "bot_response": "❌ Sipariş onaylanmadı. Süreç sonlandırıldı."
        }

    # ---------------------------
    # FALLBACK
    # ---------------------------
    return {
        **state,
        "bot_response": "Bir hata oluştu. Lütfen tekrar deneyiniz."
    }