import streamlit as st


def render_sidebar():
    with st.sidebar:
        st.markdown("### 🕯️ Aroma & Wick")
        st.caption("Virtual Sales Assistant")
        st.markdown("---")

        if st.button("💬 Chat", use_container_width=True):
            st.session_state.page = "Chat"
            st.rerun()
        if st.button("📦 Catalog", use_container_width=True):
            st.session_state.page = "Catalog"
            st.rerun()
        if st.button(f"🛒 Cart ({len(st.session_state.cart)})", use_container_width=True):
            st.session_state.page = "Cart"
            st.rerun()
        if st.button("📍 Order Tracking", use_container_width=True):
            st.session_state.page = "Order Tracking"
            st.rerun()
        if st.button("📊 Analytics", use_container_width=True):
            st.session_state.page = "Analytics"
            st.rerun()

        st.markdown("---")
        st.markdown("### 🧑 Customer Profile")
        profile = st.session_state.user_profile
        if profile.get("name"):
            st.write(f"**Name:** {profile['name']}")
        else:
            st.write("**Guest**")
        if profile.get("preferred_scents"):
            tags = "".join(f'<span class="scent-pill">{s}</span>' for s in profile["preferred_scents"])
            st.markdown(f"**Scent pref:**<br>{tags}", unsafe_allow_html=True)
        if profile.get("preferred_categories"):
            st.write(f"**Categories:** {', '.join(profile['preferred_categories'])}")
        if not any([profile.get("preferred_scents"), profile.get("preferred_categories")]):
            st.caption("Start chatting to build a profile!")

        st.markdown("---")
        llm_val = st.toggle("Enable Deep-AI (Phi-3)", value=st.session_state.get("llm_enabled", False))
        st.session_state.llm_enabled = llm_val

        st.markdown("---")
        st.markdown(f"**Session:** `{st.session_state.session_id}`")
        if st.button("🔄 Reset Session", type="secondary", use_container_width=True):
            keys = ["user_profile", "cart", "current_order", "analytics_events", "page", "messages"]
            for k in keys:
                st.session_state.pop(k, None)
            st.rerun()
