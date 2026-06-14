import streamlit as st
import base64
import os


@st.cache_data
def img_to_base64(path):
    full_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), path)
    if os.path.exists(full_path):
        with open(full_path, "rb") as f:
            return f"data:image/jpeg;base64,{base64.b64encode(f.read()).decode()}"
    return ""


def format_price(price):
    return f"₹{price:,.0f}"


def format_rating(rating):
    stars = "★" * int(rating) + "☆" * (5 - int(rating))
    return f"{stars} {rating:.1f}"


def scent_emoji(scent):
    emoji_map = {
        "floral": "🌸", "woody": "🪵", "warm": "🔥", "fresh": "🌿",
        "sweet": "🍯", "spicy": "🌶️", "earthy": "🌍", "citrus": "🍊",
        "herbal": "🌱", "vanilla": "🍦", "fruity": "🍎", "smoky": "💨",
        "clean": "🧼", "crisp": "✨",
    }
    return emoji_map.get(scent.lower(), "🕯️")


def format_product_card(product):
    scents = " ".join(scent_emoji(s) for s in product.scent_profile)
    return f"**{product.name}** — {format_price(product.price)}  \n{scents}  \n{product.description}"
