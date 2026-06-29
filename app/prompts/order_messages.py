"""
Order conversation messages.

This module centralizes all user-facing texts used in the order flow.
It improves maintainability, localization support, and A/B testing capability.
"""

# ----------------------------
# ORDER FLOW MESSAGES
# ----------------------------

ASK_CUSTOMER_NAME = (
    "Lütfen adınızı ve soyadınızı paylaşır mısınız?"
)

ASK_COMPANY_NAME = (
    "Kurum adınızı paylaşabilir misiniz?"
)

ASK_ORDER_DETAIL = (
    "Sipariş detayını paylaşınız. (Marka - Model - Adet)"
)

ASK_ORDER_ADDRESS = (
    "Teslimat adresinizi paylaşabilir misiniz?"
)

ASK_PHONE_NUMBER = (
    "Telefon numaranızı paylaşabilir misiniz?"
)

# ----------------------------
# CONFIRMATION MESSAGE
# ----------------------------

CONFIRMATION_TEMPLATE = """
Lütfen bilgileri kontrol ediniz:

👤 Müşteri: {customer_name}
🏢 Kurum: {company_name}
📦 Sipariş: {order_detail}
📍 Adres: {order_address}
📞 Telefon: {phone_number}

Onaylıyor musunuz?
(Evet / Hayır)
"""

# ----------------------------
# FINAL RESPONSES
# ----------------------------

ORDER_SUCCESS = (
    "✅ Siparişiniz alınmıştır. En kısa sürede sizinle iletişime geçilecektir."
)

ORDER_CANCELLED = (
    "❌ Sipariş iptal edilmiştir."
)
