import streamlit as st
from app.models.session_state import remove_from_cart, log_event


def render_cart():
    st.title("Your Cart")

    cart_items = st.session_state.get("cart", [])

    if not cart_items:
        st.info("Your cart is feeling a little light. Let's find your signature scent!")
        if st.button("Back to Shop"):
            st.session_state.page = "Catalog"
            st.rerun()
        return

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Items")
        for idx, item in enumerate(cart_items):
            st.markdown(f"""
            <div class="glass-card" style="display:flex; flex-direction:row; align-items:center; gap: 1rem; padding: 1rem; margin-bottom: 0.5rem;">
                <img src="{item['img']}" style="width: 60px; height: 60px; border-radius: 8px; object-fit: cover;">
                <div style="flex-grow: 1;">
                    <div class="product-title" style="margin:0; font-size: 1rem;">{item['name']}</div>
                    <div style="color: var(--text-muted); font-size: 0.8rem;">Qty: {item['quantity']}</div>
                </div>
                <div class="product-price" style="margin:0;">₹{item['price'] * item['quantity']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Remove", key=f"remove_{item['id']}"):
                remove_from_cart(item["id"])
                log_event("remove_from_cart", product_id=item["id"])
                st.rerun()

    with col2:
        st.subheader("Order Summary")
        subtotal = sum(item["price"] * item["quantity"] for item in cart_items)
        shipping = 0 if subtotal >= 4000 else 399
        gst = int(subtotal * 0.05)
        total = subtotal + shipping + gst

        st.markdown(f"""
        <div class="glass-card" style="padding: 1.5rem;">
            <div style="display:flex; justify-content:space-between; margin-bottom: 0.5rem;"><span>Subtotal</span><span>₹{subtotal}</span></div>
            <div style="display:flex; justify-content:space-between; margin-bottom: 0.5rem;"><span>Shipping</span><span>{'FREE' if shipping == 0 else f'₹{shipping}'}</span></div>
            <div style="display:flex; justify-content:space-between; margin-bottom: 1rem;"><span>GST (5%)</span><span>₹{gst}</span></div>
            <hr style="border-color: var(--card-border);">
            <div style="display:flex; justify-content:space-between; font-weight:600; font-size: 1.2rem; margin-top: 1rem;"><span>Total</span><span>₹{total}</span></div>
        </div>
        """, unsafe_allow_html=True)

        st.text_input("Promo Code", placeholder="e.g. WICK10")
        if st.button("Proceed to Checkout", type="primary"):
            log_event("checkout_start")
            from app.engine.conversation import process_message
            result = process_message("checkout", {}, st.session_state.user_profile, cart_items)
            st.session_state.messages.append({"role": "assistant", "content": result["text"]})
            st.session_state.page = "Chat"
            from app.models.session_state import clear_cart
            clear_cart()
            log_event("order_placed")
            st.rerun()
