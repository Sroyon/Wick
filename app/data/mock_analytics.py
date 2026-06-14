import random
import json
import os
from datetime import datetime, timedelta
from app.data.product_catalog import get_products


def generate_mock_history(days=30):
    products = get_products()
    product_ids = [p.id for p in products]
    event_types = [
        "page_view", "page_view", "page_view", "recommendation_click",
        "add_to_cart", "remove_from_cart", "checkout_start", "order_placed",
        "faq_asked", "order_tracked",
    ]
    events = []
    for day in range(days, 0, -1):
        date = datetime.now() - timedelta(days=day)
        session_count = random.randint(5, 20)
        for _ in range(session_count):
            session_id = f"mock_{random.randint(10000, 99999)}"
            events_per_session = random.randint(2, 10)
            for _ in range(events_per_session):
                et = random.choice(event_types)
                events.append({
                    "session_id": session_id,
                    "event_type": et,
                    "product_id": random.choice(product_ids) if et != "faq_asked" else None,
                    "timestamp": (date + timedelta(
                        hours=random.randint(8, 22),
                        minutes=random.randint(0, 59)
                    )).isoformat(),
                    "metadata": {},
                })
    return events


def get_mock_analytics_summary(events):
    if not events:
        return {}
    total_page_views = sum(1 for e in events if e["event_type"] == "page_view")
    total_cart_adds = sum(1 for e in events if e["event_type"] == "add_to_cart")
    total_checkouts = sum(1 for e in events if e["event_type"] == "checkout_start")
    total_orders = sum(1 for e in events if e["event_type"] == "order_placed")
    total_faqs = sum(1 for e in events if e["event_type"] == "faq_asked")

    product_views = {}
    for e in events:
        if e["event_type"] in ("page_view", "add_to_cart") and e["product_id"]:
            product_views[e["product_id"]] = product_views.get(e["product_id"], 0) + 1
    top_products = sorted(product_views.items(), key=lambda x: x[1], reverse=True)[:10]

    from collections import Counter
    dates = Counter()
    for e in events:
        day = e["timestamp"][:10]
        dates[day] += 1

    return {
        "total_events": len(events),
        "page_views": total_page_views,
        "cart_adds": total_cart_adds,
        "checkouts": total_checkouts,
        "orders": total_orders,
        "faqs": total_faqs,
        "conversion_rate": round((total_orders / max(total_page_views, 1)) * 100, 1),
        "top_products": top_products,
        "daily_activity": sorted(dates.items()),
    }


def get_category_breakdown(events):
    from app.data.product_catalog import get_products
    products = {p.id: p.category for p in get_products()}
    category_counts = {}
    for e in events:
        if e["product_id"] and e["product_id"] in products:
            cat = products[e["product_id"]]
            category_counts[cat] = category_counts.get(cat, 0) + 1
    return category_counts
