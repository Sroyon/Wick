import streamlit as st
import yaml
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

st.set_page_config(
    page_title="Aroma & Wick — Virtual Sales Assistant",
    page_icon="🕯️",
    layout="wide",
    initial_sidebar_state="expanded",
)

config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config.yaml")
with open(config_path) as f:
    config = yaml.safe_load(f)

from app.ui.theme import get_custom_css
st.markdown(get_custom_css(), unsafe_allow_html=True)

from app.models.session_state import init_session_state
init_session_state()

from app.ui.sidebar import render_sidebar
render_sidebar()

page = st.session_state.page

if page == "Chat":
    from app.ui.chat_panel import render_chat
    render_chat()
elif page == "Catalog":
    from app.ui.catalog_view import render_catalog
    render_catalog()
elif page == "Cart":
    from app.ui.cart_view import render_cart
    render_cart()
elif page == "Order Tracking":
    from app.ui.order_tracking import render_order_tracking
    render_order_tracking()
elif page == "Analytics":
    from app.ui.analytics_dash import render_analytics
    render_analytics()
