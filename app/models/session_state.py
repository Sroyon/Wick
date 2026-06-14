import streamlit as st
from app.models.schemas import Message


def init_session_state():
    if "user_profile" not in st.session_state:
        st.session_state.user_profile = {
            "preferred_scents": [],
            "preferred_categories": [],
            "name": "",
            "intent": "greeting",
        }
    if "cart" not in st.session_state:
        st.session_state.cart = []
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Welcome back! How can I help you elevate your space today? 🌿"}
        ]
    if "current_order" not in st.session_state:
        st.session_state.current_order = None
    if "analytics_events" not in st.session_state:
        st.session_state.analytics_events = []
    if "session_id" not in st.session_state:
        import uuid
        st.session_state.session_id = str(uuid.uuid4())[:8]
    if "page" not in st.session_state:
        st.session_state.page = "Chat"
    if "order_lookup_id" not in st.session_state:
        st.session_state.order_lookup_id = ""


def add_to_cart(product):
    for item in st.session_state.cart:
        if item["id"] == product.id:
            item["quantity"] += 1
            return
    st.session_state.cart.append({
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "category": product.category,
        "img": product.img,
        "quantity": 1,
    })


def remove_from_cart(product_id):
    st.session_state.cart = [i for i in st.session_state.cart if i["id"] != product_id]


def clear_cart():
    st.session_state.cart = []


def log_event(event_type, product_id=None, metadata=None):
    from datetime import datetime
    st.session_state.analytics_events.append({
        "session_id": st.session_state.session_id,
        "event_type": event_type,
        "product_id": product_id,
        "timestamp": datetime.now().isoformat(),
        "metadata": metadata or {},
    })
