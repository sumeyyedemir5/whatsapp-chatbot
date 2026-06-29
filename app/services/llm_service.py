def generate_summary(state):

    text = f"""
Müşteri: {state.get('customer_name')}
Kurum: {state.get('company_name')}
Telefon: {state.get('phone_number')}
Sipariş: {state.get('order_detail')}
Adres: {state.get('order_address')}
"""

    # production'da LLM çağırılır
    return f"Özet: {text}"