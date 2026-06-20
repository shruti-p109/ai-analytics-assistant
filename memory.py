# LLM interactions
import streamlit as st

SCHEMA = """
Tables:

customers:
- customer_id (join key to orders.customer_id)
- customer_unique_id (stable customer identifier)
- customer_zip_code_prefix
- customer_city
- customer_state

orders:
- order_id (join key)
- customer_id (join to customers)
- order_status
- order_purchase_timestamp
- order_approved_at
- order_delivered_carrier_date
- order_delivered_customer_date
- order_estimated_delivery_date

order_payments:
- order_id (join to orders)
- payment_sequential
- payment_type
- payment_installments
- payment_value

order_items:
- order_id (join to orders)
- order_item_id (individual purchased item; COUNT(order_item_id) can represent quantity purchased)
- product_id
- seller_id
- shipping_limit_date
- price
- freight_value
"""

RELATIONSHIPS = """
Join rules:
customers.customer_id = orders.customer_id
orders.order_id = order_items.order_id
orders.order_id = order_payments.order_id
"""

BUSINESS_RULES = """
Business interpretation rules:
- "quantity purchased" means COUNT(order_items.order_item_id)
- "revenue" means SUM(order_payments.payment_value)
- "freight cost" means SUM(order_items.freight_value)
- "average payment" means AVG(order_payments.payment_value)
- city values are stored in lowercase
- state values are stored as capital letter acronyms. For example: SP, MG, etc.
"""

def get_history_context():
    history_context = ""
    # last 3 exchanges -> 6 messages
    for message in st.session_state.messages[-6:]:
        if message['role'] == 'user':
            history_context += f"""
                User Question:
                {message['content']}
            """
        elif message['role'] == 'assistant' and 'sql' in message :
            history_context += f"""
                Assistant :
                {message['sql']}
            """
    return history_context