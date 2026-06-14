import re


def classify_intent(user_input):
    text = user_input.lower().strip()

    greeting_words = ["hi", "hello", "hey", "greetings", "good morning", "good evening", "howdy", "yo"]
    if any(w == text or text.startswith(w) for w in greeting_words):
        if len(text.split()) <= 3:
            return "greeting"

    farewell_words = ["bye", "goodbye", "thanks", "thank you", "see you", "farewell", "have a good"]
    if any(w in text for w in farewell_words):
        return "farewell"

    intents = [
        ("recommend_by_mood", ["i want", "i need", "i'm looking for", "looking for", "suggest",
                               "something for", "i feel like", "what would", "mood"]),
        ("recommend_by_scent", ["floral", "woody", "sweet", "earthy", "spicy", "sandalwood",
                                "lavender", "vanilla", "citrus", "herbal", "fresh", "smoky",
                                "patchouli", "frankincense", "scent", "smell", "fragrance"]),
        ("recommend_by_occasion", ["gift", "birthday", "anniversary", "housewarming",
                                   "wedding", "holiday", "christmas", "valentine", "occasion"]),
        ("browse_catalog", ["show", "catalog", "products", "what do you have", "browse",
                            "all products", "menu", "list", "collection", "range"]),
        ("view_cart", ["cart", "my cart", "shopping cart", "bag", "my bag", "what's in",
                       "whats in", "show cart"]),
        ("checkout", ["checkout", "buy", "purchase", "order now", "pay", "check out"]),
        ("track_order", ["track", "tracking", "where is my", "order status", "shipped",
                         "delivery status", "my order"]),
        ("faq", ["shipping", "return", "refund", "ingredient", "burn", "hours",
                 "wholesale", "gift wrap", "subscription", "allergy", "candle care"]),
        ("product_detail", ["tell me about", "what is", "details", "more about",
                            "describe", "info on", "information"]),
    ]

    for intent, keywords in intents:
        for kw in keywords:
            if kw in text:
                return intent

    for intent in ["recommend_by_scent", "recommend_by_mood"]:
        for kw in self_care_or_need_words(text):
            return intent

    return "unknown"


def self_care_or_need_words(text):
    care_words = ["relax", "calm", "meditat", "sleep", "focus", "energiz",
                  "stress", "anxiety", "peace", "zen", "cozy", "romantic",
                  "spiritual", "grounding", "cleansing"]
    return [w for w in care_words if w in text]


def extract_product_name(text, products):
    text_lower = text.lower()
    for p in products:
        if p.name.lower() in text_lower or p.id.lower() in text_lower:
            return p
    return None


def extract_scent_preferences(text):
    scents = []
    scent_map = {
        "floral": ["floral", "flower", "rose", "jasmine", "lavender"],
        "woody": ["woody", "wood", "cedar", "sandalwood", "pine"],
        "sweet": ["sweet", "vanilla", "honey", "caramel"],
        "earthy": ["earthy", "earth", "musk", "patchouli"],
        "spicy": ["spicy", "cinnamon", "clove", "chai", "ginger"],
        "fresh": ["fresh", "clean", "cotton", "ocean", "mint"],
        "citrus": ["citrus", "lemon", "orange", "grapefruit", "bergamot"],
        "herbal": ["herbal", "herb", "rosemary", "sage", "eucalyptus"],
        "warm": ["warm", "amber", "cozy"],
    }
    text_lower = text.lower()
    for scent_key, keywords in scent_map.items():
        if any(kw in text_lower for kw in keywords):
            scents.append(scent_key)
    return scents


def extract_mood_preferences(text):
    moods = []
    mood_map = {
        "relaxing": ["relax", "calm", "peace", "serene", "tranquil", "stress", "unwind"],
        "meditation": ["meditat", "yoga", "mindful", "spiritual", "zen", "prayer"],
        "cozy": ["cozy", "comfort", "warm", "snug", "nest"],
        "energizing": ["energiz", "focus", "fresh", "vibrant", "awake", "morning"],
        "romantic": ["romantic", "date", "intimate", "love", "passion"],
        "grounding": ["ground", "earth", "centered", "stable", "root"],
        "happy": ["happy", "uplift", "cheer", "bright", "joy"],
    }
    text_lower = text.lower()
    for mood_key, keywords in mood_map.items():
        if any(kw in text_lower for kw in keywords):
            moods.append(mood_key)
    return moods


FAQS = {
    "shipping": "We ship via USPS. First Class (₹399, 5-7 business days) and Priority (₹849, 2-3 days). Free First Class on orders over ₹4,000.",
    "return": "We accept returns within 30 days. Items must be unused. Refunds processed in 5-7 business days.",
    "refund": "We accept returns within 30 days. Items must be unused. Refunds processed in 5-7 business days.",
    "ingredient": "Our candles use 100% natural soy wax, cotton wicks, and phthalate-free fragrance oils. Incense uses natural charcoal and essential oil blends.",
    "burn": "Soy candles: 45-50 hours. Pillar candles: 55-65 hours. Tea lights: 4 hours each. Trim wick to 1/4 inch before each burn.",
    "hours": "Customer service: Mon-Fri, 9 AM - 6 PM EST. Email hello@aromawick.com for 24-hour response.",
    "wholesale": "Yes! Minimum 50 units. Email wholesale@aromawick.com for a custom quote.",
    "gift wrap": "Gift wrapping is ₹399 with recycled kraft paper, dried lavender, and twine. Handwritten notes free at checkout.",
    "subscription": "Scent of the Month: ₹2,099/month with free shipping. Curated candle + incense set. Skip or cancel anytime.",
    "allergy": "Our incense uses natural ingredients. Test in a well-ventilated area. Nag Champa and sandalwood are generally well-tolerated.",
    "candle care": "Trim wick to 1/4 inch. Burn 2-3 hours per session. Keep away from drafts. Store in cool, dry place.",
}
