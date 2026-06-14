import streamlit as st
from app.engine.conversation import process_message
from app.models.session_state import clear_cart


def render_chat():
    st.title("Chat with Wick")
    st.caption("Your personal guide to finding the perfect scent.")

    for msg in st.session_state.messages:
        if msg is st.session_state.messages[0] and msg["role"] == "assistant":
            st.markdown(f'<div class="welcome-message">{msg["content"]}</div>', unsafe_allow_html=True)
            if len(st.session_state.messages) == 1:
                _render_chip_row()
            continue

        bubble_class = "chat-bubble-user" if msg["role"] == "user" else "chat-bubble-assistant"
        st.markdown(f'<div class="{bubble_class}">{msg["content"]}</div>', unsafe_allow_html=True)

        products = msg.get("products")
        if products:
            _render_product_carousel(products)

    if prompt := st.chat_input("Ask Wick about scents, orders, or gifts..."):
        _handle_input(prompt)
        st.rerun()


def _render_chip_row():
    cols = st.columns(3)
    with cols[0]:
        if st.button("I need a relaxing scent", key="chip_relax"):
            _handle_input("I want something relaxing")
            st.rerun()
    with cols[1]:
        if st.button("Where is my order?", key="chip_order"):
            _handle_input("track my order")
            st.rerun()
    with cols[2]:
        if st.button("Browse bestsellers", key="chip_browse"):
            _handle_input("show me what you have")
            st.rerun()


def _handle_input(user_input):
    st.session_state.messages.append({"role": "user", "content": user_input})

    config = {
        "enabled": st.session_state.get("llm_enabled", False),
        "model": "phi3:mini",
        "endpoint": "http://localhost:11434",
    }

    result = process_message(
        user_input, config,
        st.session_state.user_profile,
        st.session_state.cart,
    )

    msg_entry = {"role": "assistant", "content": result["text"]}
    recs = result.get("recommended_products")
    if recs and result["action"] in ("show_recommendations", "show_catalog"):
        msg_entry["products"] = recs
    st.session_state.messages.append(msg_entry)

    if result.get("scents_detected"):
        for s in result["scents_detected"]:
            if s not in st.session_state.user_profile["preferred_scents"]:
                st.session_state.user_profile["preferred_scents"].append(s)
    if result.get("moods_detected"):
        for m in result["moods_detected"]:
            if m not in st.session_state.user_profile["preferred_scents"]:
                st.session_state.user_profile["preferred_scents"].append(m)

    if result["action"] == "show_cart":
        st.session_state.page = "Cart"
    elif result["action"] == "checkout":
        clear_cart()
    elif result["action"] == "show_tracking":
        st.session_state.page = "Order Tracking"

    from app.models.session_state import log_event
    log_event(result["action"], metadata={"intent": result["intent"]})


def _render_product_carousel(products):
    from app.models.session_state import add_to_cart, log_event

    st.divider()
    for p in products:
        pills = "".join(f'<span class="scent-pill">{s}</span>' for s in getattr(p, 'scent_profile', [])[:3])
        st.markdown(f"""
        <div style="display:flex; flex-direction:row; align-items:center; gap: 0.75rem; padding: 0.75rem; margin-bottom: 0.5rem; background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 8px;">
            <img src="{p.img}" style="width: 64px; height: 64px; border-radius: 6px; object-fit: cover; flex-shrink: 0;">
            <div style="flex-grow: 1; min-width: 0;">
                <div style="font-weight: 600; font-size: 0.95rem; color: var(--text-dark);">{p.name}</div>
                <div style="font-weight: 600; color: var(--accent); font-size: 0.9rem;">₹{p.price}</div>
                <div>{pills}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        if p.in_stock:
            if st.button("Add to Cart", key=f"chat_rec_{p.id}"):
                add_to_cart(p)
                log_event("add_to_cart", product_id=p.id)
                st.toast(f"Added {p.name} to cart! 🌿")
                st.rerun()
