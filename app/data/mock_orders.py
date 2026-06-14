import random
from datetime import datetime, timedelta


def generate_mock_orders(count=20):
    statuses = ["Shipped", "Delivered", "Processing", "Confirmed"]
    products = [
        ("CNDL-001", "Lavender Serenity Soy Candle", 1599),
        ("CNDL-002", "Vanilla Bean Dreams Jar Candle", 1249),
        ("CNDL-003", "Sandalwood & Cedar Pillar Candle", 1899),
        ("CNDL-004", "Citrus Burst Tea Light Set", 849),
        ("CNDL-005", "Cinnamon Chai Spice Candle", 1399),
        ("CNDL-006", "Rosemary & Mint Soy Candle", 1499),
        ("CNDL-007", "Ocean Mist Sea Salt Candle", 1399),
        ("CNDL-008", "Pumpkin Spice Autumn Candle", 1599),
        ("INC-001", "Nag Champa Classic Incense Sticks", 599),
        ("INC-002", "Sandalwood Meditation Incense", 699),
        ("INC-003", "Lavender Fields Incense Cones", 499),
        ("INC-004", "Frankincense & Myrrh Resin Incense", 1099),
        ("INC-005", "White Sage Smudge Stick", 749),
        ("INC-006", "Patchouli Dreams Incense Sticks", 549),
        ("INC-007", "Dragon's Blood Resin Incense", 999),
        ("INC-008", "Jasmine Heaven Incense Sticks", 649),
        ("BRN-001", "Bamboo Charcoal Incense Burner", 1349),
        ("BRN-002", "Brass Backflow Cone Burner", 2099),
        ("BRN-003", "Ceramic Lotus Essential Oil Diffuser", 2499),
        ("BRN-004", "Carved Wooden Match Box Holder", 1099),
        ("GFT-001", "Mindful Moments Gift Set", 3299),
        ("GFT-002", "Cozy Evening Gift Set", 2899),
        ("GFT-003", "Aromatherapy Starter Kit", 3749),
        ("GFT-004", "Zen Meditation Bundle", 4199),
    ]
    sample_names = ["Alex M.", "Jordan K.", "Sam T.", "Riley P.", "Casey D.",
                    "Morgan W.", "Taylor R.", "Quinn B.", "Avery L.", "Jamie N."]

    orders = []
    for i in range(1, count + 1):
        days_ago = random.randint(1, 60)
        order_date = datetime.now() - timedelta(days=days_ago)
        num_items = random.randint(1, 4)
        selected = random.sample(products, min(num_items, len(products)))
        items = [{"product_id": p[0], "name": p[1], "price": p[2], "quantity": random.randint(1, 3)} for p in selected]
        total = sum(item["price"] * item["quantity"] for item in items)
        status = random.choices(statuses, weights=[40, 30, 20, 10])[0]

        events = []
        if status in ("Shipped", "Delivered"):
            events.append({"date": (order_date + timedelta(days=1)).isoformat(), "event": "Order Confirmed"})
            events.append({"date": (order_date + timedelta(days=2)).isoformat(), "event": "Shipped"})
            if status == "Delivered":
                events.append({"date": (order_date + timedelta(days=5)).isoformat(), "event": "Delivered"})
        else:
            events.append({"date": order_date.isoformat(), "event": "Order Placed"})
            events.append({"date": (order_date + timedelta(hours=4)).isoformat(), "event": "Payment Verified"})
            if status == "Processing":
                events.append({"date": (order_date + timedelta(hours=12)).isoformat(), "event": "In Production"})

        orders.append({
            "order_id": f"AW-{1000 + i}",
            "customer": random.choice(sample_names),
            "date": order_date.isoformat(),
            "items": items,
            "total": round(total, 2),
            "status": status,
            "tracking_events": events,
            "shipping_address": f"{random.randint(100, 9999)} {random.choice(['Oak', 'Maple', 'Pine', 'Cedar', 'Elm'])} St, {random.choice(['Portland', 'Austin', 'Denver', 'Seattle', 'Brooklyn'])}, {random.choice(['OR', 'TX', 'CO', 'WA', 'NY'])} {random.randint(10000, 99999)}",
        })
    return orders


MOCK_ORDERS = generate_mock_orders()


def lookup_order(order_id):
    for order in MOCK_ORDERS:
        if order["order_id"].lower() == order_id.strip().lower():
            return order
    return None


def get_all_orders():
    return MOCK_ORDERS
