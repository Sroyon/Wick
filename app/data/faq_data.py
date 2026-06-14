def get_faq():
    return {
        "shipping": {
            "question": "What are your shipping options?",
            "answer": "We offer USPS First Class (₹399, 5-7 business days) and USPS Priority (₹849, 2-3 business days). Orders over ₹4,000 ship free with First Class. We ship to all 50 US states.",
        },
        "returns": {
            "question": "What is your return policy?",
            "answer": "We accept returns within 30 days of delivery. Items must be unused and in original packaging. Return shipping is free on defective items. Refunds are processed within 5-7 business days.",
        },
        "ingredients": {
            "question": "What ingredients are in your candles?",
            "answer": "Our candles are made with 100% natural soy wax, cotton-core lead-free wicks, and phthalate-free fragrance oils. Our incense uses natural charcoal and essential oil blends. No synthetic fragrances.",
        },
        "burn_time": {
            "question": "How long do your candles burn?",
            "answer": "Soy candles (8oz): 45-50 hours. Pillar candles: 55-65 hours. Tea lights: 4 hours each. Always trim wick to 1/4 inch before each burn for optimal performance.",
        },
        "wholesale": {
            "question": "Do you offer wholesale pricing?",
            "answer": "Yes! We offer wholesale pricing for orders of 50+ units. Contact our wholesale team at wholesale@aromawick.com for a custom quote. Minimum first order of ₹40,000.",
        },
        "candle_care": {
            "question": "How should I care for my candles?",
            "answer": "Trim wick to 1/4 inch before each burn. Burn for 2-3 hours each session to prevent tunneling. Keep away from drafts. Store in a cool, dry place away from direct sunlight.",
        },
        "incense_allergies": {
            "question": "Are your incense products allergy-friendly?",
            "answer": "Our incense uses natural ingredients, but we recommend testing in a well-ventilated area. Nag Champa and sandalwood are generally well-tolerated. Discontinue use if irritation occurs.",
        },
        "store_hours": {
            "question": "What are your customer service hours?",
            "answer": "Our customer service team is available Monday-Friday, 9 AM to 6 PM EST. Email us at hello@aromawick.com and we'll respond within 24 hours.",
        },
        "gift_wrapping": {
            "question": "Do you offer gift wrapping?",
            "answer": "Absolutely! Gift wrapping is ₹399 per item. We use recycled kraft paper with dried lavender sprigs and twine. Add a handwritten gift note for free at checkout.",
        },
        "subscription": {
            "question": "Do you have a subscription service?",
            "answer": "Yes! Our 'Scent of the Month' subscription delivers a curated candle and incense set each month. ₹2,099/month with free shipping. Skip or cancel anytime.",
        },
    }


def get_faq_intents():
    return {
        "shipping": ["shipping", "delivery", "ship", "arrive", "delivered", "how long"],
        "returns": ["return", "refund", "exchange", "money back", "cancel order"],
        "ingredients": ["ingredient", "what's in", "made of", "material", "chemical"],
        "burn_time": ["burn", "how long does", "last", "hours"],
        "wholesale": ["wholesale", "bulk", "bulk order", "large order", "business"],
        "candle_care": ["care", "maintenance", "wick", "tunnel", "how to use"],
        "incense_allergies": ["allergy", "allergic", "sensitive", "safe"],
        "store_hours": ["hours", "open", "when", "customer service", "contact"],
        "gift_wrapping": ["gift wrap", "gift note", "wrapping", "present"],
        "subscription": ["subscription", "subscribe", "monthly", "scent of the month", "club"],
    }
