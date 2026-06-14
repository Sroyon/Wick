import streamlit as st
from app.data.mock_orders import lookup_order


def render_order_tracking():
    st.markdown("<h2 class='heading-premium'>📦 Order Tracking</h2>", unsafe_allow_html=True)
    st.caption("Enter your order ID to check the status of your order.")

    with st.form(key="track_form"):
        order_id = st.text_input("Order ID:", placeholder="e.g. AW-1001", value=st.session_state.get("order_lookup_id", ""), label_visibility="collapsed")
        submitted = st.form_submit_button("🔍 Track Order", type="primary", use_container_width=True)

    if submitted and order_id.strip():
        st.session_state.order_lookup_id = order_id.strip()
        order = lookup_order(order_id.strip())
        if order:
            _render_order_details(order)
        else:
            st.error(f"Order '{order_id.strip()}' not found. Try AW-1001 through AW-1020.")
            _show_sample_ids()

    elif st.session_state.get("order_lookup_id"):
        order = lookup_order(st.session_state.order_lookup_id)
        if order:
            _render_order_details(order)

    st.divider()
    st.markdown("### 🔍 Quick Lookup")
    _show_sample_ids()


def _render_order_details(order):
    status_colors = {
        "Confirmed": "status-confirmed",
        "Processing": "status-processing",
        "Shipped": "status-shipped",
        "Delivered": "status-delivered",
    }
    badge_class = status_colors.get(order["status"], "")
    status_events = ["Order Placed", "Payment Verified", "In Production", "Order Confirmed", "Shipped", "Delivered"]

    current_idx = -1
    for j, te in enumerate(order["tracking_events"]):
        if te["event"] in status_events:
            idx = status_events.index(te["event"])
            if idx > current_idx:
                current_idx = idx

    items_html = "".join(
        f"<p style='margin:4px 0;font-size:0.9rem;'>• {item['name']} x{item['quantity']} — ₹{item['price'] * item['quantity']:,}</p>"
        for item in order["items"]
    )

    timeline_items = ""
    for i, se in enumerate(status_events):
        event_date = order["date"][:10]
        for te in order["tracking_events"]:
            if te["event"] == se:
                event_date = te["date"][:10]
                break

        if i < current_idx:
            cls = "completed"
        elif i == current_idx:
            cls = "current"
        else:
            cls = ""

        timeline_items += f"""
        <div class="timeline-item {cls}">
            <div class="timeline-icon"></div>
            <div class="timeline-content">
                <p class="timeline-title">{se}</p>
                <p class="timeline-date">{event_date}</p>
            </div>
        </div>"""

    st.markdown(f"""
    <div class="tracking-card">
        <div class="tracking-header">
            <div>
                <h3 style="margin:0;font-family:Playfair Display,serif;color:#1B4332;">Order {order['order_id']}</h3>
                <p style="margin:4px 0 0 0;color:#666;">{order['customer']} • {order['date'][:10]}</p>
            </div>
            <span class="status-badge {badge_class}">{order['status']}</span>
        </div>
        <p><strong>Shipping to:</strong><br>{order['shipping_address']}</p>
        <h4 style="margin:20px 0 10px 0;">Items</h4>
        {items_html}
        <h3 style="text-align:right;color:var(--accent-color);margin:20px 0;">Total: ₹{order['total']:,}</h3>
        <div class="timeline">
            {timeline_items}
        </div>
    </div>
    """, unsafe_allow_html=True)

    from app.models.session_state import log_event
    log_event("order_tracked", metadata={"order_id": order["order_id"]})


def _show_sample_ids():
    sample_ids = ["AW-1001", "AW-1005", "AW-1010", "AW-1015", "AW-1020"]
    cols = st.columns(len(sample_ids))
    for i, oid in enumerate(sample_ids):
        with cols[i]:
            if st.button(oid, key=f"sample_{oid}"):
                st.session_state.order_lookup_id = oid
                st.rerun()
