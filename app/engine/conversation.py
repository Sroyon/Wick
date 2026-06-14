from app.engine.rules_engine import (
    classify_intent, extract_product_name, extract_scent_preferences,
    extract_mood_preferences, FAQS,
)
from app.engine.recommendation import (
    recommend_by_mood, recommend_by_scent, recommend_by_occasion, hybrid_recommend,
)
from app.data.product_catalog import get_products
from app.data.faq_data import get_faq
from app.engine.llm_client import get_llm_response
from app.utils.formatting import format_price


def process_message(user_input, config, user_profile, cart):
    products = get_products()
    intent = classify_intent(user_input)
    scents = extract_scent_preferences(user_input)
    moods = extract_mood_preferences(user_input)

    response_text = ""
    recommended_products = []
    action = None

    if intent == "greeting":
        response_text = "Welcome to Aroma & Wick! 🕯️ I'm your personal scent assistant. Tell me what mood you're in, what scent you're after, or if you need a gift — I'll help you find the perfect match!"
        action = "greeting"

    elif intent == "farewell":
        cart_count = len(cart)
        if cart_count > 0:
            response_text = f"Thanks for visiting Aroma & Wick! You've got {cart_count} item{'s' if cart_count != 1 else ''} in your cart — don't forget to checkout before you go! Have a wonderful day! 🌿"
        else:
            response_text = "Thanks for stopping by Aroma & Wick! Come back anytime you need a little aromatic escape. Have a beautiful day! 🌿"

    elif intent == "browse_catalog":
        response_text = "Here's our full collection! Browse by category or let me know what you're looking for:"
        recommended_products = products
        action = "show_catalog"

    elif intent == "recommend_by_mood":
        if moods:
            recommended = recommend_by_mood(moods)
            if recommended:
                mood_list = ", ".join(moods)
                response_text = f"For a {mood_list} vibe, I'd recommend these:"
                recommended_products = recommended
                action = "show_recommendations"
            else:
                response_text = "I couldn't find products matching that mood. Try telling me a scent you like (floral, woody, sweet) or an occasion!"
        else:
            response_text = "Tell me a mood! Are you feeling relaxed, romantic, energized, or something else? I'll match the perfect scent for you."

    elif intent == "recommend_by_scent":
        if scents:
            recommended = recommend_by_scent(scents)
            if recommended:
                scent_list = ", ".join(scents)
                response_text = f"Love {scent_list} scents? Here are my top picks:"
                recommended_products = recommended
                action = "show_recommendations"
            else:
                response_text = "Great scent choice! Let me show you what we have in that family."
                recommended_products = products[:5]
                action = "show_recommendations"
        else:
            response_text = "What scents do you love? Popular choices: floral, woody, sweet, earthy, citrus, or fresh!"

    elif intent == "recommend_by_occasion":
        occasion_keywords = {
            "birthday": "birthday", "anniversary": "anniversary", "housewarming": "housewarming",
            "holiday": "holiday", "wedding": "wedding", "gift": "gift",
        }
        matched_occasions = [v for k, v in occasion_keywords.items() if k in user_input.lower()]
        if matched_occasions:
            recommended = recommend_by_occasion(matched_occasions)
            if recommended:
                response_text = f"Looking for a {matched_occasions[0]}? Here are my top picks:"
                recommended_products = recommended
                action = "show_recommendations"
            else:
                response_text = "Let me show you our most popular gift items!"
                recommended_products = products[:5]
                action = "show_recommendations"
        else:
            response_text = "Shopping for a special occasion? Tell me what event — birthday, anniversary, housewarming, or holiday!"

    elif intent == "view_cart":
        if cart:
            total = sum(item["price"] * item.get("quantity", 1) for item in cart)
            items_list = "\n".join(f"- {item['name']} x{item.get('quantity', 1)} ({format_price(item['price'] * item.get('quantity', 1))})" for item in cart)
            response_text = f"**Your Cart** 🛒\n{items_list}\n\n**Total: {format_price(total)}**\nType 'checkout' when you're ready to order!"
            action = "show_cart"
        else:
            response_text = "Your cart is empty! Browse our catalog or tell me what you're looking for."

    elif intent == "checkout":
        if cart:
            total = sum(item["price"] * item.get("quantity", 1) for item in cart)
            response_text = f"🛍️ **Order Confirmed!** 🎉\n\nYour order (AW-{9000 + hash(str(cart)) % 1000}) has been placed!\n**Total Charged: {format_price(total)}**\nEstimated delivery: 5-7 business days.\nYou'll receive tracking info soon. Thank you for shopping at Aroma & Wick! ✨"
            action = "checkout"
        else:
            response_text = "Your cart is empty! Add some items first, then I'll help you check out."

    elif intent == "track_order":
        response_text = "Enter your order ID (e.g., AW-1001) and I'll look up the status for you!"
        action = "show_tracking"

    elif intent == "product_detail":
        product = extract_product_name(user_input, products)
        if product:
            scents_emoji = " ".join(scent_emoji_map.get(s, "✨") for s in product.scent_profile)
            response_text = f"**{product.name}** — {format_price(product.price)}\n{scents_emoji}\n{product.description}\n\nCategory: {product.category} | Rating: {'★' * int(product.rating)}{'☆' * (5 - int(product.rating))} ({product.rating})\n{'✅ In Stock' if product.in_stock else '❌ Out of Stock'}\n\nSay 'add to cart' to grab one!"
            action = "show_product_detail"
        else:
            response_text = "Which product would you like to know about? Try mentioning a name like 'Lavender Serenity' or an item code!"

    elif intent == "faq":
        faq_data = get_faq()
        matched = None
        for key, faq in faq_data.items():
            if any(kw in user_input.lower() for kw in faq["question"].lower().split()):
                matched = faq
                break
        if not matched:
            for key, faq in faq_data.items():
                if any(kw in user_input.lower() for kw in key.lower().split(",") + [key]):
                    matched = faq
                    break
        if matched:
            response_text = f"**{matched['question']}**\n\n{matched['answer']}"
            action = "faq"
        else:
            for keyword, answer in FAQS.items():
                if keyword in user_input.lower():
                    response_text = answer
                    action = "faq"
                    break
            if not response_text:
                response_text = "I'd be happy to help! You can ask about shipping, returns, ingredients, burn times, gift wrapping, or our subscription service."

    else:
        response_text = "That's a great question! I can help you browse products, find scents by mood, check your cart, or answer store questions. What would you like to explore?"
        action = "unknown"

    return {
        "text": response_text,
        "recommended_products": recommended_products,
        "action": action,
        "intent": intent,
        "scents_detected": scents,
        "moods_detected": moods,
    }


scent_emoji_map = {
    "floral": "🌸", "woody": "🪵", "warm": "🔥", "fresh": "🌿",
    "sweet": "🍯", "spicy": "🌶️", "earthy": "🌍", "citrus": "🍊",
    "herbal": "🌱", "vanilla": "🍦", "fruity": "🍎", "smoky": "💨",
}
