import streamlit as st
from app.data.product_catalog import get_products
from app.models.session_state import add_to_cart, log_event


def render_catalog():
    st.title("Explore Our Collection")

    col1, col2 = st.columns([1, 1])
    with col1:
        products = get_products()
        categories = ["All"] + sorted(set(p.category for p in products))
        category = st.selectbox("Category", categories, label_visibility="collapsed")
    with col2:
        sort_by = st.selectbox("Sort", ["Featured", "Price: Low to High", "Price: High to Low"], label_visibility="collapsed")

    filtered = products if category == "All" else [p for p in products if p.category == category]
    if sort_by == "Price: Low to High":
        filtered.sort(key=lambda p: p.price)
    elif sort_by == "Price: High to Low":
        filtered.sort(key=lambda p: -p.price)

    st.markdown("<br>", unsafe_allow_html=True)

    cols = st.columns(3)
    for index, product in enumerate(filtered):
        with cols[index % 3]:
            pills_html = "".join([f'<span class="scent-pill">{tag}</span>' for tag in product.scent_profile[:3]])
            st.markdown(f"""
            <div class="glass-card">
                <img src="{product.img}" class="product-img" alt="{product.name}">
                <div class="product-title">{product.name}</div>
                <div>{"⭐" * int(product.rating)} <span style="font-size:0.8rem;">{product.rating}</span></div>
                <div class="product-price">₹{product.price}</div>
                <div>{pills_html}</div>
            </div>
            """, unsafe_allow_html=True)
            if product.in_stock:
                if st.button("Add to Cart", key=f"cat_add_{product.id}"):
                    add_to_cart(product)
                    log_event("add_to_cart", product_id=product.id)
                    st.toast(f"Added {product.name} to cart! 🌿")
