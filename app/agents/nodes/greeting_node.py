from app.state.chat_state import ChatState


def greeting_node(
    state: ChatState
):

    state["bot_response"] = """
Merhaba,

Artes & Brassco'ya hoş geldiniz.

Size nasıl yardımcı olabiliriz?

1️⃣ Sipariş oluşturma

2️⃣ Sipariş bilgisi alma

3️⃣ Ürün bilgisi alma

4️⃣ Şirket bilgisi alma

5️⃣ Müşteri temsilcisine bağlanma
"""

    return state